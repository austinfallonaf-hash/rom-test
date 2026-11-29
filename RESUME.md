# Resume the Robopon 64 translation

Current milestone: **latin-name-entry-alpha**: 4,049 native records, 976 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/latin-name-entry-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 173 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/latin-name-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/name-entry-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/latin-name-entry-alpha.z64 --patch local/latin-name-entry-alpha.bps
```

Apply `releases/latin-name-entry-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `B5F92D35`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-B5F92D35.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/latin-name-entry-alpha.z64" \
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

Read docs/remaining-work.md and translation/remaining-work-audit.json. The main
native table has English drafts for every text-bearing record: 4,049 of 4,115,
with 48 cut placeholders and 18 portrait-only commands intentionally untouched.
The 44 exact-copy UI candidates are an audit queue, not a complete remaining
count. Other/shorter UI and image text are not fully inventoried. Simulator
power headings and the opening book cover are known Japanese images.

The Latin keyboard replaces Hiragana entry; Katakana remains available. Saved
names retain their original bytes. Guria/Palm are provisional romanizations;
both the core and file-module pairs change. File A copies Guria from
0x2213B4; File B copies Palm from 0x2213C0, using one guarded pointer relocation.
Each file path clears a 12-byte name buffer before the NUL-terminated copy.

Use the new keyboard catalog as well as the new menu/layout catalogs above.
There are 110 guarded instruction words, including all three Palm pointer relocations.
The engine still uses five two-byte glyph slots; Latin keys use the original
fullwidth font encodings. No name-input code or font map is modified. The shared
space belongs to both grids and must remain untouched. Portable proof in
local/name-entry-evidence checks allowed spans and reproduces the previous build.

Two isolated cold boots use final ROM B5F92D35BA4F1453AC6D127060877C10,
with no older-ROM states or savestates. New File B opens the Latin grid with
Palm, accepts a fifth Latin letter, automatically selects OK, and displays
PalmA in the native password confirmation and registration flow. The existing
File A still loads day 2, 500G, player name グリアああ and Merlin's original stats,
Charm and Fire v1. Its Doctor/Rename editor switches Kana to the unchanged
Katakana grid and shows ABC to switch back. Native checks enter/remove a space
and &, clear the old nickname with B, enter Ab3zQ, and use Del to remove Q.
The five-slot field automatically selects OK when filled. The bot rename is
not committed. No sixth-character rejection is claimed: the next A at full
length activates OK. Both runs quit normally; reference/default and both
runtime EEPROMs remain identical. No in-game save is performed. A newly entered
Latin name's save/quit/cold-reload round trip remains untested. File A's Guria
default and the resident reset paths are build-validated, not observed here.


All 173 tests pass in source and clean restore. Preserve all earlier translations,
four bitmap programs/owners, 184 Book allocations and final 64 FF bytes. Read
previous milestone notes for unplayed gameplay branches. UI O-control and earlier
inventory numeric/composed-name proofs remain relevant. No older-ROM savestates.

Current Latin and preceding inventory encrypted snapshots and clean restores
are kept. The older 1,310-file training restore is checked against source and
canonical assets; 39 generated extras are preserved before its generated tree is
removed after the new restore passes. Historical patches and ciphertext remain
in Git/GitHub. Sparse patterns retain inventory+Latin snapshots. See
backups/README.md for recovery commands. A full playthrough and language editing
are still required; English draft coverage is not a finished release.
