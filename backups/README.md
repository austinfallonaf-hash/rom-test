# Encrypted recovery snapshots

Latest: **developer-menu-alpha**, eighteen original developer launch/tool labels.
Coverage is 4,049 native drafts, 1,507 UI entries, 299 choices and 48 bitmap lines
in nineteen resources. All 214 tests pass. Native developer access is unconfirmed;
no behavior/access is enabled. See docs/developer-menu-alpha.md.

Recovery index: robopon64-developer-menu-alpha-D8D54040.zip.gpg.parts.json.
The encrypted archive verifies **2373 payload files**, plus manifest,
including original ROM, emulator, native EEPROMs, source/patches, recovered inputs
and evidence. Git metadata, credentials and the existing recovery passphrase are
excluded. The passphrase remains outside Git and the archive.

The index records ordered AES256 parts of at most 96MiB, part/whole-cipher/
plaintext SHA256 and sizes, and exact source revision. Verify hashes, stream the
ordered parts through GPG, then verify/extract with tools/verify_backup.py and
tools/restore_backup.py. See RESTORE.md. Executable modes and safe relative
symlinks are preserved. Fresh recovery repeats 214 tests, ROM/BPS/evidence/save/
profile and five historical recipe checks, then is persisted and reverified.

Preceding robopon64-file-action-art-alpha-B58BB62F.zip.gpg.parts.json retains its
2,330-file manifest, three local ciphertext parts and verified restore. Older
Impact restoration (2,291 files) is source/canonical/hash checked, with 52 extras
preserved before generated cleanup after new recovery; its ROM is independently
reproduced through original+committed BPS before removal.

## Historical backups

HEAD keeps only current and preceding snapshots. HISTORY.json records 296 retired
paths with immutable blob/tag/commit identities: 275 ready-banner-alpha, seven
book-labels-alpha, seven impact-signs-alpha and seven file-action-art-alpha anchors.
All historical snapshots remain recoverable. No history/tag is rewritten or
canonical archive deleted. Retrieve an archived file using its catalog commit:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

The partial clone retrieves missing blobs from canonical GitHub. Sidecars/indexes
remain in that archived tree. Use tools.archive_backups --ref PUBLISHED_TAG with
two --keep filename prefixes when advancing snapshots. It checks canonical
annotated tags and retired blob identities. Dry-run is default; --apply changes
only the index/catalog. One prefix may identify the pending snapshot.

## Workspace checkout

Exact sparse patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/HISTORY.json
/backups/robopon64-file-action-art-alpha-*
/backups/robopon64-developer-menu-alpha-*
```

Run python -m tools.restore_git_cache first on resume. The inherited empty ledger
local/book-labels-evidence/git-ram-cache.json recreates the standard alternate
with zero eager historical downloads. History/refs, source/private assets and
current recovery remain persistent. RAM-stage archive/encryption/fresh recovery,
persist/recheck and remove only verified redundant copies. Preserve original,
current/preceding ROMs, unmatched research and historical recipes.
