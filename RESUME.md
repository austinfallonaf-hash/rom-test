# Resume the Robopon 64 translation

Current milestone: **title-options-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus nineteen bitmap captions. This is a partial English draft. See `docs/title-options-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 196 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/title-options-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/title-options-alpha.z64 --patch local/title-options-alpha.bps
```

Apply `releases/title-options-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `CD21BFE0`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-CD21BFE0.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/title-options-alpha.z64" \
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

Title mode resource 0x133 now reads STORY GAME / VS GAME in both dim and highlighted
states; audio resource 0x3EB reads STEREO / MONO. Original audio icons, palettes,
the complete raw-resource directory and all loader/code bytes remain exact.
Only the existing 4096-byte mode and 2048-byte audio pixel spans change. The new
CI4 reader guards the directory descriptor, palette plus pixels, native source
cache identity, dimensions, bounds and aliases before replacing indexed pixels.
No ROM-tail space or relocated allocation is used. Current graphics catalog:
title-options-graphics (19 captions / 7 resources). Menu/layout remain the
ending-rewards catalogs (1489 / 196), preserving all earlier work.

Exact ROM CD21BFE0B568A4A05E2A31EAB59606FD cold-boots from an isolated native
EEPROM. The title menu displays highlighted STORY GAME and STEREO. Z switches
the audio caption to MONO, retaining its sound icon; another Z restores STEREO.
Both complete native CI4 caches (mode 4096 and audio 2048 bytes) match the generated
atlases exactly. A enters the unchanged FILE A/B screen. Native File A retains
day 2 / 500G, saved player name グリアああ and Merlin's original stats, Charm and
Fire v1. The dim Story row and both VS Game rows are not observed being drawn;
full cache equality is not per-state gameplay coverage. Dummy audio is used, so
actual sound-output quality is not evaluated. No versus match, game progress,
item/name change, in-game save, savestate, old-ROM state or forced RAM write is
used. Normal exit leaves reference/default/runtime EEPROMs identical. Saved
Japanese names remain data. An earlier exploratory same-ROM boot reached an
attract demo; it was closed with its isolated EEPROM unchanged. Final captures
and log belong to this fresh cold boot, without loading that demo or any state.
Prior ending/language/hardware/full-game QA limits remain.

All 196 tests pass in source and clean restoration. Eight new cases cover native
CI4 tile/nibble order, gradients and outside pixels, original allocation and
palette retention, malformed/bounded inputs, aliases, transparency and mixed
program loader guards. The portable actual-ROM proof reproduces the prior ROM/
BPS, permits only two pixel allocations, checks original mode/audio crop loops
and overlay mapping, preserves all previous text/code/graphics/Latin/Book bytes,
and independently applies the new BPS with Floating IPS. CIC6102 stays exact.

Continue title-logo and opening-book images, other bitmap discovery, terminology/
context editing, ending/credit playback and name spelling, hardware/GB operations,
Collector sales, new Latin-name persistence and a full playthrough. The main
native table is drafted, not final prose. Discovery queues are incomplete and
unverified; they are not whole-game remaining counts. Saved names remain data.
No old-ROM state or forced gameplay is used.

Run python -m tools.restore_git_cache FIRST after Cloud resume. Keep current
title-options and preceding power-caption snapshots/restores. Superseded ending-
rewards recovery requires source/canonical/manifests/extras checks and new clean
recovery before cleanup. Preserve unmatched extras. Use ordered 96MiB parts and
/dev/shm staging; move verified restoration into persistent workspace and recheck.
Reproduce any older canonical ROM independently before removing it. Preserve the
original/current/preceding ROMs, unmatched variants, historical recipes and
lossless research gzip files.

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
