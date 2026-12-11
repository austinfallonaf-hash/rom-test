# Encrypted recovery snapshots

Latest snapshot: **impact-signs-alpha**, translating CRACK and the Clear Mirror /
Still Water sign idiom. Coverage: 4,049 drafts, 1,489 UI entries, 299 choices and 45
bitmap lines in eighteen resources. All 214 tests pass. See docs/impact-signs-alpha.md.

Recovery index: `robopon64-impact-signs-alpha-530F92DB.zip.gpg.parts.json`.
The encrypted archive verifies **2291 payload files**, plus its manifest,
including original ROM, emulator, native EEPROM, source/patch, recovered graphic
inputs and evidence. Git metadata and credentials are excluded. The existing
recovery passphrase stays outside Git and the archive.

The index records ordered AES256 parts, whole-cipher/plaintext SHA256 and sizes,
and exact source revision. Each part is at most 96MiB. Verify all hashes, stream the
ordered parts into GPG, then use tools/verify_backup.py and tools/restore_backup.py.
See RESTORE.md. Verification precedes extraction; executable modes/safe relative
symlinks are preserved. Fresh recovery repeats 214 tests, ROM/BPS/evidence/save/
profile and historical-recipe checks, then is copied persistent and reverified.

The preceding `robopon64-book-labels-alpha-C4F20FCE.zip.gpg.parts.json` retains
2,233 verified payload files, three local ciphertext parts and its verified restore.
Older Ready restoration (2,164 files) is source/canonical/manifest-checked; 50 extras
are preserved before cleanup after new recovery. Its ROM is independently
reproduced through its committed BPS before removal.

## Historical backups

HEAD keeps only current and preceding snapshots. HISTORY.json records 282 retired
paths and their immutable blob/tag/commit identities: 275 retain ready-banner-alpha,
and seven Ready files use book-labels-alpha. No history/tag is rewritten and no
canonical archive is deleted. To retrieve an older file using its catalog commit:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

The partial clone retrieves missing historical blobs from canonical GitHub.
Sidecars/indexes remain in the same archived tree. Use archive_backups --ref
PUBLISHED_TAG with two --keep filename prefixes when advancing checkpoints.
It verifies the canonical annotated tag and every retired file identity. Dry-run
is default; --apply changes the index/catalog. An existing snapshot must remain;
one keep prefix may name the pending new checkpoint.

## Workspace checkout

Exact sparse patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/HISTORY.json
/backups/robopon64-book-labels-alpha-*
/backups/robopon64-impact-signs-alpha-*
```

Run python -m tools.restore_git_cache first on resume. The inherited
local/book-labels-evidence/git-ram-cache.json is empty; the helper recreates the
standard alternate with zero eager historical downloads. Historical ciphertext
is fetched only on explicit requests. Source/history/refs, private assets, current
recovery and canonical snapshots remain intact. RAM-stage archive/encrypt/decrypt/
fresh recovery; persist/recheck before redundant-copy cleanup. Preserve original,
current/preceding ROMs, unmatched variants and historical recipes/research.
