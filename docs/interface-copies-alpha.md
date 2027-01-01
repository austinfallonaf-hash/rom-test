# Interface copies alpha

This batch adds **31 ordinary UI entries**: Star Collection's title and six
achievement pairs, GB conversion result/title/stat labels, and character-selection
title/button/stat labels. Coverage is **4,049 native drafts, 1,079 ordinary UI,
299 choices and twelve captions in four bitmap resources**. The 80-cell Latin
keyboard and both default-name pairs are retained. Other UI/images, language
editing and full-game QA remain; the game is still a partial English draft.

## Wording and source allocations

Stars uses eight-cell achievement rows: Story/Cleared!, GB Link/Perfect!,
Battles/100 done, Dome/S Rank!, Minigame/500 wins and Bot Book/Complete.
Original achievement flags, thresholds, event timing and logic remain unchanged.
Thirteen source records have 20-byte stride. The paired temporary buffers are
18 bytes apart; each English row plus NUL fits, with at most eight visible cells.
The character-selection prompt uses A, key and : OK at fixed x 46/58/94; their
one/three/four-cell bounds preserve the original component positions.

The GB result suffix is built! with one leading and **seven trailing spaces**.
Seven visible glyphs match the original suffix; fourteen ASCII bytes retain its
original ShiftJIS byte length. The unchanged success code measures the converted
name and suffix separately, centers their combined span and derives the suffix
X from the name length. The quoted-name format remains exact. Preserving the
suffix's byte length retains both positions for every possible name length.
Do not trim its padding. Numeric separators/format strings, empty placeholders
and debug labels are unchanged; saved bot/player names remain data.

| Offset | Original | English (trailing spaces omitted here) |
| --- | --- | --- |
| 0x99c20 | スターコレクション | Stars |
| 0x99c34 | ストーリーモード | Story |
| 0x99c48 | 　クリアー！　　 | Cleared! |
| 0x99c5c | ＧＢコンバート　 | GB Link |
| 0x99c70 | 　だいせいこう！ | Perfect! |
| 0x99c84 | バトル１００かい | Battles |
| 0x99c98 | 　たっせい！　　 | 100 done |
| 0x99cac | バトラードーム　 | Dome |
| 0x99cc0 | Ｓランククリア！ | S Rank! |
| 0x99cd4 | 　ミニゲーム　　 | Minigame |
| 0x99ce8 | ５００かいクリア | 500 wins |
| 0x99cfc | ロボポンずかん　 | Bot Book |
| 0x99d10 | 　かんせい！　　 | Complete |
| 0x20bf0c | がつくられた！ |  built! |
| 0x20bf1c | ＧＢコンバート | GB Link |
| 0x20bf2c | ＨＰ | HP |
| 0x20bf34 | ＥＰ | EP |
| 0x20bf3c | こうげき | ATK |
| 0x20bf48 | ぼうぎょ | DEF |
| 0x20bf54 | すばやさ | SPD |
| 0x20bf60 | ＣＰＵ | CPU |
| 0x228188 | キャラセレクト | Select |
| 0x228198 | Ａ | A |
| 0x22819c | ボタン | key |
| 0x2281a4 | ：けってい | : OK |
| 0x2281c0 | ＨＰ | HP |
| 0x2281c8 | ＥＰ | EP |
| 0x2281d0 | こうげき | ATK |
| 0x2281dc | ぼうぎょ | DEF |
| 0x2281e8 | すばやさ | SPD |
| 0x2281f4 | ＣＰＵ | CPU |

## Title readers and guards

Three linked copies of the existing Book title reader receive the same six-word
ASCII/Japanese correction. The original computes x=160-bytes*3. The guarded
replacement doubles an ASCII byte count before that multiplication, giving
x=160-cells*6 while retaining the exact Japanese path. It preserves the first
byte in t0 in strlen's existing delay slot; strlen's unchanged implementation
leaves t0 intact. Calls, stack/frame state and the final sign extension remain.
No new game storage or executable region is allocated.

