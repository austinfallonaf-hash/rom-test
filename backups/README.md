# Encrypted recovery snapshots

Latest snapshot: **title-logo-alpha**. ROBOPON and Caramel of the Seven Seas use
English bitmap lettering. Coverage: 4,049 drafts, 1,489 UI entries, 299 choices and
31 bitmap lines in thirteen resources. All 205 tests pass. See docs/title-logo-alpha.md.

Recovery index: `robopon64-title-logo-alpha-61EA20B5.zip.gpg.parts.json`.
The encrypted archive verifies **2,099 payload files**, plus its manifest,
including the original ROM, emulator, native EEPROM, current source and patch,
recovered graphic inputs and evidence. It excludes Git metadata and credentials.
The existing recovery passphrase stays outside Git and the archive.

The index records ordered AES256 ciphertext parts, whole-cipher/plaintext SHA256
and sizes, and the exact source revision. Each part is at most 96MiB. Verify the
part/whole hashes, stream the parts in order into GPG, then use tools/verify_backup.py
and tools/restore_backup.py on the decrypted ZIP. See RESTORE.md. Extraction verifies
the manifest first and preserves executable modes and safe relative symlinks.
Fresh recovery repeats all 205 tests, workspace/ROM/BPS proof and profile/save checks.

The preceding snapshot `robopon64-command-hud-alpha-2FB9C219.zip.gpg.parts.json`
retains 2,049 verified payload files, three local ciphertext parts and its verified
restore. Historical snapshots/source/patches remain in canonical GitHub history.
Keep the current and preceding verified recovery trees. Superseded challenge-banners
restoration (1,991 files) is checked against source, canonical assets and manifest;
46 extra files are preserved before generated-tree cleanup after fresh recovery.
Its old ROM is independently reproduced through its committed BPS before removal.

## Sparse backup checkout

Only the README and two newest ciphertext snapshots need working copies. Source,
refs, history and historical ciphertext objects remain in Git. The exact patterns are:

```text
/*
!/backups/*
/backups/README.md
/backups/robopon64-command-hud-alpha-*
/backups/robopon64-title-logo-alpha-*
```

The current checkpoint restores with no Git metadata. In the working partial clone,
run `python -m tools.restore_git_cache` FIRST after Cloud resume, before Git checks
or large writes. The immutable local/command-hud-evidence/git-ram-cache.json ledger
covers 28 historical ciphertext objects and references the unchanged collector
canonical SHA256 ledger. The disposable RAM alternate holds only published,
verified historical encrypted objects, within the existing 2400MiB bound. Source,
metadata, private assets and current/preceding snapshots stay persistent.

Cloud comparison can start an incomplete fetch before the helper runs. The helper
checks process activity before removing inactive incomplete packs. This resume
refetched all 28 verified identities directly into RAM and removed 864817152 such
inactive bytes. Use /dev/shm for archive/encrypt/decrypt/fresh-restore staging,
then move the verified recovery tree persistent and recheck it. Preserve original,
current/preceding ROMs, unmatched variants and historical recipes/research gzip.
