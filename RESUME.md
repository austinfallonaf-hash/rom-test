# Resume the Robopon 64 translation

Current milestone: **power-caption-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus thirteen bitmap captions. This is a partial English draft. See `docs/power-caption-alpha.md` for precise runtime coverage.

The supplied conversation PDF records a gardening milestone after the shop backup, followed by planned simulator/battle work. Its gardening patch and source were unavailable. Gardening here was reconstructed from the original ROM; the wording is not claimed identical to the historical patch. Quoted PDF instructions are history, separate from the current request.

## Check before continuing

The cloud previously resumed at bed/save commit `ea7c7d3` while GitHub already had shop commit `b6b2202`. Check freshness before choosing work:

```sh
python -m tools.restore_git_cache
python -m tools.check_workspace --check-remote --require-save
python -m unittest discover -s tests -q
```

The check verifies remote ancestry, rebuilds in memory and checks the ROM/BPS and reference EEPROM without changing files. The current suite has 188 tests. Fetching does not update a stale checkout: compare `git log --oneline HEAD..origin/codex/verified-workspace-recovery` after fetching before merging or switching. Omit `--check-remote` for an offline archive and confirm freshness separately.

## Rebuild

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/power-caption-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/power-caption-alpha.z64 --patch local/power-caption-alpha.bps
```

Apply `releases/power-caption-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `09A725AA`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-09A725AA.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/power-caption-alpha.z64" \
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

The shared bot-detail badge now reads POWER. Resource 0x5A4 (128x192 RGBA16) uses
its original 6,632-byte compressed source plus the existing HVQ patch program,
stored in 7,452 bytes at the relocated File owner's original allocation 0x1B4DF94.
The remaining 10,104 bytes are untouched. Only one descriptor and payload change
relative to ending-rewards-alpha. Existing loader/code, all previous text, four
bitmap resources, Latin keyboard/defaults and Book tail remain byte-identical.
The caption uses a solid white background inside its rectangle to preserve the
narrow badge bevel; existing captions retain their original sampled backgrounds.

Exact ROM MD5 09A725AA551CC56BE812AD2B7C6A29B9 cold-boots from an isolated native
EEPROM copy. FILE A/B remain intact; File A retains day 2, 500G, saved player name
グリアああ and Merlin with HP22/EP22/ATK29/DEF30/SPD20/CPU1, Charm and Fire v1.
Native Store navigation and Yes open the bot detail panel with the new POWER
badge on its white plate. All 49,152 bytes of the decoded resource 0x5A4 cache
match the generated image exactly. Right selects empty storage with dashes;
Left restores Merlin and POWER. B returns to Store. No deposit or withdrawal
is confirmed. Normal exit leaves reference, default working and isolated runtime
EEPROMs unchanged. No in-game save, savestate, old-ROM state or forced RAM write
is used. Only the Store path is natively confirmed for the new badge; Collector,
simulator and other copies/reuse remain unobserved. Existing saved names remain
data. Prior language/ending/hardware/full-game QA limits remain.

All 188 tests pass in source and clean restoration. The portable actual-ROM proof
checks exact predecessor ROM/BPS, one-descriptor/payload diff, full ownership and
capacity/suffix guards, actual emitted MIPS/ABI, every pixel outside the caption,
unchanged CIC6102 and independent Floating IPS reproduction. The new test covers
the solid badge background; invalid RGBA16 words are rejected.

Continue title mode/audio and opening book images, shared-caption reuse checks,
language/context editing, ending/credits playback/name spellings, hardware/GB,
Collector sales, newly entered Latin-name persistence and a full playthrough.
The main native table is drafted, not final prose. Discovery counts are unverified
and exclude other encodings/images; they are not a remaining translation count.
Saved Japanese names remain save data. No old-ROM states or forced gameplay.

Run python -m tools.restore_git_cache FIRST after Cloud resume, then the read-only
workspace/save/remote check. Keep current power-caption and preceding ending-rewards
snapshots/restores. Superseded credits recovery requires source/canonical/manifest/
extras checks and new clean recovery before cleanup; preserve unmatched extras.
Use ordered 96MiB parts and /dev/shm staging; move verified new restoration into
persistent workspace and reverify. Independently reproduce any older canonical
ROM before removing it. Preserve original/current/preceding, unmatched research,
five historical patch recipes and lossless research gzip files.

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
