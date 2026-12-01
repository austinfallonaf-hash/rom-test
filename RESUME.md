# Resume the Robopon 64 translation

Current milestone: **battle-cries-alpha**: 4,049 native records, 1,244 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/battle-cries-alpha.md` for precise runtime coverage.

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
  --menu translation/battle-cries-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-copies-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/battle-cries-alpha.z64 --patch local/battle-cries-alpha.bps
```

Apply `releases/battle-cries-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `6AB6A070`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-6AB6A070.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/battle-cries-alpha.z64" \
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

The main table has 4,049 English drafts; other UI and image text remains.
The new battle bank covers 165 cries in 55 sets, three variants per set. Its
original reader computes group*66+variant*22 and selects ROM 0xC520C/RAM 800E4FAC
with overlay delta 0x8001FDA0. Each fixed slot is 22 bytes. All targets fit their
original source+NUL budget and a conservative ten-cell maximum. Preserve the
zero padding, adjacent map, %s format, reader and control flow. Speaker identities
are unverified; preserve distinctive catchphrases and review them in context.

The exact ROM 6AB6A0705B6F4C478716ECE66616016E cold-boots from an isolated
reference EEPROM copy. File A retains day 2, 500G, player name グリアああ and Merlin
with HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm and Fire v1. These saved
Japanese names remain unchanged data. Native navigation reaches 2F/Btl Sim;
accepting the prompt opens Select. A assigns Merlin to the player slot; C-right
switches focus to COM, where A assigns the opponent. Start reaches the team-card
startup screen. The next capture is back at the facility with Train your bots,
then try again! No arena/action frames or new cry text were observed. All 165
new cries remain build/layout-validated; no speaker mapping or branch coverage
is claimed. The earlier empty-team Start attempt stayed at selection; B returned
to the facility before the valid two-team attempt.
Normal exit leaves reference/default/runtime EEPROMs identical. No in-game save,
savestate, earlier-ROM state, item/name change or real GB transfer is used.
An earlier same-ROM Rice-plugin cold boot only reached an attract demo and quit
normally; final evidence uses the project's Glide64mk2 configuration. Full-game
QA, newly entered Latin-name persistence and hardware checks remain outstanding.


All 175 tests pass, and only 165 original text allocations plus CRC differ from
the preceding interface-copies ROM. Previous UI, main records, choices, 128 layout
words, bitmap programs, Latin keyboard/defaults, 184 Book allocations and final 64
FF bytes remain exact. Portable proof and guarded source reader bytes are in
local/battle-cries-evidence. Previous catalog combinations still reproduce.

Next discovery targets: GB/Transfer Pak errors, minigame prompts, collector/shop
text and credits. Title mode/audio captions still need storage tracing; the
simulator power headings and opening book cover remain Japanese. The broad kana
scan produces unverified candidates, not a reliable untranslated-string count.
See docs/remaining-work.md and translation/remaining-work-audit.json. Language
editing, new Latin-name save/reload, hardware and full playthrough remain.

Keep current battle-cries and preceding interface-copies snapshots/restores.
Superseded inventory-overlays restore is source/canonical/manifest checked; its
extras are preserved before cleanup after the new clean restore passes. Stream
ordered 96 MiB parts through GPG and verify part/cipher/plaintext identities and
source payload before cleanup. Sparse patterns must uniquely include current/
preceding slugs and match PROJECT_STATE/backups README. Passphrase stays outside
Git. Previous title readers/suffix/Star constraints remain in interface notes.
Native navigation: Stars is 1F -> Stars; simulator is 2F -> Btl Sim. Wait for the
pause/ship fade to finish before holding R and using floor/destination menus.
