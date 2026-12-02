# Resume the Robopon 64 translation

Current milestone: **gb-operations-alpha**: 4,049 native records, 1,360 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/gb-operations-alpha.md` for precise runtime coverage.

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
  --menu translation/gb-operations-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-copies-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/gb-operations-alpha.z64 --patch local/gb-operations-alpha.bps
```

Apply `releases/gb-operations-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `D9641364`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-D9641364.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/gb-operations-alpha.z64" \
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

The new catalog adds 60 entries: 38 colored warning rows, 13 guide rows, six loading/
save rows and three operation labels. Colored messages and status use 288-byte
cards/six 48-byte rows; guides use 384-byte cards/six 64-byte rows. All 57 translated
rows remain 16 visible cells and preserve their exact color-control sequences,
source+NUL allocations and original padding. All 69 blank rows remain original.
The operation labels keep fixed x 94/y 58+16*index and fit the original eleven-cell
common menu field. Their three pointers and stack table are unchanged.

Cartridge-title identifiers at 0x20BC48..20BEA8 are matching data, not display text;
leave them exact. The reader/position arithmetic and color/Japanese/ASCII paths
stay original. Saving after swaps and the once-per-day food limit remain explicit.

Exact ROM D964136471F5B6F015A715DB5CB4A392 cold-boots from an isolated reference
EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin's original
HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm and Fire v1. Saved Japanese
names remain unchanged data. Native navigation reaches 2F/GB Link. Yes displays
the new N64/GB swap guide; Down selects the File A/B stored-bot guide; another
Down after returning selects the food guide. All thirteen guide rows fit and
retain their colored highlights. Both swap pages explicitly say Swapping will
save your game. A on the File A/B option displays File B is / not present.
Those two new status rows are observed. Fifteen exact new offsets are confirmed.
The three upper menu labels were not visible in this check and remain build-only.
A on the food option displays the missing-Transfer-Pak prompt. Its identical
plain/colored copies prevent a new per-offset claim, so it is regression-only.
Normal exit leaves reference/default/runtime EEPROMs identical. No physical
Transfer Pak/cartridge, successful swap/food creation, in-game save, savestate,
earlier-ROM state, item/name change or forced error injection is used. File B
was already absent. Other 45 new entries remain build/reader-validated. Native
checking uses Glide64mk2. Real transfers/saves/recovery, new Latin-name persistence,
context review, hardware and full playthrough remain outstanding.


Only 60 text allocations change relative to gb-link-panels-alpha. CRC/game code,
all 1,300 earlier UI, 4,049 drafts, 299 choices, 128 words, graphics/Latin and 184 Book
allocations/final 64 FF remain exact. All 179 tests pass in source and clean restore.
The actual-ROM proof executes the fixed-table address/position sequences, checks
every row/blank/padding/color guard, retains cartridge matching data and reproduces
the preceding ROM/BPS and current independent Flips target. See local/gb-operations-evidence.

Next: other module copies, collector/shop notices, credits, title/bitmap text and
context review. Real GB transfer/recovery, hardware, newly entered Latin-name
persistence and full playthrough remain. The candidate queue includes debug text
and false positives; it is not a whole-game untranslated count. Use isolated native
EEPROMs/exact-ROM cold boots; never old states.

Keep current GB operations and preceding GB Link snapshots/restores. Superseded
minigame-hud restoration needs source/canonical/manifest/extras checks before
cleanup after new recovery. Use /dev/shm for reproducible archive/decrypt/fresh-
restore staging, then relocate verified restoration to persistent /workspace/work.
Use every numbered 96 MiB part from the ordered index, not only the first two.
The five older generated-build recipes remain recoverable; their seven listed
raw copies were already cleaned. Re-run their rebuild proof, not their deletion.
A newly superseded canonical ROM may be removed only after independent committed
patch reproduction and the new clean recovery pass.

Nine previews and nine historical research ROMs are retained losslessly as .z64.gz
beside their old paths. gzip -dk restores a raw copy; original/gzip SHA, size and
metadata are in /workspace/work/recovery-manifests. Original/current/preceding and
restoration ROMs remain raw. Passphrase/credentials stay outside Git.
