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

## Backup history and workspace storage

Only current and preceding snapshot files remain in HEAD. Older files remain
under their original published release history; backups/HISTORY.json records each
path, Git blob, annotated tag and immutable commit. No history or tag is rewritten.
To recover a historical file, use its catalog commit:

```sh
git show COMMIT:backups/FILENAME > /path/to/FILENAME
```

Git's partial clone retrieves missing historical blobs from canonical GitHub.
Run tools.archive_backups with --ref and exactly two --keep filename prefixes
when advancing checkpoints. Its default is read-only; --apply changes only the
current index after checking the published tag and every retired path identity.

The sparse checkout includes README, HISTORY.json and the two newest snapshots.
Run python -m tools.restore_git_cache first on resume to recreate the standard
alternate directory. The new ledger has zero eager historical objects. Verified
historical ciphertext-only local caches can be discarded after their published
identities and current-tree exclusion are checked; source/history/refs and current
recovery data stay intact. Full encrypted recovery remains independent of Git.
