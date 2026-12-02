# Resume the Robopon 64 translation

Current milestone: **gb-link-panels-alpha**: 4,049 native records, 1,300 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/gb-link-panels-alpha.md` for precise runtime coverage.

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
  --menu translation/gb-link-panels-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-copies-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/gb-link-panels-alpha.z64 --patch local/gb-link-panels-alpha.bps
```

Apply `releases/gb-link-panels-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `C0207496`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-C0207496.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/gb-link-panels-alpha.z64" \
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

The new catalog translates all 12 GB Link status/error cards: 34 used rows.
The bank 0x2095F0..0x20A388 has 290-byte cards: a signed 16 row count followed by
six 48-byte slots. Each used source is 16 glyphs/32 Shift-JIS bytes. Each target
is 16 printable ASCII cells with deliberate leading/trailing spaces. Do not trim.
Header counts, all source+NUL allocations, tail padding and unused rows remain.
The original reader at 1FF9C0 selects card*290+2+row*48. Its common glyph path
advances equally for ASCII/Japanese, so every row keeps its original total width.
X 64 and Y 167-7*count+14*row remain exact. The overlay delta is 7FEBC540.

Exact ROM C0207496253F6FDC71898ADDA0376696 cold-boots from an isolated reference
EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin's original
HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm and Fire v1. Existing Japanese
saved names remain data. Ship navigation reaches 2F/GB Link; Yes opens the native
GB Link screen. Its operation/information footer remains Japanese and is pending
translation. A subsequent A attempt displays the new three-line missing-Pak text:
Insert a / Transfer Pak in / the controller. It fits and is readable without
clipping. Cards 1 and 2 have identical translated rows; their exact physical source
copy is not resolved here. The visible English text is confirmed, with no per-
offset claim for either copy and no claim that both ran. Other error text and
in-access removal/retry/save branches remain build/reader-validated.
Normal exit leaves reference/default/runtime EEPROMs identical. No real Transfer
Pak or cartridge is attached; no transfer, in-game save, savestate, earlier-ROM
state, item/name change or forced error injection is used. The native check uses
Glide64mk2. Hardware compatibility/recovery, newly entered Latin-name persistence,
language/context review and full-game playthrough remain outstanding.


Only 34 original text allocations change relative to minigame-hud-alpha. CRC,
all code and prior 1,266 UI/4049 drafts/299 choices/128 words/graphics/Latin data/
184 Book allocations and final 64 FF remain exact. Actual-ROM proof executes
integer pointer/position sequences for all 12 cards and preserves every caller,
header and unused row. All 179 tests pass in source and clean restoration.
Earlier catalogs still reproduce their original ROM/BPS. See local/gb-link-panels-evidence.

Next: other GB operation/information/status tables, collector/shop notices,
credits and title/bitmap text. The kana discovery queue includes false positives
and debug text; it is not a remaining count. Context review, hardware, newly
entered Latin-name persistence and full playthrough remain. Use exact-ROM cold
boots, isolated native EEPROMs and precise offset coverage; never old states.

Keep current GB Link and preceding minigame-hud ciphertext/restores. Older
battle-cries restoration needs source/canonical/manifest/extras checks before
cleanup after new recovery passes. Use /dev/shm for reproducible ZIP/cipher/
decrypt/fresh-restore staging, then relocate verified restoration to persistent
/workspace/work and reverify it. Canonical assets remain persistent throughout.
Archive may need more than two 96 MiB parts: use its ordered index, never assume
part001/002 are the entire archive. Keep unique current/preceding sparse rules.

Five patch recipes in generated-builds.json independently reconstruct seven
historical generated copies, including private pre-release variants. Those
patches are preserved inside the new encrypted backup and verified after clean
restore before any eligible copy is removed. Only listed exact SHA/size matches
may be cleaned; original/current/preceding and unmatched ROMs stay. The recipe
proof accepts a project-root argument and recreates targets in temporary memory.
Keep credentials/passphrase outside Git and hash-check staging before cleanup.
