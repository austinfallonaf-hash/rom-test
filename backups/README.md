# Encrypted recovery snapshots

Latest snapshot: **book-labels-alpha**, translating Legend of the Seven Seas on
two book textures. Coverage: 4,049 drafts, 1,489 UI entries, 299 choices and forty
bitmap lines in sixteen resources. All 214 tests pass. See docs/book-labels-alpha.md.

Recovery index: `robopon64-book-labels-alpha-C4F20FCE.zip.gpg.parts.json`.
The encrypted archive verifies **2,233 payload files**, plus its manifest,
including original ROM, emulator, native EEPROM, source/patch, recovered graphic
inputs and evidence. Git metadata and credentials are excluded. The existing
recovery passphrase stays outside Git and the archive.

The index records ordered AES256 parts, whole-cipher/plaintext SHA256 and sizes,
and exact source revision. Each part is at most 96MiB. Verify all hashes and stream
parts in order into GPG, then use tools/verify_backup.py and tools/restore_backup.py.
See RESTORE.md. Extraction verifies first and preserves executable modes/safe
relative symlinks. Fresh recovery repeats 214 tests, ROM/BPS/evidence/save/profile
and historical-recipe checks, then is copied persistent and reverified.

The preceding `robopon64-ready-banner-alpha-D15F6940.zip.gpg.parts.json` retains
2,164 verified payload files, three local ciphertext parts and its verified restore.
Older title-logo restoration (2,099 files) is source/canonical/manifest-checked;
48 extras are preserved before cleanup after fresh recovery. Its old ROM is
independently reproduced through its committed BPS before removal.

## Historical backups

HEAD keeps only current and preceding snapshots. Older files remain under published
release history. HISTORY.json records each path, Git blob, annotated tag object and
immutable commit. No history or tags are rewritten. To recover a historical file:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

Use that file's catalog commit. Git partial clone retrieves missing historical
blobs from canonical GitHub. All sidecars/indexes remain in the same archived tree.
Run tools.archive_backups --ref PUBLISHED_TAG with exactly two --keep filename
prefixes when advancing checkpoints. It checks the canonical tag and every retired
path. Dry-run is the default; --apply changes the current index and HISTORY.json.
One keep prefix may name the pending new checkpoint; an existing snapshot must stay.

## Workspace checkout

Exact sparse patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/HISTORY.json
/backups/robopon64-ready-banner-alpha-*
/backups/robopon64-book-labels-alpha-*
```

Run python -m tools.restore_git_cache first on resume. The new
local/book-labels-evidence/git-ram-cache.json is empty; the helper recreates the
standard alternate with zero eager historical downloads. Verified ciphertext-only
local cache removal frees 2356837304 persistent and 2511301009 RAM bytes after 64
canonical SHA/size and published-identity checks. All current source/recovery
blobs, history/refs and canonical snapshots remain. The baseline diff runs with
lazy fetching disabled. This replaces the earlier nearly-full 31-object RAM cache.
Use RAM staging for archive/encrypt/decrypt/fresh recovery, then persist/recheck
before redundant-copy cleanup. Keep original/current/preceding ROMs, unmatched
variants and historical recipes. Never delete canonical archived snapshots.
