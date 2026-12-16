# Resume the Robopon 64 translation

Current milestone: **scene-selector-alpha**: 4,049 native records, 1,549 UI strings, 299 native choice blocks, plus forty-eight bitmap captions. This is a partial English draft. See `docs/scene-selector-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 214 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/scene-selector-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/file-action-art-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/scene-selector-alpha.z64 --patch local/scene-selector-alpha.bps
```

Apply `releases/scene-selector-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `0032E8A1`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-0032E8A1.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/scene-selector-alpha.z64" \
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

Fifteen scene-selector labels at 0x96178..0x96280 are English. Original text
pointers/event IDs, 60-byte table copy, index 0..14, formatter %d:%s and complete
selector/control function stay exact. It draws one selected event-code/label
pair at x50/y60/font8/scale1. Longest output is 20 characters/21 bytes with NUL,
ending at x210 within the original 128-byte buffer/320-pixel screen. Only the
fifteen text allocations and CIC6102 CRC1/CRC2 change. No playback/access enabled.

Exact ROM 0032E8A1E8BBF07C213813CFAFEF0606, CIC6102 6101414E B5E31C69,
cold-boots from an isolated native EEPROM. File A retains day 2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, the existing Start/Delete popup, ship wake,
pause and Merlin profile are observed. The developer scene selector is not
reached; all fifteen new labels remain build/reader-validated, with no new-label
visibility or scene playback claimed. No developer access, selected scene/event,
flag or gameplay state is enabled/forced. Normal exit leaves reference/default/
runtime EEPROMs identical. No item/name change, assignment, training charge,
in-game save, savestate, earlier-ROM state or forced RAM write occurs. Saved
Japanese names remain data. Earlier model/impact/sign/file-action/command/
challenge/ending/credit/Collector/Latin-name, language/hardware/GB/full-game
QA limits remain.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
rebuilds prior Bot Editor ROM/BPS, verifies fields/pointers/event IDs/formatter/
bounds/function/joins and every outside byte, then independently applies the BPS.
UI is 1,549; graphics remain 48 lines/19 resources. Continue developer data/menu
labels near 0x95AA0..0x95D4C, romanized debug terms, model viewer near 0x1ED084,
Book fallback 0x10DA0C and other formats/copies/context/native full-game QA.
Candidate scans do not establish a whole-game untranslated total. Saved names
remain data. Scene labels use provisional glossary names; no new plot claims.

Keep current Scene Selector and preceding Bot Editor snapshots/restores. HEAD
holds newest two; HISTORY.json preserves 317 retired paths under immutable
published anchors. Never rewrite history/tags or delete canonical snapshots.
Run restore_git_cache first: inherited Book RAM ledger stays empty, zero eager
historical downloads. The prior 45-ciphertext cache cleanup proof/recipe remains
under local/bot-editor-evidence; all source/history/current recovery is preserved.
Verify older Developer Status source/canonical/payload/extras and new recovery
before generated cleanup; independently reproduce its ROM through original+BPS.
Preserve original/current/preceding ROMs, unmatched research and historical recipes.
RAM-stage recovery, persist/recheck, then verified redundant cleanup. Native
helpers use PYTHONPATH=local/python; no old states or forced gameplay RAM.
