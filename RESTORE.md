# Restore this project

The latest private asset snapshot is the challenge-banners-alpha split encrypted ZIP
named in `backups/README.md`. Download all parts listed in the index and the checksum files.
Verify the part hashes, concatenate parts in the index order, verify the whole
ciphertext hash, decrypt with the existing recovery passphrase, then verify the
ZIP hash. `PROJECT_STATE.latest_encrypted_backup` points to the parts JSON index.
The exact commands are in `backups/README.md`.

Using the latest source checkout, run:

```sh
python tools/verify_backup.py /path/to/decrypted.zip
python -m tools.restore_backup /path/to/decrypted.zip /path/to/new-directory
```

The restore destination must not exist. The tool verifies all archive members
before creating it, preserves executable permissions and symbolic links, and
does not overwrite an existing workspace. The archive creates `rom-test/` within
the chosen directory. Git credentials and metadata are not archived.

The restored snapshot includes its original source. Keep the latest source
checkout and compare versions before moving restored private assets into it.
For the current checkpoint those assets live under ignored `local/`.

Follow `RESUME.md` for the current catalogs, native save and emulator setup.
Run `python -m tools.check_workspace --require-save` on the current source plus
restored assets, and `python -m unittest discover -s tests -q`.
For the configured Cloud checkout, run `python -m tools.restore_git_cache` before
Git freshness checks; a plain restored archive skips the cache step.
Add `--check-remote` when Git metadata and network access are available.

Recovery is tested in a separate empty directory, including executable modes
and the emulator library symlink. The current source has 197 tests and verifies
the challenge-banners-alpha ROM/BPS and reference EEPROM against the recorded hashes.
The earlier shop snapshot remains a historical backup with 238 payload files
and its original 71-test source suite.

The working repository uses Git promisor partial-clone storage plus non-cone
sparse checkout. Older source/patches/refs remain local; historical ciphertext
content is fetched from canonical GitHub when accessed. Current/preceding parts
are present. backups/README.md gives a filtered sparse clone and exact patterns.
Private assets are unaffected. The ZIP excludes Git metadata; an archive restore
does not inherit checkout configuration.

The automatic workspace diff eagerly fetches historical binary archives despite
-diff attributes. A bounded SHA-verified historical ciphertext cache uses a Git
RAM alternate; source/current/preceding/private assets remain persistent. See
backups/README.md for its resume procedure, especially after a tmpfs reset.
