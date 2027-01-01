# Special Book name and English name fit

The hardcoded バケまる at 0x10DA0C now reads **Bakemaru**, a provisional romanization.
It is used by three original Book readers when the species ID equals 50, bypassing
the ordinary native name-table lookup. It is separate from native record 2857
(Gria), which begins the character-name records. No species ID, lookup, saved
player/bot nickname, registration state or access condition changes.

This adds one UI field: cumulative coverage is 4,049 native drafts, 1,573 UI entries,
299 choices, 205 layout words and 48 bitmap lines in nineteen resources. The broad
uncompressed kana queue becomes empty, which is not a whole-game completion claim.
The full-width unknown-class question marks at 0x10DB1C remain intentional data.

## Name readers and layout

Bakemaru occupies the original 9 bytes including NUL. All three original pointers
at 0x10811C/0x108C34/0x109B08 still resolve to 0x800C164C with overlay delta
0x7FFB3C40. Original ID 50 branches, populated/unknown rows, %02d:%s formatting,
indexes, numeric/stat/name lookups and controls remain intact.

English names need more room than their Japanese spellings. The largest numbered
row is 14 cells (Mochimocchi plus two digits/colon). Two horizontal scale words,
0x10818C and 0x108238, become 0.625 for populated and empty rows alike. At twelve
pixels per full cell, the largest row occupies 105 pixels within the 112-pixel
list-width bound. Vertical scale 1.0, row positions/heights/colors and aligned
indexes are preserved. All 49 ordinary English species names plus Bakemaru are
checked; no main-table spelling is changed to shorten a name.

Six words in 0x109B0C..0x109B24 repair the copied name-centering reader. A leading
ASCII byte uses one cell per byte; original Shift-JIS names retain strlen//2.
The verified strlen at 0x70820..0x70844 uses a0/v0/v1 and preserves the saved t0
first byte. Original signed narrowing, y54, font8 and scale1 remain. Bakemaru
centers at x68, spanning x20..116 at 96 pixels; previously the ASCII name would
start at x44. Tests execute the MIPS for ASCII 0..16, empty/dash names, Japanese
and full-width Latin. This preserves uniform Shift-JIS positioning; it is not
a general mixed-script shaping engine.

The separate fixed-position special-name reader at 0x108C0C uses horizontal
scale 0.75: Bakemaru occupies 72 pixels from panel x+56. Its y92/font8/vertical
scale and other arguments remain exact. All nine new words are required by
tools.ui_layout when the new literal is present; missing or wrong words reject
the build. Older catalogs retain their original layout requirements.

Only the 9-byte literal and nine layout words differ from Model Viewer. All other
ROM bytes, header/CIC6102, earlier 196 layout words, prior translations, graphics,
keyboard, book storage and tail stay exact. No code relocation, allocation,
parser, loader, mechanic or save-format changes.

All 217 tests pass in source and fresh recovery. Three new tests exercise actual
ASCII/Shift-JIS centering, require every guarded word and bound current Book rows.
Actual-ROM proof reconstructs prior ROM/BPS, checks original branches/readers,
formatters/words/widths and every outside byte, executes the emitted centering
MIPS, validates CIC6102 and independently applies the cumulative BPS with Flips.
Target MD5: 93B0D48054AC8434C79D70AC2B89A7C0. Target SHA256: 1e6e48a38e556a6e7cf83ae964dc2488682e0be9d205ba124b62cb3ad205a6c6.
CIC6102: EA932246 2097987A.

Apply releases/book-name-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Catalogs: translation/book-name-menu.json and
translation/book-name-layout.json; other catalogs remain unchanged.

## Native scope

Two exact-ROM 93B0D48054AC8434C79D70AC2B89A7C0 cold boots use separate native EEPROM
copies, with CIC6102 EA932246 2097987A. File A retains day2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, Start/Delete, ship wake, pause and profile
are observed. Native navigation reaches the Bot Book console/list. Empty rows
and the populated 38:Merlin row use the new horizontal scale, remain readable,
align their indexes and fit the left pane. Merlin's right data panel retains
64 No./038, GB No./161, Caster/Water, 120cm/130kg and Logged1. Its biography page
and name plate are observed. The first pass stopped on unregistered row37;
its captures are labeled empty, not Merlin. The second pass reaches row38.
Bakemaru itself, its fixed-position heading and the new ASCII centering branch
remain build/reader-validated. No special species, registration flag or gameplay
state is enabled/forced. Mochimocchi's maximum-width row is bounded in source,
not observed natively. Normal exits leave reference/default/both runtime EEPROMs
identical. No item/name change, assignment, training charge, in-game save,
savestate, earlier-ROM state or forced RAM write occurs. Saved Japanese names
remain data. Earlier language/ending/hardware/GB/full-game QA limits remain.

## Recovery and remaining work

AES256 recovery verifies 2,612 payload files plus manifest, source revision,
hashes/modes/safe symlink, native saves, evidence and six regenerated emulator
profile files. Fresh recovery repeats 217 tests, workspace/ROM/BPS proof and five
preserved recipes producing seven historical targets, then is persisted/rechecked.

HEAD keeps Book Name and preceding Model Viewer snapshots. HISTORY.json preserves
338 retired paths under immutable published anchors. All history, tags and
canonical snapshots remain. Older Data Menu generated recovery is source/
canonical/hash checked, with 52 extras preserved before cleanup after new recovery;
its ROM is reproduced through original+committed BPS first. Preserve original/
current/preceding ROMs, unmatched research, recipes, source and private assets.
Bot Editor's 45-ciphertext cache proof/recipe remains inherited. The Book RAM
ledger stays empty with zero eager historical downloads.

Remaining work includes other encodings/short/full-width/romanized debug terms,
images/copies, contextual language, special-name/longest-name coverage, actual
ending, full-game/native/hardware QA and new Latin-name persistence. A kana scan
cannot establish whole-game completion. Saved Japanese names remain data.
