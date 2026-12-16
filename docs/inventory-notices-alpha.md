# Inventory and ship notices alpha

This batch adds **20 UI entries**: inventory categories, discard instructions,
full-inventory text, item-name suffixes, comparison headers/stat rows and four
ship notices. RAM/EP Latin labels are normalized alongside the Japanese labels.
Coverage is **4,049 native records, 976 UI strings, 299 choices and twelve bitmap
captions in four resources**. This remains a partial English draft.

## Wording and composition

The category names retain Gear, Apps, Seed and Food. New/Held are short comparison
headers. The inventory instruction reads Drop one item. An original flag decides
whether to prepend Inventory full. and a newline. The original %s%s formatter
joins a converted item name with a question/result suffix; both English suffixes
start with a newline, keeping a full sixteen-cell name above Drop it? or Dropped.
No name is changed and no inventory action/branch is modified.

The full prefix+instruction fits two sixteen-cell lines. Both name+suffix forms
fit two lines with a sixteen-cell name. Original conditional concatenation,
format, category-pointer table and call sites stay exact. This is a composed
message proof; validating a suffix alone would miss its preceding item name.

ATK/DEF/SPD/PWR/RAM/EP keep their original number columns, %3d minimum widths and
units. ASCII spaces replace the original glyph/space padding cell-for-cell.
Five direct arguments come from signed16 loads, requiring six decimal cells
including -32768. Gear RAM computes 10*x; app RAM computes 10*(x+1), so both need
seven cells including the sign. The longest RAM row is twelve cells; direct
rows are at most eleven. All **458,752** possible source-value/layout cases across
seven call sites preserve the numeric value, column and entire row width.

The four ship notices retain a terse greeting, a sigh/still-here remark, the
hundredth-day observation and rat infestation warning. The day 100 condition still
compares against decimal 100; no event timing or gameplay state is changed.

| Offset | Original | English (`/` is a line break) |
| --- | --- | --- |
| 0x104524 | んっ…　なんだ？ | Hm... What? |
| 0x104538 | ふ〜　まだいるのか…？ | Sigh... Still / here? |
| 0x104550 | きょうは　１００にちめ / おもったより　ながかったな | It's day 100. / Longer than / I expected. |
| 0x10459c | ネズミが　たいりょうに / はっせいした！！ | Rat infestation! |
| 0x104a08 | パーツ | Gear |
| 0x104a10 | ソフト | Apps |
| 0x104a18 | シード | Seed |
| 0x104a20 | フード | Food |
| 0x104a38 | どれか　すててください | Drop one item. |
| 0x104a50 | もちものが　いっぱいです /  | Inventory full. /  |
| 0x104a74 | を / すてますか？ |  / Drop it? |
| 0x104a88 | を / すてました |  / Dropped. |
| 0x104a9c | てにいれたもの | New |
| 0x104aac | もっているもの | Held |
| 0x104abc | こうげき　%3d | ATK  %3d |
| 0x104acc | ぼうぎょ　%3d | DEF  %3d |
| 0x104adc | すばやさ　%3d | SPD  %3d |
| 0x104aec | ＲＡＭ　%3dＭ | RAM %3dM |
| 0x104afc | いりょく　%3d | PWR  %3d |
| 0x104b0c | ＥＰ　　　%3d | EP   %3d |

## Code and layout evidence

composition-code.json records original bytes/hashes, address mappings, conditional
prefix/copy/concatenation, both unchanged %s%s suffix calls, the day 100 branch,
five direct signed16 call sites and both scaled RAM calculations. Readable
original disassembly is included. The overlay code and constants use ROM+0x7FFF1650;
the encoded jump at 0xF8D8C targets the shared join at ROM 0xF8DA8 / RAM 0x800EA3F8.
This independently verifies the mapping instead of using the core-code base. The host-side portable verify_actual.py checks
these code bytes and pointer/format bytes remain original, validates composed
messages and exhaustively checks all source values. No game code or builder
behavior is changed by this batch. Existing O-control guards remain unchanged.

