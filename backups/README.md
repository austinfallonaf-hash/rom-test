# Encrypted recovery snapshots

Latest: **data-menu-alpha**, eight developer menu entries and three check headings.
Coverage: 4,049 drafts, 1,560 UI entries, 299 choices and 48 bitmap lines in nineteen
resources. All 214 tests pass. Native developer menu access remains unconfirmed;
original actions/readers stay intact. See docs/data-menu-alpha.md.

Recovery index: robopon64-data-menu-alpha-CF7E9C70.zip.gpg.parts.json.
Encrypted archive verifies **2,520 payload files**, plus manifest,
including original ROM, emulator, native EEPROMs, source/patches, recovered inputs
and evidence. Git metadata, credentials and the existing passphrase are excluded;
the passphrase remains outside Git and the archive.

The index records ordered AES256 parts of at most 96MiB, part/whole-cipher/
plaintext SHA256 and sizes, and source revision. Verify hashes, stream ordered
parts through GPG, then verify/extract with tools/verify_backup.py and
tools/restore_backup.py. See RESTORE.md. Executable modes and safe relative
symlinks are preserved. Fresh recovery repeats 214 tests, ROM/BPS/evidence/save/
profile/historical-recipe checks, then is persisted and verified again.

Preceding robopon64-scene-selector-alpha-0032E8A1.zip.gpg.parts.json retains its
2,484-file manifest, three local ciphertext parts and verified restore. Older
Bot Editor restoration (2,448 files) is source/canonical/hash checked, with 52
extras preserved before generated cleanup after new recovery; its ROM is
independently reproduced through original+committed BPS before removal.

## Historical backups and cache

HEAD keeps only current and preceding snapshots. HISTORY.json records 324 retired
paths and immutable blob/tag/commit identities: 275 ready-banner-alpha entries,
plus seven each under book-labels, impact-signs, file-action-art, developer-menu,
developer-status, bot-editor and scene-selector alpha anchors. Every historical
snapshot remains recoverable; no history/tag is rewritten or canonical archive
deleted. Retrieve:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

Missing blobs lazy-fetch from canonical GitHub. The Bot Editor 45-ciphertext
cache repair remains recorded under local/bot-editor-evidence, with canonical
tag/blob/part SHA256 and RAM-only retrieval proof. Current source/recovery and
all published snapshots remain. Use tools.archive_backups --ref PUBLISHED_TAG
with two --keep filename prefixes when advancing snapshots. It verifies canonical
annotated tags and retired blob identities. Dry-run is default; --apply changes
index/catalog only. One prefix may identify the pending snapshot.

## Workspace checkout

Exact sparse patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/HISTORY.json
/backups/robopon64-scene-selector-alpha-*
/backups/robopon64-data-menu-alpha-*
```

Run python -m tools.restore_git_cache first. Inherited empty ledger
local/book-labels-evidence/git-ram-cache.json recreates the standard alternate
with zero eager downloads. Source/history/refs, private assets and current
recovery stay persistent. RAM-stage archive/encryption/fresh recovery,
persist/recheck, then verified redundant cleanup. Preserve original/current/
preceding ROMs, unmatched research and historical recipes.
