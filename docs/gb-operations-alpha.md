# GB operations alpha

Adds **60 entries**: 38 colored warning rows, thirteen operation-guide rows,
six loading/save rows and three operation labels. Coverage is **4,049 native
drafts, 1,360 UI entries, 299 choices and twelve bitmap captions**, retaining
the Latin keyboard/default-name pairs. Other module copies, collector/shop text,
credits, title/bitmap text, language review and full-game QA remain.

The three guides explain swapping N64/GB Robopon, swapping stored Robopon between
File A/B and making food from a GB cartridge. Both swap guides still explicitly
say the game will save. The food warning retains the once-per-day limit and the
food-capacity warning. Loading, failed read and missing File A/B messages keep
their original fields. The menu labels read GB transfer, Swap bots and Make food.

## Original storage and color/layout guards

| Table | ROM range | Cards | Rows/card | Row/card stride |
| --- | --- | --- | --- | --- |
| Colored warnings | 0x20A388..0x20B348 | 14 | 6 | 48/288 bytes |
| Operation guides | 0x20B348..0x20B7C8 | 3 | 6 | 64/384 bytes |
| Loading/save | 0x20B7C8..0x20BC48 | 4 | 6 | 48/288 bytes |

All 57 translated rows keep sixteen visible cells, including deliberate ASCII
spaces. Every original C000/C002/C004 sequence remains exact and in order, with
highlighted N64/GB, character, File A/B and food concepts retained. The original
source+NUL allocation and remaining slot padding stay exact; all 69 blank rows
are untouched. Do not trim padding or treat control bytes as display cells.

All three readers draw six rows at x 64, y 130+14*row. The proof executes their
actual integer card/row pointer calculations for all 126 slots, and executes the
row-position arithmetic. The unchanged color parser and common ASCII/Japanese
glyph path ensure sixteen target cells retain the original glyph advances.
The independent encoded module join confirms overlay delta 7FEBC540.

The operation labels at 0x20BEA8/20BEC0/20BED8 keep the original three-pointer table
at 0x20BEEC, stack copy and fixed x 94/y 58+16*index positions. Their lengths 11/9/9
fit the original common maximum of eleven glyphs. Selected/unselected colors,
menu gating, calls and game behavior are unchanged. No centering repair or new
layout words are needed. Cartridge-header compatibility identifiers in
0x20BC48..0x20BEA8 remain byte-for-byte original; these are matching data, not
UI captions to translate.

## Native observations and limits

Exact ROM D964136471F5B6F015A715DB5CB4A392 cold-boots from an isolated reference
EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin's original
HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm and Fire v1. Saved Japanese
names remain unchanged data. Native navigation reaches 2F/GB Link. Yes displays
the new N64/GB swap guide; Down selects the File A/B stored-bot guide; another
Down after returning selects the food guide. All thirteen guide rows fit and
retain their colored highlights. Both swap pages explicitly say Swapping will
save your game. A on the File A/B option displays File B is / not present.
Those two new status rows are observed. Fifteen exact new offsets are confirmed.
The three upper menu labels were not visible in this check and remain build-only.
A on the food option displays the missing-Transfer-Pak prompt. Its identical
plain/colored copies prevent a new per-offset claim, so it is regression-only.
Normal exit leaves reference/default/runtime EEPROMs identical. No physical
Transfer Pak/cartridge, successful swap/food creation, in-game save, savestate,
earlier-ROM state, item/name change or forced error injection is used. File B
was already absent. Other 45 new entries remain build/reader-validated. Native
checking uses Glide64mk2. Real transfers/saves/recovery, new Latin-name persistence,
context review, hardware and full playthrough remain outstanding.


coverage.json lists exact new offsets confirmed by captures. Other cards/labels
remain build/reader-validated unless explicitly observed. Real GB hardware,
cartridge compatibility, transfer/save success and in-access recovery are not
established by cold-boot checks. Old ROM savestates are never used. Language/
context review, newly entered Latin-name save/reload and full playthrough remain.

## Reproduction and recovery

All **179 tests** pass in source and clean restoration. No builder change or
new implementation-mirroring tests are needed for this data-only batch.
Portable actual-ROM proof permits only 60 original text allocations relative to
gb-link-panels-alpha. CRC/game code, all 1,300 earlier UI entries, 4,049 drafts,
299 choices, 128 words, graphics, Latin data, 184 Book allocations and final 64 FF
stay exact. It verifies source/control/width/budget/padding guards, all three
fixed tables, menu pointers/positions and exact cartridge identifiers. Previous
catalogs reproduce the preceding ROM/BPS, and independent Floating IPS application
reproduces the current target. Read-only chksum64 agrees with unchanged CIC-6102
CRC1/CRC2 C04924C8 D4A73357. Apply releases/gb-operations-alpha.bps directly to
the exact Japanese original; do not stack patches. RESUME.md gives the build.
Target 32 MiB; MD5 D964136471F5B6F015A715DB5CB4A392; SHA-256 06ce6c6b03f7ff93cb38fd07a3257e0e5853c45ddfb3097471dc6dfb6408c5b5.

The AES-256 archive verifies **1,677 payload files**. All ordered 96 MiB
parts, whole ciphertext, plaintext ZIP and sidecars verify. Fresh restoration
checks source revision, hashes/modes, library symlink, native saves/evidence and
all six regenerated exact-ROM profile files, then repeats the full suite,
workspace rebuild and actual-ROM proof. The historical five archived patch
recipes still reconstruct their seven recorded targets; those raw working
copies were already removed previously, so their deletion is not repeated.
Temporary ZIP/cipher/decrypted/fresh-restore staging uses /dev/shm; the verified
restore moves into persistent workspace storage and its identities reverify.
Current GB operations and preceding GB Link snapshots/restores are retained.
Superseded minigame-hud restoration requires source/canonical/manifest/extras
checks before cleanup after new recovery. An older canonical ROM may be removed
only after independent original+committed-patch reproduction and a new recovery
pass. The passphrase/credentials are excluded; staging is hash-checked before
removal. Historical source/patches/ciphertext remain in Git/GitHub.

The workspace retains nine preview and nine old research caches as .z64.gz,
separate from the release recovery payload. These remain losslessly preserved
beside their former raw paths. They are generated historical work, separate from
original/current/preceding/restoration ROMs, which remain raw. gzip -dk restores
a raw copy; SHA/size/mode/mtime recovery metadata lives under
/workspace/work/recovery-manifests. This is lossless storage compaction, not
discarding unmatched variants.
