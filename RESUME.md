# Resume the Robopon 64 translation

Current milestone: **bot-editor-alpha**: 4,049 native records, 1,534 UI strings, 299 native choice blocks, plus forty-eight bitmap captions. This is a partial English draft. See `docs/bot-editor-alpha.md` for precise runtime coverage.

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
  --menu translation/bot-editor-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/file-action-art-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/bot-editor-alpha.z64 --patch local/bot-editor-alpha.bps
```

Apply `releases/bot-editor-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `30AAFE3B`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-30AAFE3B.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/bot-editor-alpha.z64" \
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

The bot editor's heading and Attack/Defense/Speed/Stress/Hunger/Orbs/Chores fields
are English. Seven %d arguments reserve eleven cells; original allocations,
field loads/edit code/font8/x50/y60+14*row and 128-byte buffer stay exact. Only
eight string allocations and CIC6102 CRC1/CRC2 change. Other ASCII debug fields
are unchanged. Four half-width kana and three romanized stat labels are covered.

Exact ROM 30AAFE3BEC9C90489D9DAFBC8CE6A46F, CIC6102 FA16A62E A35BDFAF,
cold-boots from an isolated native EEPROM. File A retains day 2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, the existing Start/Delete popup, ship wake,
pause and Merlin profile are observed. The developer bot editor is not reached;
its new heading and seven stat fields remain build/reader-validated, with no
native new-field visibility claimed. No bot-stat edit, developer function or
access is enabled/forced. Normal exit leaves reference/default/runtime EEPROMs
identical. No item/name change, assignment, training charge, in-game save,
savestate, earlier-ROM state or forced RAM write occurs. Saved Japanese names
remain data. Earlier model/impact/sign/file-action/command/challenge/ending/credit/
Collector/Latin-name, language/hardware/GB/full-game QA limits remain.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
rebuilds prior Developer Status ROM/BPS, checks fields/formats/bounds/buffer,
original reader code and every outside byte, and independently applies the BPS.
UI is 1,534; graphics stay 48 lines/19 resources. Continue remaining developer
data/scene text, romanized technical labels, model viewer near 0x1ED084, Book
fallback 0x10DA0C, context editing and native/full-game QA. Candidate scans omit
encodings/short text and do not establish a whole-game untranslated count.

Verified cache maintenance removes 45 retired loose ciphertext copies only after
published tag/blob/part SHA256 proof and an isolated RAM-only canonical lazy-fetch
probe. Source/HEAD/refs/index and current recovery stay intact. This frees
3,432,704,052 persistent cache bytes. Proof/recipe: local/bot-editor-evidence/
retired-loose-cache.json and evict_retired_loose.py. Retired historical blobs can
still lazy-fetch on explicit requests; no eager cache download is configured.

Keep current Bot Editor and preceding Developer Status snapshots/restores. HEAD
keeps newest two; HISTORY.json preserves 310 retired paths under immutable
published anchors. Never rewrite history/tags or delete canonical snapshots.
Run restore_git_cache first: inherited Book RAM ledger stays empty. Verify older
Developer Menu source/canonical/payload/extras and new recovery before generated
cleanup; independently reproduce its ROM through original+committed BPS. Preserve
original/current/preceding ROMs, unmatched research, historical recipes and private
assets. RAM-stage recovery, persist/recheck, then verified redundant cleanup.
Native helpers use PYTHONPATH=local/python; no old states or forced gameplay RAM.
