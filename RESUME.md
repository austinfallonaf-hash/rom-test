# Resume the Robopon 64 translation

Current milestone: **collector-interface-alpha**: 4,049 native records, 1,385 UI strings, 299 native choice blocks, plus twelve bitmap captions. This is a partial English draft. See `docs/collector-interface-alpha.md` for precise runtime coverage.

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
  --menu translation/collector-interface-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/collector-interface-layout.json \
  --graphics translation/parts-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/collector-interface-alpha.z64 --patch local/collector-interface-alpha.bps
```

Apply `releases/collector-interface-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `39B0D972`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-39B0D972.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/collector-interface-alpha.z64" \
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

The Collector interface adds 25 guarded strings at 0x1CD470..0x1CD7E0 and six
heading-reader words at 0x1C83CC. It preserves every earlier entry and layout word.
The title counts ASCII cells correctly while retaining Japanese centering.
The %s%d%s offer keeps the signed16 price and original argument order; amount plus
Pearlton suffix fits sixteen cells for every signed16 value. Yes/Cancel retain
three/six trailing spaces so original raw strlen lengths 6/12 and popup width stay
exact. Do not trim those spaces. Party/Stock fit the existing roster extent.

The exact ROM 39B0D972F02496FD8DAF21F8DE11D14C cold-boots from an isolated
reference EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin
with HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese
names remain data. Doctor/Recall -> Yes at Call Collector opens the new screen.
Collector is centered on its plate; the introductory two-line Pearlton message
fits. Sell/Exit display in the original menu. Sell opens Which bot do you want
to trade?, then a roster with Party/Stock, all six stat labels, aligned numeric
fields and Merlin's original values. Selecting the sole active Merlin displays
If only one bot is active, it can't be traded. A dismisses the guard; B returns
to the greeting/menu. Exit displays the three-line Come back if you want to
trade another bot. This confirms 17 new source offsets. The other eight remain
build/reader-validated: no-active-bot warning, both offer fragments, Yes/Cancel,
equipped-gear return and both additional-trade prompts. The original roster
price 113P is visible; no actual offer, trade, equipment return or save occurs.
The total-power bitmap below the bot portrait remains Japanese and is recorded
in the image backlog. Normal emulator exit leaves reference/default/runtime
EEPROMs identical. No savestate, older-ROM state or forced RAM value is used.


All 179 tests pass in source and clean restoration. Portable proof reproduces the
preceding ROM/BPS and new independent Flips target; only 25 original allocations
and six guarded words change. CRC C04924C8 D4A73357 stays exact. See
local/collector-interface-evidence for source/pointer guards and exact native
coverage. Successful sale/equipped-gear return and unobserved branches remain QA.

Continue other module/shop notices, credits, title/bitmap text and context review.
The unverified kana discovery queue includes debug text and false positives; it
is not a remaining translation count. Hardware/GB transfer, newly entered Latin
name save/reload, language review and full playthrough remain outstanding.

Keep current Collector and preceding GB operations snapshots/restores. Verify
source/canonical/manifests/extras before deleting superseded generated restores.
Use all ordered 96 MiB parts, not just the first two. Stage reproducible archive/
decrypt/fresh restore in /dev/shm; move the verified restore into persistent
/workspace/work and reverify. Five archived recipes reconstruct seven historical
raw copies already removed; rerun their rebuild proof without repeating deletion.
Nine previews and nine research ROMs remain losslessly preserved as .z64.gz with
SHA/size/mode/mtime ledgers. Original/current/preceding ROMs stay raw.

Git uses a promisor partial clone: historical source, patches, metadata and refs
remain local; older encrypted blob content is fetched from origin on demand.
Current/preceding backup parts stay checked out. The sanitized collector Git-cache
ledger records the migration and a real historical lazy-fetch/hash proof. Fresh
clones should use --filter=blob:none --sparse and the exact patterns in
backups/README.md. Do not disable sparse checkout on a limited disk unless the
full historical ciphertext download is intended. Credentials/passphrase are
excluded from Git and recovery archives.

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
