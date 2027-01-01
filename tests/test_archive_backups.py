import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools.archive_backups import archive


class BackupArchiveTests(unittest.TestCase):
    def fixture(self, tmp):
        root=Path(tmp)/'repo';root.mkdir();remote=Path(tmp)/'remote.git'
        def git(*a):return subprocess.check_output(['git',*a],cwd=root,stderr=subprocess.DEVNULL,text=True).strip()
        git('init','-q');git('config','user.email','tests@example.invalid');git('config','user.name','Test')
        subprocess.run(['git','init','--bare','-q',str(remote)],check=True)
        git('remote','add','origin',str(remote));(root/'backups').mkdir()
        for name in ['old','older','current','previous']:
            (root/'backups'/f'robopon64-{name}.zip.gpg').write_bytes(name.encode())
        (root/'source.txt').write_text('unchanged source\n');git('add','.');git('commit','-qm','snapshot')
        git('tag','-a','release','-m','published checkpoint');git('push','-q','origin','refs/tags/release')
        return root,git

    def test_archiving_changes_index_only_and_retains_exact_published_old_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root,git=self.fixture(tmp);head=git('rev-parse','HEAD')
            retired=archive(root,'release',['robopon64-current','robopon64-previous'],True)
            self.assertEqual(set(retired),{'backups/robopon64-old.zip.gpg','backups/robopon64-older.zip.gpg'})
            self.assertEqual(git('rev-parse','HEAD'),head)
            self.assertIn('source.txt',git('ls-files').splitlines())
            for p in retired:
                self.assertTrue((root/p).exists())
                self.assertEqual(git('show','release:'+p),(root/p).read_text())
            catalog=json.loads((root/'backups/HISTORY.json').read_text())['files']
            self.assertEqual(set(catalog),set(retired))
            self.assertTrue(all(x['commit']==head for x in catalog.values()))

    def test_unpublished_files_remote_tag_mismatch_and_empty_retention_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root,git=self.fixture(tmp)
            with self.assertRaisesRegex(ValueError,'retained'):
                archive(root,'release',['robopon64-missing','robopon64-absent'],True)
            (root/'backups/robopon64-unpublished.zip.gpg').write_text('new')
            git('add','.');git('commit','-qm','new file');before=git('ls-files','--stage')
            with self.assertRaisesRegex(ValueError,'absent or differs'):
                archive(root,'release',['robopon64-current','robopon64-previous'],True)
            self.assertEqual(git('ls-files','--stage'),before)
            self.assertFalse((root/'backups/HISTORY.json').exists())
            git('push','-q','origin',':refs/tags/release')
            with self.assertRaisesRegex(ValueError,'remote release tag'):
                archive(root,'release',['robopon64-current','robopon64-previous'],True)
