# Resume the Robopon 64 translation

Current milestone: **credits-alpha**: 4,049 native records, 1,487 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/credits-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 187 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/credits-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/credits-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/credits-alpha.z64 --patch local/credits-alpha.bps
```

Apply `releases/credits-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `B29C7F33`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-B29C7F33.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/credits-alpha.z64" \
tools/emulator.sh --windowed --gfx mupen64plus-video-glide64mk2 --audio dummy \
  --input mupen64plus-input-sdl --rsp mupen64plus-rsp-hle
```

Return = Start; left Shift = A; left Control = B; arrows = stick; c = R; Escape = quit. R opens navigation: use 3F/Pots for gardening and 2F/Btl Sim for practice battles. Face the facility and walk toward it before pressing A. Wait for transitions and text to finish.

Cold-boot new builds and use native EEPROM for persistence checks. Historical
savestates belong to their exact ROMs and cannot validate this build. In particular,
`local/fire-blue-story-evidence/opening-502.st0` belongs only to the preceding
ROM MD5 `07EC747C6805124E327FC2A1872EED28`; never load it on this build. That earlier
checkpoint checked opening records 502–509. New late-dialogue event triggers and the earlier Sunny/Water/Fire Blue
branches, including 831's page, await playthrough. The
current native-A cold boot checks the file/ship/pause displays and save contents.

## Recovery

The latest encrypted archive is identified by `PROJECT_STATE.json` and `backups/README.md`. It uses the existing recovery passphrase, kept outside Git. Verify the encrypted and decrypted checksums, then:

```sh
python tools/verify_backup.py /path/to/decrypted.zip
python -m tools.restore_backup /path/to/decrypted.zip /path/to/new-directory
```

The destination must not exist. Verification precedes extraction; executable modes and safe relative symlinks are preserved. It creates `rom-test/` within the destination. Keep the latest source checkout and compare versions before moving restored private assets into it. See `RESTORE.md`.

Keep the latest verified restore tree. Superseded restore-test trees and decrypted
staging ZIPs under `/workspace/work/` can fill the workspace. Before removing a
test tree, preserve its manifest and confirm its files have no changes. Extra
files must match canonical copies; preserve unmatched files. Remove a
superseded staging ZIP only when its hash matches a recorded backup checksum.
Encrypted snapshots, source checkouts and canonical ROM/save assets are separate
from these generated test copies.

## Next work

All 83 nonblank credit fields are drafted: 22 roles and 61 names/groups across
23 fixed 554-byte cards at 0x1B3D80. Full role/name allocations are 40/32 bytes;
allocation_bytes explicitly guards original source+NUL and every zero padding
byte. UI/BPS overlaps use the complete field size. Do not enlarge allocations
without tracing their original reader/boundaries. Credit entries require exact
field locations/sizes and all fifty width-reader guards.

The three original strlen call addresses remain exact. Its v0/v1-only code leaves
t0 intact. Reader changes classify the first byte, double ASCII lengths, then use
the original *6 width calculation; Japanese and ten active spacer fields preserve
all original dimensions. Header font12, name font8, fifteen-pixel indent, thirteen-
pixel row step, card counts/heights, unused fields and FFFF sentinel stay exact.
All 23 final groups fit horizontally; maximum centered width 264. Current catalogs
are credits-menu 1487 / credits-layout 190, retaining the previous 1404 /140 exactly.

The exact ROM B29C7F3353D18182DB389E44BB1CC62A cold-boots from an isolated
reference EEPROM. File A retains day2/500G, player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese names
remain unchanged data. This is a native cold-load/status regression only: the
ending is not reached, so none of the 83 new credit fields is claimed observed.
All 23 cards are build/reader-validated, including fixed field guards, original
spacer/unused fields, counts/sentinel, actual MIPS pointer/width execution and
maximum centered width 264. Ending glyph rendering, card animations and official
name spellings still need review in context. No gameplay progress, item/name
change, in-game save, savestate, old-ROM state or forced RAM value is used.
Normal emulator exit leaves reference/default/runtime EEPROMs identical.


All 187 tests pass in source and clean restoration. New tests cover full-field
zero guards/budgets/overlaps, MIPS card addresses, ASCII/Japanese width behavior
and required layout/allocation rejection. Actual-ROM proof checks every field,
card/caller/width and unchanged padding/counts/unused rows/sentinel, reproduces
the prior ROM/BPS and independently applies the new BPS. See local/credits-evidence.

Names are kana-based romanization drafts. Selected spellings are checked against
related Robopon credits; this is not proof of every official Latin spelling. Next:
ending reward text at 0x1B6F90, other module/default text (Caramela 0x1D2320), title/
bitmap inventory and language/context review. Ending playback, full-game QA,
real GB transfer/recovery, Collector sales and new Latin-name save/reload remain.
The unverified kana scan includes debug strings/false positives; it is not a
whole-game remaining translation count. Never use older-ROM emulator states.

Keep current credits and preceding detail-panel backups/restores. Superseded
Collector restoration requires source/canonical/manifests/extras checks and new
clean recovery before cleanup. Use all ordered 96MiB parts. Stage reproducible
ZIP/cipher/decrypt/restore in /dev/shm, move the verified restore into persistent
workspace and reverify hashes/modes/profile. Preserve five historical patch
recipes; seven old raw copies were already removed, so repeat proof, not deletion.
Nine previews/nine research builds remain losslessly gzipped. A superseded ROM
requires committed original+patch reproduction before cleanup after new recovery.

Promisor/sparse Git and the bounded historical RAM cache remain unchanged. Source,
refs, private assets and current/preceding ciphertext stay persistent; restore
assets are independent of the Git cache. Follow the cache reset guidance below.

The workspace's automatic comparison against its original base eagerly fetches
historical backup blobs even when Git attributes disable text diffs. A bounded
historical ciphertext cache therefore uses the standard Git alternate
/dev/shm/robopon-historical-git-cache (about 1.9 GiB); source, refs, metadata,
private assets and current/preceding ciphertext remain persistent. The RAM cache
contains only remotely backed, SHA-verified historical encrypted objects. Its
ledger is local/collector-interface-evidence/collector-git-ram-cache.json.
If tmpfs is reset, recreate the empty alternate directory before Git access:

```sh
mkdir -p /dev/shm/robopon-historical-git-cache/pack
```

Normal promisor retrieval can refill missing objects from canonical GitHub.
On a limited disk, move only SHA-verified historical ciphertext-only promisor
packs into the bounded RAM alternate before builds, preserving source/current/
preceding objects. Allow room for archive/decrypt/restore staging. Do not repeatedly
evict the cache during an active workspace diff; that triggers duplicate downloads.
Inactive incomplete fetch packs contain no committed objects and may be removed
after checking no process holds them. The encrypted recovery ZIP excludes Git
metadata; restored private assets do not depend on this cache.
