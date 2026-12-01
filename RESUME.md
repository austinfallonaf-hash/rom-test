# Resume the Robopon 64 translation

Current milestone: **minigame-hud-alpha**: 4,049 native records, 1,266 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/minigame-hud-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 179 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/minigame-hud-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-copies-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/minigame-hud-alpha.z64 --patch local/minigame-hud-alpha.bps
```

Apply `releases/minigame-hud-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `1C2F9715`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-1C2F9715.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/minigame-hud-alpha.z64" \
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

New catalog adds 22 minigame pause and quota/dash/count/time labels across six
independently mapped overlays. Play/End preserve the original four/three-cell
pause widths and both selected/unselected positions. Goal/Down/Dash/Rem numeric
fields preserve signed16 formats. The separate Goal copy includes its original
seven-byte allocation and termination; four cells end at 228 before the value's
x 230. All signed16 values fit the traced screen/neighbor boundaries.

The boat timer keeps %2ld/%02ld. Its source subtracts elapsed hundredths from 3000,
uses the zero literal for nonpositive results, then divides by 100/remainder.
Both target paths use nine cells at x 185 and fit the original local buffer.
Builder now accepts long decimal %ld, preserves exact length/padding modifiers
and reserves eleven cells by default; the observed two-cell fields are explicit.
Other length modifiers remain rejected. Four new tests bring the suite to 179.

The exact ROM 1C2F9715A9E097BBE6EA4919A73AE2A9 cold-boots from an isolated
reference EEPROM copy. File A retains day 2, 500G, the existing player name
グリアああ and Merlin with HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm
and Fire v1. Existing saved Japanese names remain unchanged data. Bot list and
status panels are observed. Attempts to enter the task column return to the
profile or leave the bot list displayed; training is not started. No new pause,
quota, dash, count or timer label is observed. All 22 new offsets remain
build/layout-validated; six-module gameplay coverage is not claimed.
Normal exit leaves reference/default/runtime EEPROMs identical. No in-game save,
savestate, earlier-ROM state, training charge, assignment, item/name change or
GB transfer is used. Native evidence uses the established Glide64mk2 setup.
Language/context review, new Latin-name persistence, full playthrough and
hardware checks remain outstanding.


Only 22 text allocations differ from battle-cries-alpha; CRC and all game code
remain exact. All 1,244 earlier UI entries (including 165 cries), 4,049 drafts,
299 choices, 128 layout words, four bitmap replacements, Latin keys/defaults,
184 Book allocations and final 64 FF remain. Portable proof covers every caller,
six mappings, 24 pause draw sites, exhaustive signed16 bounds and 3001 timer states;
previous catalogs still reproduce. See local/minigame-hud-evidence.

Next trace GB/Transfer Pak errors, collector/shop text and credits. Title captions
and remaining images still need discovery. The kana audit queue includes false
positives/debug text and is not a whole-game count. New-name persistence, language
review, full playthrough and hardware remain. Respect precise native coverage.

Keep current minigame-hud and preceding battle-cries encrypted snapshots/restores.
The superseded interface-copies restore requires source/canonical/manifest/extras
checks before removal after new recovery passes. With limited workspace disk,
use /dev/shm only for reproducible ZIP/cipher/decrypted/fresh-restore staging.
After proof, remove the verified superseded restore and relocate the new restored
tree into /workspace/work, then recheck payload identities. Canonical private
assets and completed restores remain persistent. Hash-check before staging
cleanup; sparse patterns must uniquely include current/preceding slugs and agree
with PROJECT_STATE/backups README. The passphrase stays outside Git.
