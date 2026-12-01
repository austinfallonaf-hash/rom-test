# Resume the Robopon 64 translation

Current milestone: **interface-copies-alpha**: 4,049 native records, 1,079 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/interface-copies-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 175 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/interface-copies-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-copies-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/interface-copies-alpha.z64 --patch local/interface-copies-alpha.bps
```

Apply `releases/interface-copies-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `09975ECB`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-09975ECB.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/interface-copies-alpha.z64" \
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

Native Stars navigation is 1F -> Stars, with R held through both selections.
3F contains Bed/Pots/Deck. Wait for pause/ship fades to finish before navigation.

The earlier four-candidate exact-copy audit is closed. Its broader re-scan finds
zero matching longer UI copies, not zero untranslated strings in the game.
Inventory shorter/novel UI and bitmap text next. Simulator power headings and
opening book cover remain Japanese. See docs/remaining-work.md. Native-table
English drafts still cover 4,049 records; placeholders/portrait commands remain
untouched. Language editing, hardware, new-name persistence and full playthrough
checks remain. Do not infer a whole-game completion percentage.

This batch adds 31 UI strings and 18 title words: three six-word copies of the
existing ASCII/Japanese title reader fix. Each title requires its own guards.
ASCII lengths double before bytes*3; the original Japanese path is unchanged.
Old menus/layouts must still reproduce their original ROM/BPS. Current catalogs
use 128 layout words, preserving the original 110-word prefix.

Star Collection's 13 source records have 20-byte stride; twelve achievement rows
are copied to buffers 18 bytes apart and use fixed positions. Keep visible rows
at eight cells maximum. The six pairs retain story completion, successful GB
conversion, 100 battles, Dome S rank, 500 minigame clears and completed Bot Book.
Thresholds/events and their branches are unchanged. A/key/:OK use the original
fixed x 46/58/94 positions and fit one/three/four visible cells.

The GB success suffix intentionally reads built! with one leading and seven
trailing spaces. It retains the original 14-byte strlen and seven visible cells;
quoted-name formatting, centering and suffix X arithmetic remain original.
Do not trim those spaces. This suffix is separate from the copied title fix.
Format-only numeric separators, placeholders and debug labels remain unchanged.

The exact ROM 09975ECB71887086337222A04D31E6C4 cold-boots from an isolated native
reference EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin.
The reference EEPROM bytes, including the existing stats/items, remain exact. Native ship navigation reaches Stars; selecting
Yes at the existing facility prompt opens Star Collection. The new Stars title
is centered correctly on its plate. This save's six achievement cards remain
blank, so their twelve descriptions are not claimed as observed. Only the new
title at 0x99C20 is natively confirmed; the other 30 new labels and GB/selection
centering paths remain build-validated. No achievement is awarded or forced.
Normal exit leaves reference/default/runtime EEPROMs identical. No in-game save,
savestate, earlier-ROM state, GB transfer or bot/name change is used. Hardware,
new-name persistence and wider gameplay coverage remain outstanding.


All 175 tests pass in source and clean restore, including instruction execution
for all three title copies, Japanese preservation and missing-guard rejection.
Only 31 text allocations, 18 words and header CRC differ from inventory-overlays.
Preserve all 1,048 earlier UI, native records/choices, bitmap programs, Latin
keyboard/defaults, 184 Book allocations and final 64 FF bytes. The portable proof
and original caller disassembly are in local/interface-copies-evidence.

Current interface and preceding inventory-overlays snapshots/restores are kept.
The superseded 1,432-file Latin restore is source/canonical/manifest checked;
preserve its generated extras before removing it after the new restore passes.
Historical patches/ciphertext remain in Git/GitHub. Use 96 MiB chunks and stream
ordered parts through GPG to avoid redundant full-size staging copies. Verify
all part/whole-cipher/plaintext/manifest identities before cleanup. Ensure
sparse patterns uniquely include both current and preceding slugs and match
PROJECT_STATE/backups README. The recovery passphrase stays outside Git.