## Native validation and limits

The exact release ROM cold-boots from an isolated reference EEPROM copy.
File A retains day 2, 500G, player name グリアああ and Merlin's original stats,
Charm and Fire v1. The existing Gear canvas displays EQUIPPED/SPARE PARTS,
Charm and ATK7 / DEF8 / SPD0 / RAM10M correctly, with an empty spare list. No item or
part is changed. This is a regression check; none of the 20 new notice/overflow/
comparison contexts is reached. All 20 remain build/layout-validated. Normal
exit leaves reference/default/runtime EEPROM hashes identical. No in-game save
or savestate is used, and no earlier-ROM state is loaded.

All 20 new contexts remain build-validated. Full-inventory selection/comparison,
positive/cancelled item discard, rare/long names, day 100 and infestation events
were not reached in this run. No item was discarded and no inventory overflow
was artificially constructed. The code/format/layout proof does not establish
native drawing or branch coverage. Earlier unplayed training/ghost/O-control,
Collector/rename/evolution and hardware limits remain. Saved player/bot names
are existing data; the Japanese names in the file/profile are not UI headings.

## Build and preservation

Only the 20 original text allocations differ from training-results-alpha. All 956
previous UI entries, 4,049 native records, 299 choices, four graphics programs/
owners, 107 layout guards, 184 Book allocations, code/checksums and final 64 FF bytes
remain byte-for-byte identical. The preceding ROM/BPS reproduce exactly with
current tools and the previous catalog. No new ROM storage is used. All **167
tests** pass in source and clean restoration. Floating IPS independently
reproduces the target; read-only chksum64 agrees with CIC-6102 CRC1/CRC2
**603D64ED 4BB35E71**.

```sh
python -m tools.build_story local/original.z64 \
  --menu translation/inventory-notices-menu.json --story translation/late-dialogue-text.json \
  --choices translation/story-choices.json --layout translation/interface-layout.json \
  --graphics translation/parts-graphics.json --update-checksum --validate-moves \
  --output local/inventory-notices-alpha.z64 --patch local/inventory-notices-alpha.bps
```

Apply releases/inventory-notices-alpha.bps directly to the exact original.
ROM size remains 32 MiB. MD5: `3F3D7C0F5859B2D1E6BC4FE783C6431D`.
SHA-256: `c2c06d52b9b2c99f9e4de57815deb0bea2e115b2eafc7ba2ed4e73d83a6cb80c`.

## Recovery and retention

The AES-256 snapshot verifies **1,347 payload files** through a fresh
restore: payload/source hashes, modes, emulator library symlink, native saves/
evidence, all six regenerated exact-ROM profile files and ciphertext parts/
index/checksum identities. Existing passphrase stays outside Git. Both ordered
parts, JSON index and all three checksum files are required.

Current/preceding training-results snapshots and verified restores are retained.
The older 1,254-file ship-actions restore/cipher is checked against its manifest,
source commit and canonical private assets, with 38 generated extras preserved
before removing its test tree after the new restore passes. Sparse omission of
its committed cipher working copies frees 157,767,876 bytes. Git/GitHub retain
all history and source. Recovery instructions are in RESTORE.md/backups/README.md.

Four older generated canonical ROM working copies (Parts, evolution, Recall,
ship-actions) match their shipped manifests/committed BPS hashes and independent
Flips reconstruction, byte-for-byte. Their ledger records all identities and
134,217,728 reclaimable bytes. Remove only those verified copies after the new
restore and older restore/source/canonical/extras checks. Original/current/
preceding training-results ROMs and unmatched prototypes remain. Historical
patches/ciphertext remain; RESUME.md gives the exact regeneration command.

Next: remaining genuine UI/graphics and new-game name defaults at 0x2213B4/0x2213BC,
after verifying input initialization and glyph/byte limits. Existing saved names
remain data. Skip false scan starts at 0x1041AF/0x21E4D8: their actual completed
strings begin at 0x1041B0/0x21E4E0.
