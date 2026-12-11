# Encrypted recovery snapshots

Latest: **file-action-art-alpha**, translating START GAME, COPY DATA and DATA
LOTTO in a separate raw bitmap. Live use remains unclassified. Coverage is 4,049
native drafts, 1,489 UI entries, 299 choices and 48 bitmap lines in nineteen
resources. All 214 tests pass. See docs/file-action-art-alpha.md.

Recovery index: robopon64-file-action-art-alpha-B58BB62F.zip.gpg.parts.json.
The encrypted archive verifies **2330 payload files**, plus its manifest,
including original ROM, emulator, native EEPROMs, source/patches, recovered graphic
inputs and evidence. Git metadata, credentials and the existing recovery
passphrase are excluded; the passphrase remains outside Git and the archive.

The index records ordered AES256 parts of at most 96MiB, part/whole-cipher/
plaintext SHA256 and sizes, and exact source revision. Verify the hashes, stream
the ordered parts through GPG, then verify and restore with tools/verify_backup.py
and tools/restore_backup.py. See RESTORE.md. Executable modes and safe relative
symlinks survive extraction. Fresh recovery repeats 214 tests, ROM/BPS/evidence/
save/profile and historical-recipe checks; it is persisted and checked again.

Preceding robopon64-impact-signs-alpha-530F92DB.zip.gpg.parts.json retains its
2,291-file manifest, three local ciphertext parts and verified restore. Older
Book restoration (2,233 files) is source/canonical/hash checked, with 52 extras
preserved before generated cleanup after new recovery. Its ROM is independently
reproduced from the committed original+BPS before removal.

## Historical backups

HEAD keeps current and preceding snapshots. HISTORY.json records 289 retired
paths with immutable blob/tag/commit identities: 275 retain ready-banner-alpha,
seven retain book-labels-alpha and seven use impact-signs-alpha. These are the
published anchors holding the files; all historical snapshots remain recoverable.
No history/tag is rewritten or canonical archive deleted. Retrieve an older file:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

The partial clone retrieves missing blobs from canonical GitHub. Sidecars/indexes
remain in the same archived tree. Use tools.archive_backups --ref PUBLISHED_TAG
with two --keep filename prefixes when advancing snapshots. It checks canonical
annotated tags and retired blob identities. Dry-run is default; --apply changes
only the index/catalog. One prefix may identify the pending new snapshot.

## Workspace checkout

Exact sparse patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/HISTORY.json
/backups/robopon64-impact-signs-alpha-*
/backups/robopon64-file-action-art-alpha-*
```

Run python -m tools.restore_git_cache first on resume. The inherited empty ledger
local/book-labels-evidence/git-ram-cache.json recreates the standard alternate
with zero eager historical downloads. History/refs, source/private assets and
current recovery remain persistent. RAM-stage archives/encryption/fresh recovery,
persist/recheck and then remove only verified redundant copies. Preserve original,
current/preceding ROMs, unmatched variants, historical recipes and research.
