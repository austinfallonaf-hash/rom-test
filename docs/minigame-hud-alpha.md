# Minigame HUD alpha

Adds **22 pause/counter/time labels across six minigame overlays**. Cumulative
partial-draft coverage is **4,049 native records, 1,266 UI entries, 299 choices
and twelve bitmap captions**. The Latin keyboard/defaults are preserved.
Remaining UI/images, language editing, full playthrough and hardware QA remain.

## Wording and original readers

Play/End are compact Resume/Quit options: they retain the original four/three
visible glyphs and fixed x 133/138 positions in both selected/unselected states.
Goal marks the quota, Down counts missiles shot down, Dash shows remaining dash
uses, Rem abbreviates the remaining count, and Time labels the final timer.
All 22 targets fit their original source+NUL byte budgets. No layout/game code,
format arithmetic, slot padding or new ROM storage is changed.

| Offset | Original | English |
| --- | --- | --- |
| 0x174e90 | ノルマ %d | Goal %d |
| 0x174ecc | つづける | Play |
| 0x174ed8 | やめる | End |
| 0x17d8c0 | ノルマ %d | Goal %d |
| 0x17d91c | つづける | Play |
| 0x17d928 | やめる | End |
| 0x186670 | げきつい %d | Down %d |
| 0x18667c | ノルマ %d | Goal %d |
| 0x18668c | つづける | Play |
| 0x186698 | やめる | End |
| 0x1919e0 | ノルマ | Goal |
| 0x1919ec | つづける | Play |
| 0x1919f8 | やめる | End |
| 0x19ec14 | ノルマ %4d | Goal %4d |
| 0x19ec20 | ダッシュのこり %d | Dash %d |
| 0x19ed08 | つづける | Play |
| 0x19ed14 | やめる | End |
| 0x1a5fc0 | あと%d | Rem %d |
| 0x1a5fc8 | タイム 0:00 | Time 0:00 |
| 0x1a5fd4 | タイム%2ld:%02ld | Time%2ld:%02ld |
| 0x1a5fec | つづける | Play |
| 0x1a5ff8 | やめる | End |

Every text has guarded original string-argument references. Six independent
encoded jumps to immediate stack epilogues confirm overlay address mappings.
The ordinary quota, Down, Dash and Rem arguments are signed/unsigned 16 values;
explicit six-cell reservations cover their complete observed types. Exhaustive
signed 16 proof checks screen and neighboring-field boundaries. Goal at x 180
uses at most 11 cells, ending at 312 within 320. Down at x 40 ends at 172 before the
quota at 180; Dash at 30 ends at 162; Rem at 40 ends at 160 before the timer at 185.
The separate Goal label is copied with its original seven bytes and termination.
Its four glyphs end at 228 before the separate value at 230; that %3d field still
fits at its maximum signed 16 length. None of its copied bytes/strides is widened.

The boat module's original timer subtracts elapsed hundredths from 3000 and uses
the zero literal for nonpositive results. Its positive branch divides by 100 and
uses the remainder, formatting through the unchanged %2ld:%02ld. Seconds 0..30
and hundredths 0..99 fit the explicit two-cell fields. Both English paths use
nine cells at x 185/y 210, ending at 293. All 3001 remaining-time states are checked.
This bound describes the traced gameplay interval; it does not assume an
arbitrary signed 32 value fits a two-cell timer field.

## Builder validation

The text validator now accepts long decimal %ld, including these observed widths.
It preserves specifiers exactly: removing l or changing zero padding is rejected.
Unbounded %ld reserves eleven cells for signed 32 output, while existing %d keeps
its six-cell default. These observed timer fields explicitly reserve two each.
Other length modifiers remain unsupported. Four new tests cover timer width,
modifier/padding preservation, signed 32 default width and unsupported modifiers.
All **179 tests** pass in source and clean restoration. No binary engine patch
is required; the formatted output still uses the game's original sprintf calls.

## Native observations and limits

The exact ROM 1C2F9715A9E097BBE6EA4919A73AE2A9 cold-boots from an isolated
reference EEPROM copy. File A retains day 2, 500G, the existing player name
グリアああ and Merlin with HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm
and Fire v1. Existing saved Japanese names remain unchanged data. Bot list and
status panels are observed. Attempts to enter the task column return to the
profile or leave the bot list displayed; training is not started. No new pause,
quota, dash, count or timer label is observed. All 22 new offsets remain
build/layout-validated; six-module gameplay coverage is not claimed.
Normal exit leaves reference/default/runtime EEPROMs identical. No in-game save,
savestate, earlier-ROM state, training charge, assignment, item/name change or
GB transfer is used. Native evidence uses the established Glide64mk2 setup.
Language/context review, new Latin-name persistence, full playthrough and
hardware checks remain outstanding.


See local/minigame-hud-evidence/coverage.json for precise observed/build-only
offsets. Other minigame branches, all 165 earlier cries and other unplayed UI
still need native context review. Reference saves are never replaced by test
runs. Old-ROM savestates, real GB transfers and hardware are not used here.

## Reproduction and recovery

Portable actual-ROM proof permits only 22 source text allocations relative to
battle-cries-alpha; CRC and all game code remain exact. All 1,244 earlier UI
entries, 4,049 drafts, 299 choices, 128 layout words, graphics, Latin keys/defaults,
184 Book allocations and final 64 FF are unchanged. It checks all original
callers, six mappings, 24 pause draws, all signed 16 counter values and 3001 timer
states. Previous catalogs reproduce the exact preceding ROM/BPS. Independent
Floating IPS application reproduces the current target. Read-only chksum64 agrees
with CIC-6102 CRC1/CRC2 C04924C8 D4A73357.

Apply releases/minigame-hud-alpha.bps directly to the exact original Japanese
ROM; do not stack patches. RESUME.md supplies the full current build command.
Target 32 MiB; MD5 1C2F9715A9E097BBE6EA4919A73AE2A9; SHA-256 71bd3d610797f2b1c38b1fbb5c565a8603986cc18311a40511e323ec7b56dae3.

The AES-256 backup uses ordered 96 MiB chunks and the existing private passphrase.
Part/whole-cipher/plaintext ZIP identities and sidecars verify. Fresh restoration
verifies **1,593 files**, source revision, hashes/modes, library symlink,
unchanged reference/default EEPROMs, runtime evidence and six regenerated
exact-ROM profile files. The full test suite, workspace rebuild and portable
ROM proof pass in that restoration. With limited disk, reproducible ZIP/cipher/
decrypt/fresh-restore staging uses /dev/shm. After proof, the superseded restore's
source/canonical/manifest and extras are verified and preserved before cleanup;
the new restored tree moves to persistent /workspace/work and is reverified.
Current minigame-hud and preceding battle-cries ciphertext/restores are retained.
Historical patches/backups remain in Git/GitHub; credentials/passphrase are
excluded. Verified staging is removed after identity checks.

Further discovery targets include GB/Transfer Pak errors, collector/shop notices,
credits, title mode/audio captions and remaining bitmap text. The kana candidate
queue includes debug text/false positives and is not a remaining-string count.
