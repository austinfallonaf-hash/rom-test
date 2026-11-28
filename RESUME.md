# Resume the Robopon 64 translation

Current milestone: **training-results-alpha**: 4,049 native records, 956 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/training-results-alpha.md` for precise runtime coverage.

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
  --menu translation/training-results-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-layout.json \
  --graphics translation/parts-graphics.json --update-checksum --validate-moves --output local/training-results-alpha.z64 --patch local/training-results-alpha.bps
```

Apply `releases/training-results-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `76C2393A`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; header/bootcode edits remain forbidden.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-76C2393A.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/training-results-alpha.z64" \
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

Audit remaining ship/service/name-entry UI, including actual string starts at
0x104524, 0x104538, 0x104550 and 0x10459C. Ignore binary-prefixed scan candidates;
the harvest question begins at 0x1041B0 and was already translated. Use
translation/training-results-menu.json with the unchanged graphics catalog.
The 34 new entries cover chore/training/practice/ghost results and five duplicate
activity labels. All 922 earlier UI entries and every byte outside the new text
allocations remain identical to ship-actions-alpha. All 167 tests pass. See
docs/training-results-alpha.md.

The exact release ROM cold-boots from an isolated reference EEPROM copy.
File A retains day 2, 500G, player name グリアああ and Merlin's original stats,
Charm and Fire v1. The simulator assigns Merlin to both teams and enters a
native practice fight. After defeat, the new message at 0x1047F0 reads Train
your bots, / then try again! on two lines within the original window. A dismisses
it and returns to the ship. The post-practice profile retains the original stats,
Charm and Fire v1. Only this new result slot is observed; the other 33 entries,
including chore/training/ghost results and O controls, remain build/code-validated.
Normal exit leaves reference/default/runtime EEPROM hashes unchanged. No in-game
save or savestate is used; no earlier-ROM state is loaded. Audio is dummy.

The UI parser consumes O plus exactly three decimal digits, emits 2009 plus one
parameter and executes that command without a glyph. O333 remains 2009:014D;
O331/O026/O332 also retain their arguments, order and page/color context. The
build validator now accepts and checks these controls, with three focused tests.
The native dialogue codec remains unchanged. Original parser/handler code and
its queued request/consumer remain exact; evidence includes source bytes and
disassembly. Numeric fields reserve eleven cells for signed 32-bit decimal values;
item/activity names reserve sixteen on their own line and bot names eleven.

Private local/training-results-evidence holds screenshots, complete log, source/
target allocations, code proof, native save and portable verify_actual.py.
coverage.json distinguishes observed result slots from build-only entries.
Do not infer a played result, audible effect or hardware check from static code
proof. Saved player name グリアああ and Merlin nickname remain existing data.

Keep all four resource programs/owners, 107 layout guards, 184 Book allocations
and final 64 FF bytes exact. There is no new ROM-tail space. CRC1/CRC2 remain
603D64ED 4BB35E71. Original/current/preceding and unmatched prototypes remain;
historical generated ROMs were removed only after independent BPS reproduction.
To regenerate one from its exact original and cumulative patch:

```sh
local/flips-src/Flips-master/flips --apply releases/OLD-MILESTONE.bps \
  local/original.z64 local/restored-historical.z64
```

Check the corresponding release-manifest target hash before use. Use separate
reference EEPROM copies and exact-ROM profiles; no older states or unverified
Up/A near the bed. R navigation always starts at 3F; 2F lists Helm, GB Link,
Btl Sim, Book, Doctor. Confirm screens before dependent input.

The AES-256 snapshot includes original/current ROMs, historical patches, emulator,
source and evidence. Verify both ordered parts, index and all three checksum
files, then restore into a new directory. Existing passphrase stays outside Git.
Check payload/source hashes, executable modes, library symlink, saves/evidence
and all six regenerated exact-ROM profile files.

Current/preceding ship-actions snapshots and verified restores are retained.
The older 1,200-file Recall restore is manifest/source/canonical/cipher verified;
38 generated extras are preserved before cleanup after the new restore passes.
Historical ciphers remain in Git/GitHub. Sparse patterns keep ship-actions and
training-results; backups/README.md gives commands.

Update this handoff and PROJECT_STATE.json after each verified checkpoint.
