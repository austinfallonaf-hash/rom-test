# Resume the Robopon 64 translation

Current milestone: **ending-rewards-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/ending-rewards-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 187 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/ending-rewards-alpha.z64 --patch local/ending-rewards-alpha.bps
```

Apply `releases/ending-rewards-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `F11CB4DD`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-F11CB4DD.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/ending-rewards-alpha.z64" \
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

The ending reward banner at 0x1B6F90 now reads - You got a Caramel Seed! -.
It retains fixed x 60/y83/font8; its right edge 276 stays inside the 320-pixel screen.
Caramela at 0x1D2320 uses the full story name while the compact pause label Gems
stays unchanged. Six guarded words in title reader 0x1D10F0 center ASCII at x112
and retain every Japanese position. Current catalogs: ending-rewards-menu 1489 /
ending-rewards-layout 196, retaining previous credits-menu 1487 / credits-layout 190.

The exact ROM F11CB4DD8A0BB001B36B34B6D7740536 cold-boots from an isolated
reference EEPROM. File A retains day2/500G, player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese names
remain unchanged data. Native pause navigation selects the existing compact Gems
label, opening the seven-slot collection screen. Its new Caramela heading is
centered on the original plate, confirming offset 0x1D2320 and its ASCII centering
path. B returns to the pause menu. No acquisition, item/name change, game
progress, in-game save, savestate, older-ROM state or forced RAM value is used.
The ending reward message at 0x1B6F90 is not reached; it remains build/reader-
validated, with its original x 60/y83/font 8 and target right edge 276 checked.
All 83 earlier credit fields and name spelling/animation limits remain unchanged.
Normal emulator exit leaves reference/default/runtime EEPROMs identical.


All 187 tests pass in source and clean restoration. The portable actual-ROM proof
permits only two original text allocations and six heading words, retains all
prior work/credit fields and reader words, checks both caller/join mappings and
fixed reward drawing bounds, reproduces the prior ROM/BPS and independently
applies the new BPS with Flips. No original pointer or game behavior changes.
Ending/credit playback and name spelling review remain, along with title/bitmap
inventory, language/context editing, hardware/GB operations, Collector sales,
new Latin-name persistence and a full playthrough. The Book literal バケまる is
in hardcoded fallback branches, not an automatically verified display target;
classify that developer context before editing. Discovery counts are unverified
and exclude other encodings/images; they are not a remaining translation count.

Use python -m tools.restore_git_cache FIRST on Cloud resume. This restart cleared
tmpfs, and historical fetch temp files filled the disk. The new helper uses the
included private identity ledgers to recreate the configured RAM alternate, fetch
missing historical ciphertext directly into RAM, verify every SHA-256 and retain
HEAD/refs/index. It cleans only inactive, unindexed temporary fetch files after
checking Git processes. Active transfers, complete packs and private assets stay.
It is a no-op for plain archive restores or source clones without that alternate.
The direct-fetch repair verified 25 historical blobs; helper idempotency separately
verified all 25 again. No Git configuration or history is rewritten.

Keep current ending rewards and preceding credits backups/restores. Superseded
detail-panel recovery requires source/canonical/manifests/extras checks and a new
clean restore before cleanup. Use all ordered 96MiB parts; stage reproducible ZIP/
cipher/decrypt/restore in /dev/shm, move verified restoration into persistent
workspace and reverify. Preserve five historical patch recipes and research gzip
files; seven old raw targets were already removed, so repeat proof only. An older
canonical ROM requires independent original+committed BPS reproduction before
cleanup after new recovery. Original/current/preceding and unmatched variants stay.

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