| Heading | Data offset | Reader start | ROM/RAM delta |
| --- | --- | --- | --- |
| Stars | 0x99C20 | 0x99B40 | 0x80023810 |
| GB Link | 0x20BF1C | 0x207CA8 | 0x7FEBC540 |
| Select | 0x228188 | 0x2262CC | 0x7FE98C30 |

Every changed text slot has verified direct callers. Independent encoded local
joins validate each module mapping. The new layout catalog preserves its 110-word
prefix and appends 18 guarded words, for 128 total. The builder requires each
heading's own six-word block and rejects missing/wrong guards. The new tests
execute every copied title's actual integer sequence for ASCII lengths 0..16
and Japanese examples, including delay-slot timing and register preservation.
Older menu/layout catalogs still reproduce their original ROM/BPS.

## Native observations and limits

The exact ROM 09975ECB71887086337222A04D31E6C4 cold-boots from an isolated native
reference EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin.
The reference EEPROM bytes, including the existing stats/items, remain exact. Native ship navigation reaches Stars; selecting
Yes at the existing facility prompt opens Star Collection. The new Stars title
is centered correctly on its plate. This save's six achievement cards remain
blank, so their twelve descriptions are not claimed as observed. Only the new
title at 0x99C20 is natively confirmed; the other 30 new labels and GB/selection
centering paths remain build-validated. No achievement is awarded or forced.
Normal exit leaves reference/default/runtime EEPROMs identical. No in-game save,
savestate, earlier-ROM state, GB transfer or bot/name change is used. Hardware,
new-name persistence and wider gameplay coverage remain outstanding.


The GB conversion/result and character-selection panels remain build-validated
unless explicitly listed above. No real GB transfer, controller/hardware support,
new-name persistence, achievement award or full playthrough is established by
these checks. See coverage.json for observed and build-only text offsets.

## Reproduction and preservation

All **175 tests** pass in source and clean restoration. Portable actual-ROM proof
permits only 31 text allocations, 18 guarded title words and the eight CRC bytes
relative to inventory-overlays-alpha. It preserves all 1,048 earlier UI entries,
4,049 native records, 299 choices, 110 prior guards, four graphics programs/owners,
Latin keyboard/defaults, 184 Book allocations and final 64 FF bytes. It checks
every original caller/mapping, fixed row/button bounds, suffix length/positions,
three title instruction sequences and prior ROM/BPS reproduction. Independent
Floating IPS application reproduces the final target. Read-only chksum64 agrees
with CIC-6102 CRC1/CRC2 **F43C1824 0DB7DBE3**. No new ROM storage is used.

Use the build command in RESUME.md with the new menu/layout and existing
--keyboard/graphics. Apply releases/interface-copies-alpha.bps directly to the
exact original Japanese ROM. Target size 32 MiB. MD5 09975ECB71887086337222A04D31E6C4.
SHA-256 c25614b414a4284b4e2ebdd63ef3a25689ab5c9ecbe9b51fcc74f08e13cbcf1c.

## Recovery and remaining work

The two AES-256 parts use 96 MiB chunks, below GitHub's 100 MiB file limit. All
ordered-part/whole-cipher/plaintext identities and three sidecars are checked;
the automated proof streams the ordered parts through GPG and restores the
exact ZIP into a new directory. Verification covers **1,520 payload files**,
source revision, modes, library symlink, native saves/evidence and all six
regenerated exact-ROM profile files, then repeats the suite/rebuild/portable proof.
The recovery passphrase stays outside Git. Current/preceding inventory-overlays
snapshots and restores are retained. Superseded Latin restoration is manifest/
source/canonical checked, with extras preserved before cleanup after the new
restore passes. Generated cipher/plaintext copies are removed only after their
recorded hashes agree. Historical source, patches and ciphertext remain in Git.

The four earlier exact-copy candidates are translated. A broader re-scan of
known longer UI strings now yields zero matching untouched copies; this excludes
short/novel/compressed/image text and does not establish whole-game completion.
Simulator power headings and opening book cover remain Japanese. Language editing,
new-name persistence, hardware and full-game playtesting remain on the backlog.
