# Resume the Robopon 64 translation

Current milestone: **ready-banner-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus thirty-two bitmap captions. This is a partial English draft. See `docs/ready-banner-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 210 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/ready-banner-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/ready-banner-alpha.z64 --patch local/ready-banner-alpha.bps
```

Apply `releases/ready-banner-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `D15F6940`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-D15F6940.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/ready-banner-alpha.z64" \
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

Shared raw CI8 resource 0x1C8 now reads READY. The original 512-byte palette,
descriptor and 4096-byte allocation stay in place. Six independent challenge
modules create its full 128x32 texture at x110 / initial y-32 with full alpha,
immediately before the Start resource. Their source initializers and independent
overlay mappings remain guarded. No Ready crop, runtime decoder or renderer change
is needed. Other original atlas heights remain discovery-only; the CI8 patcher
intentionally accepts only the verified 32-row banner format.

Exact ROM D15F694026862F2489125C7B6685C2B8 cold-boots from an isolated native
EEPROM. File A retains day 2/500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. The bot-roster Task
column is inspected with Right, C-right and D-pad right; no assignment panel or
challenge sequence is reached. Ready resource 0x1C8 is absent from the final
100-slot cache inspection. The new READY caption remains build/init-validated;
no live Ready/startup/animation or six-module gameplay coverage is claimed.
No task assignment, training charge, match, gameplay progress, name/item change,
in-game save, savestate, old-ROM state or forced RAM write occurs. Normal exit
leaves reference/default/runtime EEPROMs identical. Saved Japanese names stay
data. Earlier command/HUD, challenge, ending/credit, language and hardware/full-game
QA limits remain.

All 210 tests pass in source and fresh recovery. Five new cases cover CI8 tile
corners/partial final strips, high palette indices/gradient and old CI4 limits,
in-place dispatch, source/format/stream guards and alpha/alias rejection. The
actual-ROM proof reproduces the previous title-logo ROM/BPS, permits only 4096
pixel bytes, preserves every other byte and independently applies the BPS.

New CI8 discovery covers 601 original atlases, including sprites/icons/unused art;
this is not an untranslated count. Resources 0x300/301 contain Japanese book-label
art (7つ海 / の伝説), with live context/UV mapping unverified. Resource 0x314 has
グキッ impact lettering; 0x101 contains signs needing reading/context review. Raw
0x131 file-action use is still unclassified. Earlier blank/decorative book captures
do not identify these new texture candidates. Other encodings/images, contextual
language review, command/challenge gameplay, ending/credits/names, Collector sales,
Latin-name persistence and hardware/GB/full-game QA remain. Saved names stay data.

Run python -m tools.restore_git_cache FIRST after Cloud resume. Older backup paths
now live under published release history, with immutable identities in
backups/HISTORY.json, while HEAD keeps only the current and preceding snapshots.
This avoids eager comparison fetches of every historical ciphertext. The new
local/book-labels-evidence/git-ram-cache.json is intentionally empty; historical
objects lazy-fetch from canonical GitHub only when requested. Source/history/refs,
current recovery and private assets remain persistent. Never rewrite historical
tags or delete canonical snapshots. Use tools.archive_backups --ref RELEASE_TAG
with two --keep filename prefixes (read-only unless --apply) before advancing a
checkpoint. Verify metadata/source/cipher identities before local cache removal.

Keep current ready-banner and preceding title-logo snapshots/restores. Older
command-hud cleanup needs source/canonical/manifests/extras verification, new clean
recovery and independent BPS reproduction first. Preserve original/current/preceding
ROMs, unmatched variants and historical recipes/research gzip. RAM-stage archive,
encrypt/decrypt and fresh restoration, then copy persistent and recheck before
removing the redundant RAM tree. Never load old-ROM states or force gameplay RAM.
