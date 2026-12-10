# Encrypted recovery snapshots

Latest snapshot: **ready-banner-alpha**, translating the shared challenge READY
banner. Coverage: 4,049 drafts, 1,489 UI entries, 299 choices and 32 bitmap captions
in fourteen resources. All 210 tests pass. See docs/ready-banner-alpha.md.

Recovery index: `robopon64-ready-banner-alpha-D15F6940.zip.gpg.parts.json`.
The encrypted archive verifies **2,164 payload files**, plus its manifest,
including original ROM, emulator, native EEPROM, current source/patch, recovered
graphic inputs and evidence. It excludes Git metadata and credentials. The
existing recovery passphrase stays outside Git and the archive.

The index records ordered AES256 parts, whole-cipher/plaintext SHA256 and sizes,
and the exact source revision. Each part is at most 96MiB. Verify all hashes and
stream the parts in order into GPG, then use tools/verify_backup.py and
tools/restore_backup.py on the decrypted ZIP. See RESTORE.md. Verification precedes
extraction; executable modes and safe relative symlinks are preserved. Fresh
recovery repeats 210 tests, ROM/BPS, evidence/save/profile and historical-recipe checks.

The preceding `robopon64-title-logo-alpha-61EA20B5.zip.gpg.parts.json` retains
2,099 verified payload files, three local ciphertext parts and its verified restore.
Historical snapshots/source/patches remain canonical in GitHub history. Keep
current and preceding recovery trees. Superseded command-hud restoration (2,049
files) is source/canonical/manifest-checked, with all extras preserved before
generated cleanup after fresh recovery. Its ROM is independently reproduced
through the committed BPS before removal.

## Sparse backup checkout

Source/history/refs and historical ciphertext stay in Git. Working copies keep
the two newest snapshots and this README with these exact patterns:

```text
/*
!/backups/*
/backups/README.md
/backups/robopon64-title-logo-alpha-*
/backups/robopon64-ready-banner-alpha-*
```

Run `python -m tools.restore_git_cache` FIRST after Cloud resume. New immutable
local/ready-banner-evidence/git-ram-cache.json covers 31 historical ciphertexts
and references the unchanged collector canonical SHA256 ledger. The disposable
RAM alternate contains only published verified historical encrypted objects.
The previous 36-ciphertext-only pack is partitioned into 33 persistent and three
RAM objects after isolated SHA/size checks, freeing 274847728 persistent bytes.
The helper rechecks all 31 with zero fetches; its 2400MiB bound is unchanged and
has less than 6MiB raw-object headroom. Check storage before the next checkpoint.
Do not blindly evict/refetch objects. Source/metadata/private assets and current
recovery data remain persistent. RAM-stage archive/encrypt/decrypt/fresh-restore,
then copy persistent and recheck before removing the redundant RAM tree. Preserve
original/current/preceding ROMs, unmatched variants and historical recipes/research.
