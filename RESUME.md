# Resume the Robopon 64 translation

Current milestone: **inventory-notices-alpha**: 4,049 native records, 976 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/inventory-notices-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 167 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/inventory-notices-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-layout.json \
  --graphics translation/parts-graphics.json --update-checksum --validate-moves --output local/inventory-notices-alpha.z64 --patch local/inventory-notices-alpha.bps
```

Apply `releases/inventory-notices-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `3F3D7C0F`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; header/bootcode edits remain forbidden.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-3F3D7C0F.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/inventory-notices-alpha.z64" \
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

Audit remaining genuine UI strings and graphics. New-game default names at
0x2213B4/0x2213BC remain Japanese; inspect name-input initialization, glyph/byte
limits and saving before changing them. Existing player/bot names remain data.
The candidate at 0x21E4D8 includes padding before already-translated Full at
0x21E4E0. Harvest starts at 0x1041B0, not the binary-prefixed 0x1041AF. Avoid
patching unverified raw-scan candidates or redoing these completed slots.

Use translation/inventory-notices-menu.json with unchanged graphics. This batch
adds 20 original allocations (inventory categories, instruction/full prefix,
name+discard suffixes, New/Held headings, six stat rows and four ship notices).
RAM/EP Latin labels are normalized. All 956 earlier UI entries and every other
ROM byte remain identical to training-results-alpha. All 167 tests pass.

The exact release ROM cold-boots from an isolated reference EEPROM copy.
File A retains day 2, 500G, player name グリアああ and Merlin's original stats,
Charm and Fire v1. The existing Gear canvas displays EQUIPPED/SPARE PARTS,
Charm and ATK7 / DEF8 / SPD0 / RAM10M correctly, with an empty spare list. No item or
part is changed. This is a regression check; none of the 20 new notice/overflow/
comparison contexts is reached. All 20 remain build/layout-validated. Normal
exit leaves reference/default/runtime EEPROM hashes identical. No in-game save
or savestate is used, and no earlier-ROM state is loaded.

The inventory intro conditionally prepends Inventory full. plus a newline to
Drop one item. The unchanged %s%s formatter appends either discard suffix to
a converted item name. Keep the suffix's leading newline and reserve 16 cells
for the name. Original format/call sites and the day 100 comparison remain exact.
Five stat call sites load signed16 directly; gear RAM multiplies by 10 and app
RAM adds 1 then multiplies by 10. Numeric reservations are 6/7 cells respectively.
All 458,752 source-value/layout cases retain original %3d fields, digit columns,
row widths and units. See docs/inventory-notices-alpha.md and private code proof.

UI O controls remain supported/preserved; the native dialogue codec is unchanged.
Keep all four graphics programs/owners, 107 guards, 184 Book allocations and final
64 FF bytes exact. There is no new tail storage. CRC1/CRC2 remain 603D64ED 4BB35E71.
Use separate reference EEPROMs and exact-ROM profiles, no older states or bed
saving during menu tests. Confirm screens before dependent input.

The private snapshot includes original/current ROMs, all historical patches,
emulator, source and evidence. Four older generated ROM working copies (Parts,
evolution, Recall and ship-actions) match shipped manifests/committed BPS and
independent Flips rebuilds. Remove those copies only after the new restore and
older ship-actions restore/source/canonical/extras checks; keep original,
current and preceding training-results ROMs and unmatched prototypes. Recover
an older target from its shipped patch and exact original:

```sh
local/flips-src/Flips-master/flips --apply releases/OLD-MILESTONE.bps \
  local/original.z64 local/restored-historical.z64
```

Check its target SHA-256 against the release manifest. The new private
local/inventory-notices-evidence/generated-rom-retention.json records all four
reproduction proofs. Earlier historical/transient cleanup ledgers remain.

Verify both ordered AES-256 parts, index and all three checksum files, then
restore into a new directory. Existing passphrase stays outside Git. Verify
payload/source hashes, modes, library symlink, native saves/evidence and all six
regenerated exact-ROM profile files. Current/preceding training-results encrypted
snapshots and verified restores are retained. The older 1,254-file ship-actions
restore/cipher is manifest/source/canonical checked, with 38 generated extras
preserved before cleanup after the new restore passes. Git/GitHub retain all
cipher history. Sparse patterns keep training-results and inventory-notices;
backups/README.md gives commands.

Update this handoff and PROJECT_STATE.json after each verified checkpoint.
