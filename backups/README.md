# Encrypted recovery snapshots

Latest: **scene-selector-alpha**, fifteen original developer scene labels.
Coverage: 4,049 drafts, 1,549 UI entries, 299 choices and 48 bitmap lines in nineteen
resources. All 214 tests pass. Native selector access/playback remains unconfirmed;
no new developer access or playback action is enabled. See docs/scene-selector-alpha.md.

Recovery index: robopon64-scene-selector-alpha-0032E8A1.zip.gpg.parts.json.
The encrypted archive verifies **2484 payload files**, plus manifest,
including original ROM, emulator, native EEPROMs, source/patches, recovered inputs
and evidence. Git metadata, credentials and the existing passphrase are excluded;
the passphrase remains outside Git and the archive.

The index records ordered AES256 parts of at most 96MiB, part/whole-cipher/
plaintext SHA256 and sizes, and source revision. Verify hashes, stream ordered
parts through GPG, then verify/extract with tools/verify_backup.py and
tools/restore_backup.py. See RESTORE.md. Executable modes and safe relative
symlinks are preserved. Fresh recovery repeats 214 tests, ROM/BPS/evidence/save/
profile/historical-recipe checks, then is persisted and verified again.

Preceding robopon64-bot-editor-alpha-30AAFE3B.zip.gpg.parts.json retains its
2,448-file manifest, three local ciphertext parts and verified restore. Older
Developer Status restoration (2,409 files) is source/canonical/hash checked,
with 52 extras preserved before generated cleanup after new recovery; its ROM
is independently reproduced through original+committed BPS before removal.

## Historical backups and cache

HEAD keeps only current and preceding snapshots. HISTORY.json records 317 retired
paths and immutable blob/tag/commit identities: 275 ready-banner-alpha entries,
plus seven each under book-labels, impact-signs, file-action-art, developer-menu,
developer-status and bot-editor alpha anchors. Every historical snapshot remains
recoverable; no history/tag is rewritten or canonical archive deleted. Retrieve:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

Missing blobs lazy-fetch from canonical GitHub. The preceding Bot Editor
checkpoint's 45-retired-ciphertext cache repair remains recorded under
local/bot-editor-evidence, with canonical tag/blob/part SHA256 and RAM-only
retrieval proof. Current source/recovery and all published snapshots remain.
Use tools.archive_backups --ref PUBLISHED_TAG with two --keep filename prefixes
when advancing snapshots. It verifies canonical annotated tags and retired
blob identities. Dry-run is default; --apply changes index/catalog only. One
prefix may identify the pending snapshot. Sidecars/indexes stay in that tree.

## Workspace checkout

Exact sparse patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/HISTORY.json
/backups/robopon64-bot-editor-alpha-*
/backups/robopon64-scene-selector-alpha-*
```

Run python -m tools.restore_git_cache first. The inherited empty ledger
local/book-labels-evidence/git-ram-cache.json recreates the standard alternate
with zero eager downloads. Source/history/refs, private assets and current
recovery stay persistent. RAM-stage archive/encryption/fresh recovery,
persist/recheck, then verified redundant cleanup. Preserve original/current/
preceding ROMs, unmatched research and historical recipes.
