# Resume the Robopon 64 translation

Current milestone: **detail-panels-alpha**: 4,049 native records, 1,404 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/detail-panels-alpha.md` for precise runtime coverage.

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
  --menu translation/detail-panels-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/detail-panels-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/detail-panels-alpha.z64 --patch local/detail-panels-alpha.bps
```

Apply `releases/detail-panels-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `308B6A7D`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-308B6A7D.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/detail-panels-alpha.z64" \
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

Nineteen fields in the shared shop/storage detail panels now read HP/EP/ATK/DEF/
SPD/CPU with English numeric/unavailable-value prefixes. Store is centered by six
additional guarded words in the reader copy at 0x13E688. Earlier 1,385 UI entries
and 134 layout words are retained exactly; current cumulative counts are 1,404
and 140. Source spans and independent module joins confirm the two mappings.

Numeric fields keep two/three visible prefix cells and original %3d/%2d formats.
The first five values are signed16; CPU is calculated as 1<<(byte code-1), with
MIPS masking the shift count to five bits. The proof executes all 256 possible
CPU byte codes and checks unchanged numeric content/prefix geometry. It does not
claim that arbitrary malformed CPU codes are game-valid or fit the normal panel.
Both unavailable forms preserve five visible cells. No pointers are relocated.

The exact ROM 308B6A7D8DEF748BEF41F724BC6791AF cold-boots from an isolated
reference EEPROM. File A retains day2/500G, player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese names
remain data. Native ship navigation reaches 1F/Store; Yes at Deposit or withdraw
bots? opens the new Store heading centered on its plate. The right detail panel
shows HP/EP/ATK/DEF/SPD/CPU with Merlin's unchanged values and aligned numeric
prefixes. Right selects an empty storage position; all six values show aligned
three-dash placeholders. Left restores Merlin's original values. B exits the
panel. No deposit, withdrawal, item/name edit or in-game save is performed.
All ten storage-module offsets are confirmed by these captures. The nine shared
shop-module entries remain build/reader-validated, as do unobserved values and
other gameplay branches. The total-power bitmap under the name remains Japanese
and is recorded in the image backlog. Normal emulator exit leaves reference,
default and isolated runtime EEPROMs identical. No savestate, older-ROM state
or forced RAM value is used.


All 179 tests pass in source and clean restoration. Portable actual-ROM proof
permits only 19 original allocations and six guarded Store title words, preserves
all earlier work/CRC, reproduces the preceding ROM/BPS and independently applies
the new BPS with Flips. Source/pointer/layout guards and exact native coverage are
under local/detail-panels-evidence. Continue other module/shop notices, credits,
title/bitmap text, language/context review and full-game QA. Unverified scan
candidates include debug/false positives and are not a remaining translation count.

Keep current detail panels and preceding Collector snapshots/restores. Verify
source/canonical/manifests/extras before removing the superseded GB operations
restore after new recovery. Use all ordered 96 MiB parts; stage reproducible ZIP/
cipher/decrypt/restore in /dev/shm and move a verified restore into persistent
/workspace/work. Preserve five archived generated patch recipes; their seven raw
historical copies were already removed, so rerun proof without repeating deletion.
Nine previews/nine research builds remain losslessly gzipped with recovery ledgers.
Only independently reproduced superseded canonical ROMs may be cleaned after
new recovery; original/current/preceding and unmatched variants remain.

Git uses promisor partial-clone storage plus non-cone sparse checkout. Source,
patches, refs, private assets and current/preceding backup parts stay persistent.
Historical ciphertext is canonical on GitHub and may be fetched on demand. Follow
the filtered clone and bounded historical Git RAM cache instructions below and
in backups/README.md; credentials/passphrase are excluded from recovery payload.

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
