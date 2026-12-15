# Encrypted recovery snapshots

Latest: **bot-editor-alpha**, the original editor heading and seven status labels.
Coverage: 4,049 drafts, 1,534 UI entries, 299 choices and 48 bitmap lines in nineteen
resources. All 214 tests pass. Native developer editor access remains unconfirmed;
no edit function or access is enabled. See docs/bot-editor-alpha.md.

Recovery index: robopon64-bot-editor-alpha-30AAFE3B.zip.gpg.parts.json.
The encrypted archive verifies **2448 payload files**, plus manifest,
including original ROM, emulator, native EEPROMs, source/patches, recovered inputs
and evidence. Git metadata, credentials and the existing passphrase are excluded;
the passphrase remains outside Git and the archive.

The index records ordered AES256 parts of at most 96MiB, part/whole-cipher/
plaintext SHA256 and sizes, and source revision. Verify hashes, stream ordered
parts through GPG, then verify/extract with tools/verify_backup.py and
tools/restore_backup.py. See RESTORE.md. Executable modes and safe relative
symlinks are preserved. Fresh recovery repeats 214 tests, ROM/BPS/evidence/save/
profile/historical-recipe checks, then is persisted and verified again.

Preceding robopon64-developer-status-alpha-34B0B97D.zip.gpg.parts.json retains its
2,409-file manifest, three local ciphertext parts and verified restore. Older
Developer Menu restoration (2,373 files) is source/canonical/hash checked, with
52 extras preserved before generated cleanup after new recovery; its ROM is
independently reproduced through original+committed BPS before removal.

## Historical backups and cache

HEAD keeps only current and preceding snapshots. HISTORY.json records 310 retired
paths and immutable blob/tag/commit identities: 275 ready-banner-alpha entries,
plus seven each under book-labels, impact-signs, file-action-art, developer-menu
and developer-status alpha anchors. All historical snapshots remain recoverable;
no history/tag is rewritten or canonical archive deleted. Retrieve an older file:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

Missing blobs lazy-fetch from canonical GitHub. Forty-five retired loose
ciphertexts are size/SHA256 and published-tag/blob verified before local cache
removal, freeing 3,432,704,052 bytes. A retired-blob fetch into isolated RAM matches
the canonical identity. Source/HEAD/refs/index and current recovery remain intact.
The proof and recipe are in local/bot-editor-evidence. This removes discardable
local ciphertext cache copies; every published snapshot stays in history.

Use tools.archive_backups --ref PUBLISHED_TAG with two --keep filename prefixes
when advancing snapshots. It verifies canonical annotated tags and retired blob
identities. Dry-run is default; --apply changes index/catalog only. One prefix
may identify the pending snapshot. Sidecars/indexes remain in the archived tree.

## Workspace checkout

Exact sparse patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/HISTORY.json
/backups/robopon64-developer-status-alpha-*
/backups/robopon64-bot-editor-alpha-*
```

Run python -m tools.restore_git_cache first. The inherited empty ledger
local/book-labels-evidence/git-ram-cache.json recreates the standard alternate
with zero eager downloads. Source/history/refs, private assets and current
recovery stay persistent. RAM-stage archive/encryption/fresh recovery,
persist/recheck and remove only verified redundant copies. Preserve original,
current/preceding ROMs, unmatched research and historical recipes.
