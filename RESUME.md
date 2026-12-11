# Resume the Robopon 64 translation

Current milestone: **impact-signs-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus forty-five bitmap captions. This is a partial English draft. See `docs/impact-signs-alpha.md` for precise runtime coverage.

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
  --graphics translation/impact-signs-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/impact-signs-alpha.z64 --patch local/impact-signs-alpha.bps
```

Apply `releases/impact-signs-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `530F92DB`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-530F92DB.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/impact-signs-alpha.z64" \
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

CI8 resource 0x314 now reads CRACK for the sound effect グキッ. Its original popup
create, 4x scale, position 300/200/100, 80-tick state and conditional 50-tick hide remain
exact, with overlay joins guarded. Atlas 0x101 now reads CLEAR / MIRROR and STILL /
WATER. The source signs use traditional right-to-left 鏡明 / 水止, giving 明鏡止水
(clear mirror/still water, a calmness idiom). Their exact live mesh/UV use remains unclassified; immediate 0x101 constants found
in code were flags/values, not established texture readers. Only the original
32768/2048-byte CI8 pixel allocations change. Background columns preserve the sign
plates; frames and all outside pixels/palettes/directories and earlier work stay
exact. No new renderer/code/storage is used.

Exact ROM 530F92DBFE4ED7D41E598B40C69DE040 cold-boots from an isolated native
EEPROM. File A retains day 2/500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Native return to the
bedroom displays the 3F Bed/Pots/Deck navigation submenu. A further navigation
attempt does not visibly reach Deck; captures named deck-* are attempts, not
proof of that destination. Z/C-down/C-left attempts capture black scene frames;
Start subsequently displays the responsive pause menu. A later B capture is a
partial scene transition. This check does not classify those transition views.
Neither 0x101 nor 0x314 appears in the inspected final 100-slot sprite cache.
All five new caption lines remain build-validated; their live appearance and
exact sign room/mesh/UV use are unconfirmed. No new caption is claimed observed.
Normal emulator exit leaves reference/default/runtime EEPROMs identical. No
assignment, training charge, match, gameplay progress, item/name change, in-game
save, savestate, older-ROM state or forced RAM write is used. Saved Japanese names
remain data. Earlier model/command/challenge/ending/credit/Collector/Latin-name,
language, hardware and full-game QA limits remain.

All 214 tests pass in source and fresh recovery. Existing CI8 alpha/alias/dimension/
stream/raster guards apply unchanged. The actual-ROM proof reproduces prior Book
ROM/BPS, permits only the two raw pixel allocations, verifies all outside pixels,
original impact create/scale/position/lifetime/joins and independent Flips/checksum.

Continue unclassified file-action 0x131 use, raw kind 4/other image formats, novel or
short UI/developer-text classification and contextual language editing. Other
model/opening label variants, command/challenge gameplay, ending/credits/names,
Collector sales, Latin-name persistence and hardware/GB/full-game QA remain.
Saved Japanese names are data. Atlas/candidate counts are not untranslated totals.

HEAD retains only current/preceding ciphertext snapshots. Older files stay under
published release history with immutable blob/tag/commit identities in
backups/HISTORY.json. No history or tag is rewritten. Run restore_git_cache first
to recreate the standard empty alternate; there are zero eager historical downloads.
Historical blobs lazy-fetch only when explicitly requested. Use archive_backups
--ref PUBLISHED_TAG with two --keep filename prefixes before retiring snapshot
paths (dry-run default; --apply index/catalog only). Never delete canonical archives.

Keep current impact-signs and preceding book-labels snapshots/restores. Superseded
Ready cleanup requires source/canonical/manifests/extras checks, new clean recovery
and independent BPS reproduction. Preserve original/current/preceding ROMs,
unmatched variants and historical recipes/research gzip. RAM-stage archives/fresh
recovery, persist/recheck and then clean redundant copies. Native desktop helpers
use PYTHONPATH=local/python. Never use old-ROM states or force gameplay RAM.
