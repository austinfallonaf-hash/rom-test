# Resume the Robopon 64 translation

Current milestone: **command-hud-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus twenty-seven bitmap captions. This is a partial English draft. See `docs/command-hud-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 200 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/command-hud-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/command-hud-alpha.z64 --patch local/command-hud-alpha.bps
```

Apply `releases/command-hud-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `2FB9C219`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-2FB9C219.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/command-hud-alpha.z64" \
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

Command HUD resource 0x331 now reads ACTIONS / HUNGER / STRESS. Resource 0x332 reads
TODAY'S MENU; the earlier battle-meter classification was wrong. Resource 0x333
is a caption-free gauge and stays exact. Only 8192/12288 original CI4 pixel bytes
change. Palette sampling clears the text while preserving plates and gradients;
the renderer accepts original strip-height 64 as well as 32, and the bitmap font
now includes an apostrophe. Other pixels/palettes/directories/readers, all prior
text/graphics/Latin data, Book allocations and checksum remain exact. Catalogs:
ending-rewards-menu 1489 / ending-rewards-layout 196 / command-hud-graphics 27 captions
and 11 resources.

Exact ROM 2FB9C21990D43C6F08AE5CDE5902DA13 cold-boots from an isolated native
EEPROM. File A retains day 2 / 500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Existing status
headings stay intact. Native ship navigation reaches 3F/Deck; L and B are checked
there. The preceding baseline also checks L/C buttons in the bedroom. None of
these actions opens the command/menu panels. Neither new resource is in the
final cache, so all four new captions remain build/reader-validated. No visible
HUD/menu/assignment branch is claimed. No task assignment, training charge,
match, gameplay progress, item/name change, in-game save, savestate, old-ROM
state or forced RAM write occurs. Normal exit leaves reference/default/runtime
EEPROMs identical. Saved Japanese names remain data. Earlier challenge,
full-game/ending/hardware/language QA limits remain.

All 200 tests pass in source and fresh restoration. New cases cover sampled plate
rows and apostrophe pixels, invalid samplers, and a guarded double-height atlas.
The actual-ROM proof preserves exact previous ROM/BPS, permits only the two pixel
spans, checks original HUD/menu reader coordinates and caller/epilogue mapping,
preserves the gauge and all previous work, and independently applies the BPS.

Continue native command/challenge branches and language/image review. Source 0x131
file-action use is unclassified; 0x333 is a gauge, not a Japanese text candidate.
The 249-atlas inventory includes sprites/icons/unused data, not 249 untranslated
images. Earlier blank/decorative book captures do not corroborate the Japanese-
cover claim; other views remain unverified. Title-logo, other encodings/images,
ending/credit playback and names, hardware/GB, Collector sales, Latin-name
persistence and full-game QA remain. Existing saved names remain data.

Run python -m tools.restore_git_cache FIRST after Cloud resume. An updated immutable
ledger in local/command-hud-evidence/git-ram-cache.json now covers 28 historical
ciphertext objects. The old collector canonical SHA256 ledger stays unchanged.
A cache-only pack held 39 published ciphertext blobs and no source objects. All 39
copied identities were checked; 36 were independently verified in a new persistent
pack and 3 older blobs in a separate RAM pack. The redundant full staging pack was
removed only after both partitions verified. This freed 215938862 persistent bytes
without changing source/refs/index or current recovery snapshots. The helper
rechecked all 28 identities with zero fetches; its 2,400MiB bound remains unchanged.
Git's RAM pack writer uses GIT_OBJECT_DIRECTORY on RAM so temporary and final files
share a filesystem. Evidence includes both compaction scripts and the final proof.

Keep current command-hud and preceding challenge-banners snapshots/restores. Older
title-options restoration requires source/canonical/manifests/extras checks and new
clean recovery before cleanup. Independently reproduce any older canonical ROM
before removing it. Keep original/current/preceding and unmatched variants, historical
recipes/research gzip. Stage ZIP/cipher/decrypt/restore in /dev/shm, move verified
new recovery persistent and recheck. No old states or forced gameplay.

The workspace's automatic comparison against its original base eagerly fetches
historical backup blobs even when Git attributes disable text diffs. A bounded
historical ciphertext cache therefore uses the standard Git alternate
/dev/shm/robopon-historical-git-cache (about 1.9 GiB); source, refs, metadata,
private assets and current/preceding ciphertext remain persistent. The RAM cache
contains only remotely backed, SHA-verified historical encrypted objects. Its
ledger is local/collector-interface-evidence/collector-git-ram-cache.json.
If tmpfs is reset, recreate the empty alternate directory before Git access:

```sh
mkdir -p /dev/shm/robopon-historical-git-cache/pack
```

Normal promisor retrieval can refill missing objects from canonical GitHub.
On a limited disk, move only SHA-verified historical ciphertext-only promisor
packs into the bounded RAM alternate before builds, preserving source/current/
preceding objects. Allow room for archive/decrypt/restore staging. Do not repeatedly
evict the cache during an active workspace diff; that triggers duplicate downloads.
Inactive incomplete fetch packs contain no committed objects and may be removed
after checking no process holds them. The encrypted recovery ZIP excludes Git
metadata; restored private assets do not depend on this cache.
