# Credits alpha

Adds **83 nonblank credit fields**: 22 staff roles and 61 names/groups across
23 cards. Cumulative coverage is **4,049 native drafts, 1,487 UI entries, 299
choices, 190 guarded layout words and twelve bitmap captions**, retaining the
Latin keyboard/defaults. This remains a partial draft; ending playback, name
review, other UI/images and full-game QA remain.

## Fields and names

The bank starts at 0x1B3D80. Each 554-byte record has a signed16 row count, a
40-byte heading at +2 and sixteen 32-byte name slots at +42. Active row counts,
all ten active spacer fields, unused slots and final FFFF at 0x1B6F46 remain
original. Headerless continuation cards keep their original blank heading.
No pointer or credit record is relocated. The subsequent callback table and
ending reward text are untouched.

UI entries can now explicitly name allocation_bytes. The builder verifies the
exact original source string/NUL and every remaining byte is zero before using
that complete fixed field. Defaults retain the old source+NUL budget. Integer
bounds, target budget, original-byte and full-span overlap checks reject unsafe
expansion; BPS/native/layout/graphics overlap checks share the same allocation.
Credit entries additionally require their exact 40/32-byte slot locations/sizes
and every required width-reader word. This uses proven field padding to keep
full names, including Katsunori Takahashi and Atsushi Shimoda.

Names are phonetic English drafts from the ROM's kana, with given name first,
ASCII long vowels and the original credited aliases retained. Studio Guido,
Kalta Otsuki, Tomori Kudo and Chiko Yamanaka spellings were cross-checked against
[related Robopon Star credits](https://www.mobygames.com/game/77117/robot-ponkottsu-star-version/credits/gameboy-color/).
Takanori Ohde also matches the [related Sun credits](https://www.mobygames.com/game/64281/robopon-sun-version/credits/gameboy-color/).
These are related titles, not a transcription of these N64 cards, and does not
verify every official Latin spelling. All original kana remains in the catalog
for review. Comic BomBom Editors is an organization, not an invented person.

## Card width reader

Overlay delta 0x7FF0E8D0 is supported by the independent immediate-epilogue join
at 0x1B0C3C and actual card-pointer arithmetic. The three original strlen call
addresses at 0x1ACE2C/0x1ACED8/0x1ACF40 remain exact. Their v0/v1-only core routine
leaves the first-byte classification in t0 intact. Fifty guarded word changes
remove redundant pointer moves, classify ASCII before the call, and double its
returned byte count before the original *6 width calculation. Japanese strings
and intentional spacer fields keep their exact previous widths.

The resulting width includes complete twelve-pixel ASCII cells, with the original
fifteen-pixel name indent. Heading font12, name font8, thirteen-pixel row step,
card heights, counts, scrolling logic and drawing arguments stay unchanged.
Every final centered group fits within 320 horizontal pixels; maximum width 264.
Names use a conservative twelve-pixel width allowance despite their eight-pixel
font. Initial/offscreen animation positions remain intentional and unchanged.
The actual-ROM proof executes all card/row pointer paths and all field-width
blocks, checks the original strlen implementation, and retains every spacer,
unused field, count and sentinel. card-layout.json records all 23 group dimensions.

## Native regression and limits

The exact ROM B29C7F3353D18182DB389E44BB1CC62A cold-boots from an isolated
reference EEPROM. File A retains day2/500G, player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese names
remain unchanged data. This is a native cold-load/status regression only: the
ending is not reached, so none of the 83 new credit fields is claimed observed.
All 23 cards are build/reader-validated, including fixed field guards, original
spacer/unused fields, counts/sentinel, actual MIPS pointer/width execution and
maximum centered width 264. Ending glyph rendering, card animations and official
name spellings still need review in context. No gameplay progress, item/name
change, in-game save, savestate, old-ROM state or forced RAM value is used.
Normal emulator exit leaves reference/default/runtime EEPROMs identical.


None of the 83 new fields is claimed natively observed. Ending font/animation,
branch playback and name spellings need review in context. Source/MIPS/width
checks do not establish an actual completed ending. Existing Japanese saved
names remain data. Hardware, full playthrough, successful GB/Collector operations
and newly entered Latin-name save/reload remain outstanding.

## Reproduction and recovery

All **187 tests** pass in source and clean restoration. Eight added tests cover
zero-padded allocation safety and cross-layout overlaps, actual MIPS card-address/
width paths, Japanese/spacer compatibility, fixed call sites and missing/wrong
allocation/layout rejection. The prior 179 tests continue passing. Actual-ROM
proof permits only 83 complete fields and fifty reader words relative to detail-
panels-alpha; all earlier 1,404 UI entries, 4,049 drafts, 299 choices, 140 layout
words, graphics/Latin data, Book allocations/final 64 FF and other code stay exact.
Previous catalogs reproduce the previous ROM/BPS and Floating IPS independently
applies the current BPS. Read-only chksum64 agrees with unchanged CIC6102
C04924C8 D4A73357. Target 32 MiB; MD5 B29C7F3353D18182DB389E44BB1CC62A;
SHA-256 5aa17a3ac57f7091dbac05202b2d96a10e1fa8e4cac9ca76206ea94c58436476. Apply releases/credits-alpha.bps directly to the exact
Japanese original; never stack patches. RESUME.md gives the guarded build.

The encrypted backup verifies **1,799 payload files**. Every ordered
96 MiB part, whole ciphertext, plaintext ZIP and checksum sidecar verifies.
An empty-directory restore checks source revision, hashes/modes, emulator library
symlink, three EEPROMs, evidence and six regenerated profile files; it repeats
all tests, workspace rebuild and actual-ROM proof. Five historical patch recipes
still reproduce seven targets; their completed raw-copy removal is not repeated.
Verified fresh restoration moves from /dev/shm into persistent workspace and its
hashes/modes/profile reverify. Current credits and preceding detail-panel backups/
restores remain. Superseded Collector restoration needs source/canonical/manifest/
extras checks and new clean recovery before cleanup; unmatched extras are kept.
An older canonical ROM requires independent original+committed-patch reproduction
before removal. Credentials, passphrase and Git metadata are excluded.

Promisor/sparse Git storage and the bounded historical ciphertext RAM alternate
are unchanged. Source, refs, private assets and current/preceding parts remain
persistent; backups/README.md documents tmpfs-reset recovery and the automatic
viewer prefetch limitation. Asset restoration does not depend on the Git cache.
