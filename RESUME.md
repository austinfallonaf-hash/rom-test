# Resume the Robopon 64 translation

Current milestone: **challenge-banners-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus twenty-three bitmap captions. This is a partial English draft. See `docs/challenge-banners-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 197 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/challenge-banners-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/challenge-banners-alpha.z64 --patch local/challenge-banners-alpha.bps
```

Apply `releases/challenge-banners-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `1711D02B`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-1711D02B.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/challenge-banners-alpha.z64" \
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

Shared challenge resources 0x1C9 and 0x1CA now read START / GOAL MET and GAME OVER /
TIME. Four captions use existing CI4 palette colors and the same font at scale 3.
Only two original 6144-byte pixel spans change; all palettes, directories, loaders,
text, prior graphics, Latin data and Book tail stay exact. Original Start is
assembled from two 192x16 strips; results use 192x32 rows. All 36 create/crop readers
in six independently mapped challenge overlays are guarded. Catalogs remain
ending-rewards-menu 1489 / ending-rewards-layout 196, with challenge-banners-graphics
(23 captions/9 resources).

Exact ROM 1711D02BCD470ECC0E807C303E37B22F cold-boots from an isolated native
EEPROM. File A retains day 2 / 500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Existing status
captions remain intact. Returning to ship reaches Bed; the floor/navigation menu
and bedroom arcade object are inspected. Neither task-column controls in the
preceding baseline nor the final arcade interaction reaches a challenge. The
new banner resources are absent from the final native cache; none of the four
new captions is claimed as observed. They remain build/crop-validated, with
challenge playback/scoring/animation and branch QA outstanding. No task assignment,
training charge, match, gameplay progress, item/name change, in-game save,
savestate, old-ROM state or forced RAM write occurs. Normal exit leaves reference,
default working and isolated runtime EEPROMs identical. Existing saved names
remain data. Earlier full-game/ending/hardware/language limits remain.

All 197 tests pass in source and clean restoration. The new case checks threefold
font/shadow scaling against nearest-neighbor pixels and rejects unsupported size.
The actual-ROM proof checks exact previous ROM/BPS, only two original allocations,
all original code/palette/directory bytes, 36 create/crop readers and six independent
overlay joins, and independent Floating IPS target/checksum reproduction.

The CI4 inventory decodes 249 original atlases. This is discovery, not 249 untranslated
images. Resource 0x131 has unclassified file-action labels with no direct a0-create
reference found; do not automatically patch it. Japanese HUD captions in 0x331/332/
333 still need context. Existing opening-book captures show a blank cover and
decorative marks; the earlier Japanese-cover claim is uncorroborated, and other
views remain unverified. Continue title-logo/other image work, language/context,
ending/credit playback and names, hardware/GB, Collector sales, new Latin-name
persistence and full-game QA. Saved Japanese names remain data.

On Cloud resume run python -m tools.restore_git_cache FIRST, before Git checks or
large writes. RAM reset again; historical automatic fetches filled persistent disk.
The helper restored 25 SHA-verified ciphertext objects directly to RAM, removed
1218875392 inactive incomplete fetch bytes and preserved source/refs/index.
Check disk before builds and snapshots. Keep current challenge-banners and preceding
title-options snapshots/restores. Superseded power-caption recovery needs source/
canonical/manifests/extras verification and new recovery before generated cleanup.
Preserve unmatched extras; independently reproduce any older canonical ROM before
removal. Stage ZIP/cipher/decrypt/restore in /dev/shm, then move verified new recovery
persistent and recheck. Keep original/current/preceding, unmatched variants,
historical recipes and lossless research gzip. No old states or forced gameplay.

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
