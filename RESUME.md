# Resume the Robopon 64 translation

Current milestone: **book-labels-alpha**: 4,049 native records, 1,489 UI strings, 299 native choice blocks, plus forty bitmap caption lines. This is a partial English draft. See `docs/book-labels-alpha.md` for precise runtime coverage.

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
  --menu translation/ending-rewards-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/ending-rewards-layout.json \
  --graphics translation/book-labels-graphics.json --keyboard translation/name-entry-keyboard.json --update-checksum --validate-moves --output local/book-labels-alpha.z64 --patch local/book-labels-alpha.bps
```

Apply `releases/book-labels-alpha.bps` only to the exact original Japanese ROM. Do not stack earlier patches. The release manifest records hashes; the current ROM MD5 prefix is `C4F20FCE`. All source-byte, control, width and budget guards remain enabled. CIC-6102 CRC1/CRC2 are repaired explicitly; only the guarded checksum fields may change in the header; bootcode stays exact.

## Native save

`local/bed-save-final-saved.eep` is the unchanged 2048-byte day-2 reference, SHA-256 `4b8072efdc08a827141cea1e172205acdb89b17007201d1d1110ff7912f71a00`. File A holds 500G, the entered player name and Merlin.

The current ROM's working copy is `local/native-saves/Robot Ponkottsu 64 - 7tsu no Umi-C4F20FCE.eep`. Keep the reference intact and use separate copies for testing. New ROM revisions need a save copy under their own MD5-based filename. The launcher generates an isolated emulator data profile for each patched ROM, preserving the original 16Kbit EEPROM settings even when CRC1/CRC2 change. It keeps saves in `local/native-saves/` and states in `local/emulator-states/`; home-directory saves are not migrated automatically.

## Emulator

On Linux with Xorg's dummy driver and Mesa, start `tools/start-display.sh` in one terminal. In another, from this directory:

```sh
DISPLAY=:7 LIBGL_ALWAYS_SOFTWARE=1 \
ROM_PATH="$PWD/local/book-labels-alpha.z64" \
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

Book-label CI8 textures 0x300/301 now read LEGEND / OF THE / SEVEN / SEAS. This is
one semantic title duplicated across two original atlases, rendered as eight lines.
Only four rectangles on each plate change. A source-row sampler preserves their
horizontal gradient; screws and every outside pixel stay exact. The original
model/texture pairs 0x14A/0x300 and 0x14B/0x301, their branch mapping and all UV/code
bytes stay unchanged. The CI8 patcher now guards the verified 32/128-row formats;
opaque palettes work only with sampled backgrounds. Earlier Ready/title/text work
and Book allocations remain exact.

Two exact-ROM C4F20FCE0EDC5DB734F4A0A647BDF4F2 cold boots use separate native
EEPROM copies. The File A regression retains day2/500G, saved player name グリアああ
and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. The Bot
Book console/list and entry transition are inspected; that interface does not
load the new model-binding code or these textures in its inspected sprite cache.
A separate unsaved File B Start reaches the opening camera, closed book, open
pages and ship narration. The closed cover visibly reads LEGEND / OF THE on the
left and SEVEN / SEAS on the right. This confirms the English title in the native
opening. No per-resource 300/301 identity or both-model label visibility is inferred
from identical text. The opening binding code is present at normalized RDRAM 0xBD01C,
matching the guarded overlay delta. The 100-slot sprite cache does not identify
these model textures, and neither full raw pixel buffer is found contiguously in
the later RDRAM snapshot; no complete native-cache equality is claimed.
Both runs quit normally. Reference/default and both runtime EEPROMs remain
identical. No name registration, item change, in-game save, savestate, old-ROM
state or forced RAM write occurs. Saved Japanese names remain data. Other model/
opening views, command/challenge branches, language/ending/hardware and full-game
QA remain.

All 214 tests pass in source and fresh recovery. Four new cases cover sampled-row
gradients and conflicts, 128-row opaque CI8 atlases, and archival index changes/
remote-tag/unpublished-file guards. Actual-ROM proof permits only the two original
32768-byte allocations, preserves every outside pixel/palette/directory/code byte,
reproduces prior ROM/BPS and independently applies the new patch through Flips.

Continue impact graphic 0x314, signs in 0x101 and raw 0x131 use; other image/encoding
and contextual-language discovery remain incomplete. Credits/ending/names, native
command/challenge branches, Collector sales, Latin-name persistence and hardware/GB/
full-game QA remain. Saved Japanese names stay data. Atlas counts are not remaining
translation counts. Earlier blank/decorative book views do not establish every label.

Workspace storage: HEAD now keeps only current/preceding ciphertext snapshots.
Older paths remain under published release history, with immutable blob/tag/commit
identities in backups/HISTORY.json. No history or tags are rewritten. The verified
ciphertext-only local cache removal freed 2356837304 persistent bytes and 2511301009
RAM bytes; every current source/recovery blob stayed present. The new RAM ledger is
empty. Run python -m tools.restore_git_cache first to recreate the standard alternate
without eager historical downloads. Older blobs lazy-fetch from canonical GitHub
only when explicitly requested. Use tools.archive_backups --ref PUBLISHED_TAG with
two --keep filename prefixes (dry-run default; --apply index only) to retire snapshot
paths after verifying the published tag. Never delete canonical historical archives.

Keep current book-labels and preceding ready-banner snapshots/restores. Superseded
title-logo cleanup requires source/canonical/manifests/extras checks, new recovery
and independent BPS reproduction. Preserve original/current/preceding ROMs, unmatched
variants and historical recipes/research gzip. RAM-stage archives/fresh recovery,
copy persistent and recheck before redundant staging cleanup. No old-ROM states or
forced gameplay RAM. Project desktop automation uses PYTHONPATH=local/python.
