# Resume the Robopon 64 translation

Current milestone: **book-name-alpha**: 4,049 native records, 1,573 UI strings, 299 native choice blocks, plus forty-eight bitmap captions. This is a partial English draft. See `docs/book-name-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 217 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/book-name-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/book-name-layout.json \
  --graphics translation/file-action-art-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/book-name-alpha.z64 --patch local/book-name-alpha.bps
```

Apply `releases/book-name-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `93B0D480`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-93B0D480.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/book-name-alpha.z64" \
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

The hardcoded Book species-ID 50 name at 0x10DA0C reads Bakemaru. Three original
readers and all ID/lookup/format/control logic remain intact. Nine new layout
words center ASCII names while preserving Japanese positions, scale populated/
empty list rows to 0.625 horizontally and the fixed special name to 0.75.
All fifty English names fit: longest indexed row 14 cells/105 pixels within 112.
Header/CIC6102 and all outside one 9-byte field/nine guarded words remain exact.

Two exact-ROM 93B0D48054AC8434C79D70AC2B89A7C0 cold boots use separate native EEPROM
copies, with CIC6102 EA932246 2097987A. File A retains day2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, Start/Delete, ship wake, pause and profile
are observed. Native navigation reaches the Bot Book console/list. Empty rows
and the populated 38:Merlin row use the new horizontal scale, remain readable,
align their indexes and fit the left pane. Merlin's right data panel retains
64 No./038, GB No./161, Caster/Water, 120cm/130kg and Logged1. Its biography page
and name plate are observed. The first pass stopped on unregistered row37;
its captures are labeled empty, not Merlin. The second pass reaches row38.
Bakemaru itself, its fixed-position heading and the new ASCII centering branch
remain build/reader-validated. No special species, registration flag or gameplay
state is enabled/forced. Mochimocchi's maximum-width row is bounded in source,
not observed natively. Normal exits leave reference/default/both runtime EEPROMs
identical. No item/name change, assignment, training charge, in-game save,
savestate, earlier-ROM state or forced RAM write occurs. Saved Japanese names
remain data. Earlier language/ending/hardware/GB/full-game QA limits remain.

All 217 tests pass in source and fresh recovery, including three new layout/fit
checks. Actual-ROM proof rebuilds prior Model Viewer ROM/BPS, checks field/
readers/branches/formatter, exercises actual centering MIPS and verifies all
name-row bounds, every outside byte/CIC6102 and independent BPS application.
UI 1,573/layout 205/graphics 48 in 19 resources. The broad uncompressed kana queue
is empty; this is not a whole-game completion claim. Continue romanized debug
terms, short/full-width/other encodings, copies/images, contextual editing,
ending/native/full-game/hardware QA and special-name visibility. Saved Japanese
names remain data. The full-width class-question placeholder remains intentional.

Keep current Book Name and preceding Model Viewer snapshots/restores. HEAD
holds newest two; HISTORY.json preserves 338 retired paths under immutable
published anchors. Never rewrite history/tags or delete canonical snapshots.
Inherited Book RAM ledger stays empty; restore_git_cache has zero eager downloads.
Bot Editor 45-ciphertext cache proof/recipe stays under local/bot-editor-evidence.
Verify older Data Menu source/canonical/payload/extras and new recovery before
cleanup; reproduce its ROM through original+committed BPS first. Preserve
original/current/preceding ROMs, unmatched research, historical recipes and assets.
RAM-stage recovery, persist/recheck, then verified redundant cleanup. Native
helpers use PYTHONPATH=local/python; no old states or forced gameplay RAM.
