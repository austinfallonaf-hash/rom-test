# Resume the Robopon 64 translation

Current milestone: **file-action-art-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus forty-eight bitmap captions. This is a partial English draft. See `docs/file-action-art-alpha.md` for precise runtime coverage.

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
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/file-action-art-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/file-action-art-alpha.z64 --patch local/file-action-art-alpha.bps
```

Apply `releases/file-action-art-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `B58BB62F`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-B58BB62F.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/file-action-art-alpha.z64" \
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

Raw CI4 resource 0x131 now reads START GAME, COPY DATA and DATA LOTTO, preserving
its orange/blue/green palette and dark shadows. It is a separate file-action
bitmap; its exact live use remains unclassified. No direct a0-create reference
was found. The three a1 immediate values 0x131 are not resource-use proof.
Only the original 2048-byte pixel allocation changes; the lower sixteen blank
rows, palette, descriptor/directory and all other ROM bytes stay exact.

Exact ROM B58BB62F48C8EB4FE26B763DE93089D6 cold-boots from an isolated native
EEPROM. File A retains day 2/500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. The file screen,
existing Start/Delete popup, ship wake, pause menu and Merlin profile are observed.
Resource 0x131 is absent from a 100-slot sprite-cache snapshot during File A
load/status navigation. None of its three new lines is claimed observed; all
remain build-validated, and the bitmap's exact live menu use is unclassified.
Normal exit leaves reference/default/runtime EEPROMs identical. No item/name
change, assignment, training charge, in-game save, savestate, earlier-ROM state
or forced RAM write is used. Saved Japanese names remain data. Earlier model,
impact/sign/command/challenge/ending/credit/Collector/Latin-name, language,
hardware/GB and full-game QA limits remain.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
rebuilds the prior Impact ROM/BPS, permits only that allocation, checks outside
pixels and every other ROM byte, and independently applies the cumulative BPS.
Continue raw kind 4/other image inventory, short/novel UI and developer text
classification, contextual editing and full-game QA. Earlier native model,
impact/sign, command/challenge, ending/credit/Collector, Latin-name persistence
and hardware/GB limits remain. Saved Japanese names are data.

HEAD keeps current File Action and preceding Impact snapshots. HISTORY.json
preserves 289 retired paths under their immutable release anchors; no history or
tag is rewritten. Run restore_git_cache first: inherited Book RAM ledger is
empty, with zero eager historical download. Older ciphertext lazy-fetches only
on explicit request. Archive older paths with tools.archive_backups after
verifying the published tag (dry-run default; --apply index/catalog only).
Verify older Book restore source/canonical/manifests/extras and new recovery
before generated cleanup; independently reproduce its ROM from committed BPS.
Keep original/current/preceding ROMs, unmatched variants and historical recipes.
RAM-stage recovery, persist/recheck, then remove only verified redundant copies.
Native desktop helpers use PYTHONPATH=local/python; no old states or forced RAM.
