"""Keep two backup prefixes in HEAD; preserve older files under a published tag."""
import argparse
import json
from pathlib import Path
import re
import subprocess


def archive(root, ref, keep, apply=False):
    def git(*args):
        return subprocess.check_output(['git', *args], cwd=root, text=True).strip()

    if len(set(keep)) != 2 or any(not re.fullmatch(r'robopon64-[A-Za-z0-9_-]+', p) for p in keep):
        raise ValueError('Exactly two distinct backup filename prefixes are required')
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', ref) or git('cat-file','-t',ref) != 'tag':
        raise ValueError('Archive reference must be an existing annotated release tag')
    commit, tag_oid = git('rev-parse',ref+'^{}'), git('rev-parse',ref)
    remote = dict((line.split()[1],line.split()[0]) for line in
                  git('ls-remote','origin','refs/tags/'+ref,'refs/tags/'+ref+'^{}').splitlines())
    if remote.get('refs/tags/'+ref) != tag_oid or remote.get('refs/tags/'+ref+'^{}') != commit:
        raise ValueError('Canonical remote release tag differs')
    subprocess.run(['git','merge-base','--is-ancestor',commit,'HEAD'],cwd=root,check=True)
    if git('diff','--cached','--name-only','--','backups'):
        raise ValueError('Commit or clear existing staged backup edits first')

    def tree(revision):
        result = {}
        for line in git('ls-tree','-r',revision,'--','backups').splitlines():
            meta, path = line.split('\t',1)
            if path in ('backups/README.md','backups/HISTORY.json'):
                continue
            if not re.fullmatch(r'backups/[A-Za-z0-9_.-]+',path):
                raise ValueError('Unexpected backup path')
            result[path] = meta.split()[2]
        return result

    current, saved = tree('HEAD'), tree(ref)
    retired = {p:oid for p,oid in current.items() if not any(Path(p).name.startswith(k+'.') for k in keep)}
    if current and len(retired) == len(current):
        raise ValueError('At least one current snapshot must be retained')
    if any(saved.get(p) != oid for p,oid in retired.items()):
        raise ValueError('An older backup is absent or differs in the published release tag')
    path = root/'backups/HISTORY.json'
    catalog = json.loads(path.read_text()) if path.exists() else {'format_version':1,'files':{}}
    if catalog['format_version'] != 1:
        raise ValueError('Unsupported historical backup catalog')
    for p,oid in retired.items():
        record = {'git_blob':oid,'tag':ref,'tag_object':tag_oid,'commit':commit}
        old = catalog['files'].get(p)
        if old and old['git_blob'] != oid:
            raise ValueError('Historical backup identity changed')
        catalog['files'].setdefault(p,record)
    print(f'Verified {len(retired)} older paths under published tag {ref}; {len(current)-len(retired)} current paths retained.')
    if apply:
        # Only the current index changes. Historical trees/blobs/refs stay intact.
        path.write_text(json.dumps(catalog,indent=2,sort_keys=True)+'\n')
        subprocess.run(['git','add','--sparse','backups/HISTORY.json'],cwd=root,check=True)
        if retired:
            subprocess.run(['git','rm','--cached','--sparse','--quiet','--',*sorted(retired)],cwd=root,check=True)
    return retired


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--ref',required=True)
    p.add_argument('--keep',action='append',required=True)
    p.add_argument('--apply',action='store_true')
    args=p.parse_args()
    archive(Path(__file__).resolve().parents[1],args.ref,args.keep,args.apply)
