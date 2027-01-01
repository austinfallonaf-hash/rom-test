"""Restore this workspace's verified historical ciphertext RAM cache on resume.

The encrypted release payload contains the private ledgers this helper uses.
An archive restore without Git metadata does not need this discardable cache.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess


def restore(root):
    git_dir = root/'.git'
    if not git_dir.is_dir():
        print('No repository metadata; asset restoration does not need a Git cache.')
        return
    state = json.loads((root/'PROJECT_STATE.json').read_text())
    storage = state.get('workspace_git_storage', {})
    alternate_file = git_dir/'objects/info/alternates'
    if 'ram_cache_ledger' not in storage or not alternate_file.is_file():
        print('No historical RAM cache configured.')
        return
    ledger_path = root/storage['ram_cache_ledger']
    ledger = json.loads(ledger_path.read_text())
    cache = Path(ledger['alternate'])
    if cache.parent != Path('/dev/shm'):
        raise ValueError('Historical cache must be directly under /dev/shm')
    # Create this directory before invoking Git: the persisted alternate can
    # outlive tmpfs across a Cloud restart.
    (cache/'pack').mkdir(parents=True, exist_ok=True)
    if str(cache) not in alternate_file.read_text().splitlines():
        raise ValueError('Repository alternate differs from the recorded cache')
    expected = json.loads((ledger_path.parent/ledger['canonical_ledger']).read_text())
    known = {x['oid']:x for x in expected['historical_ciphertexts']}
    wanted = {x for pack in ledger['packs'] for x in pack['objects']}
    for oid in wanted:
        record = known[oid]
        if (not re.fullmatch('[0-9a-f]{40}', oid)
                or not re.fullmatch('[0-9a-f]{64}', record['ciphertext_sha256'])
                or not record['path'].startswith('backups/')
                or not record['ciphertext_bytes'] > 0):
            raise ValueError('Invalid historical ciphertext identity')

    def git(*args):
        return subprocess.check_output(['git', *args], cwd=root, text=True).strip()

    def incomplete_cache_cleanup():
        # Only remove unindexed temporary fetch files after their processes
        # have exited. Never remove complete packs, source or working assets.
        candidates = []
        for path in (git_dir/'objects/pack').glob('tmp_pack_*'):
            try:
                info = path.stat()
                if path.is_file() and info.st_uid == os.getuid():
                    candidates.append((path, info.st_ino))
            except FileNotFoundError:
                continue
        active = False
        for process in Path('/proc').iterdir():
            if not process.name.isdigit():
                continue
            try:
                command = (process/'comm').read_text().strip()
                cwd = (process/'cwd').resolve()
                if command in ('git', 'git-remote-http', 'git-remote-https') and cwd == root:
                    active = True
                    break
            except (OSError, PermissionError):
                continue
        if active:
            return 0
        removed = 0
        for path, inode in candidates:
            try:
                if path.stat().st_ino == inode:
                    removed += path.stat().st_size
                    path.unlink()
            except FileNotFoundError:
                pass
        return removed

    removed = incomplete_cache_cleanup()
    head, refs, index = git('rev-parse', 'HEAD'), git('for-each-ref'), git('ls-files', '--stage')
    missing = {line[1:] for line in git('rev-list', '--objects', '--all', '--missing=print').splitlines()
               if line.startswith('?')}
    fetch = wanted & missing
    required = sum(known[x]['ciphertext_bytes'] for x in fetch)
    if fetch and required > min(2400*1024*1024, shutil.disk_usage(cache).free-64*1024*1024):
        raise ValueError('Historical RAM-cache request exceeds the verified space budget')
    environment = dict(os.environ, GIT_OBJECT_DIRECTORY=str(cache),
                       GIT_ALTERNATE_OBJECT_DIRECTORIES=str(git_dir/'objects'))
    if fetch:
        print(f'Fetching {len(fetch)} verified historical ciphertext objects directly into RAM.', flush=True)
        subprocess.run(['git', '-c', 'gc.auto=0', '-c', 'fetch.negotiationAlgorithm=noop',
                        'fetch', 'origin', '--no-tags', '--no-write-fetch-head',
                        '--recurse-submodules=no', '--no-auto-maintenance', '--filter=blob:none', '--stdin'],
                       cwd=root, env=environment, input='\n'.join(sorted(fetch))+'\n', text=True, check=True)
    for oid in wanted:
        digest, size = hashlib.sha256(), 0
        process = subprocess.Popen(['git', 'cat-file', 'blob', oid], cwd=root, env=environment, stdout=subprocess.PIPE)
        with process.stdout:
            while chunk := process.stdout.read(1024*1024):
                digest.update(chunk)
                size += len(chunk)
        if (process.wait() or size != known[oid]['ciphertext_bytes']
                or digest.hexdigest() != known[oid]['ciphertext_sha256']):
            raise ValueError('Historical ciphertext size/SHA-256 differs')
    if (head, refs, index) != (git('rev-parse', 'HEAD'), git('for-each-ref'), git('ls-files', '--stage')):
        raise ValueError('Repository revision, refs or index changed during cache repair')
    removed += incomplete_cache_cleanup()
    print(f'PASS: {len(wanted)} historical ciphertext identities; {len(fetch)} refetched into RAM; '
          f'{removed} inactive incomplete-cache bytes removed; source/refs/index preserved.')


if __name__ == '__main__':
    restore(Path(__file__).resolve().parents[1])
