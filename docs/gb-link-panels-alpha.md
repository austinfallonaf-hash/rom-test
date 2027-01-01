# Game Boy Link panels alpha

Adds **34 rows in twelve GB Link status/error cards**. Cumulative partial-draft
coverage is **4,049 native records, 1,300 UI entries, 299 choices and twelve
bitmap captions**. All earlier translation data and Latin keyboard/defaults remain.
Other GB information/operation tables, collector/shop text, credits, title/bitmap
text, language review and full-game/hardware QA remain outstanding.

## Panel wording

The rows cover busy access, missing/incorrectly connected Transfer Pak, cartridge
connector faults, missing/wrong Robopon cartridges, cartridge removal/reinsertion,
possible disconnection, retrying access and missing save data. Robopon uses the
project's established English name for ロボットポンコッツ. The two missing-Pak
cards retain their separate slots without inferring an unsupported port number.

| Card | Header offset | English rows (padding omitted here) |
| --- | --- | --- |
| 0 | 0x2095f0 | Accessing... / Do not remove / the GB cartridge |
| 1 | 0x209712 | Insert a / Transfer Pak in / the controller. |
| 2 | 0x209834 | Insert a / Transfer Pak in / the controller. |
| 3 | 0x209956 | Transfer Pak / connection error |
| 4 | 0x209a78 | GB cartridge / connector error. |
| 5 | 0x209b9a | Insert Robopon / into the / Transfer Pak. |
| 6 | 0x209cbc | No Robopon / cartridge in the / Transfer Pak. |
| 7 | 0x209dde | GB cart removed / during access. / Please reinsert / the cartridge. |
| 8 | 0x209f00 | GB cart removed / and reinserted / during access. / Retrying access. |
| 9 | 0x20a022 | Controller or / Transfer Pak may / be disconnected. / Retrying access. |
| 10 | 0x20a144 | Wrong Robopon / cartridge. |
| 11 | 0x20a266 | No save data! |

## Original readers and storage

The bank occupies ROM 0x2095F0..0x20A388. Each 290-byte card starts with a signed 16
row count and reserves six 48-byte row slots. The twelve counts remain
3/3/3/2/2/3/3/4/4/4/2/1. Used source rows contain exactly 16 Japanese glyphs,
32 Shift-JIS bytes plus NUL and zero padding. Every target has exactly 16 printable
ASCII cells, including deliberate leading/trailing spaces, and fits the original
33-byte source+NUL allocation. Do not trim those spaces. Header counts, remaining
padding and unused row slots remain byte-for-byte original.

Reader 0x1FF9C0 selects bank+card*290+2+row*48. The encoded pointer resolves to
RAM 0x800C5B30 using independently checked overlay delta 0x7FEBC540. It draws at
x 64, y 167-7*count+14*row. The portable proof executes the actual integer pointer
and position sequences for every card/row. It checks every original selection
caller and verifies the unchanged row renderer's ASCII and Japanese paths join
the same glyph counter/draw/advance path. Sixteen ASCII cells therefore preserve
each original row's sixteen glyph advances without assuming byte count is width.
No code, format/branch logic, new storage or sprite program is introduced.

## Native observations and limits

Exact ROM C0207496253F6FDC71898ADDA0376696 cold-boots from an isolated reference
EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin's original
HP 22/EP 22/ATK 29/DEF 30/SPD 20/CPU 1/Orbs 200, Charm and Fire v1. Existing Japanese
saved names remain data. Ship navigation reaches 2F/GB Link; Yes opens the native
GB Link screen. Its operation/information footer remains Japanese and is pending
translation. A subsequent A attempt displays the new three-line missing-Pak text:
Insert a / Transfer Pak in / the controller. It fits and is readable without
clipping. Cards 1 and 2 have identical translated rows; their exact physical source
copy is not resolved here. The visible English text is confirmed, with no per-
offset claim for either copy and no claim that both ran. Other error text and
in-access removal/retry/save branches remain build/reader-validated.
Normal exit leaves reference/default/runtime EEPROMs identical. No real Transfer
Pak or cartridge is attached; no transfer, in-game save, savestate, earlier-ROM
state, item/name change or forced error injection is used. The native check uses
Glide64mk2. Hardware compatibility/recovery, newly entered Latin-name persistence,
language/context review and full-game playthrough remain outstanding.


coverage.json distinguishes visible English from exact source offsets; the two
identical missing-Pak cards have no per-offset observation claim. Build/reader proof
does not establish real Transfer Pak support, cartridge compatibility, successful
transfers, in-access removal/recovery or saving. All earlier unplayed contexts,
new Latin-name persistence, full playthrough and hardware remain outstanding.

## Reproduction and recovery

All **179 tests** pass in source and clean restoration. This data-only batch
needs no builder change or implementation-mirroring tests. Actual-ROM proof
permits only 34 original text allocations relative to minigame-hud-alpha. CRC,
game code, all 1,266 earlier UI entries (including 165 cries and 22 minigame labels),
4,049 drafts, 299 choices, 128 layout words, graphics, Latin keys/defaults,
184 Book allocations and final 64 FF stay exact. Previous catalogs reproduce
the original preceding ROM/BPS. Independent Floating IPS application reproduces
the current target; read-only chksum64 agrees with unchanged CIC-6102 CRC1/CRC2
C04924C8 D4A73357. Apply releases/gb-link-panels-alpha.bps directly to the exact
Japanese original; do not stack patches. RESUME.md supplies the build command.
Target 32 MiB; MD5 C0207496253F6FDC71898ADDA0376696; SHA-256 3407fe13da919f5c1142e9fe99e989a1b9ce945caa01a8149546eb8c7db99914.

The AES-256 recovery archive has **1,637 payload files**. Ordered 96 MiB
chunks stay below GitHub's per-file limit; use all parts listed in the index,
which may require more than two. Part/whole-cipher/plaintext identities and
sidecars verify. Fresh restoration verifies file hashes/modes, library symlink,
source revision, native EEPROM/evidence and all six regenerated exact-ROM profile
files, then repeats the suite, workspace rebuild and actual-ROM proof. Temporary
ZIP/cipher/decrypt/fresh-restore staging uses /dev/shm. After proof, the verified
tree moves into persistent workspace storage and all payload identities reverify.
Current GB Link and preceding minigame-hud ciphertext/restores are retained.
Superseded battle-cries restore cleanup requires source/canonical/manifest checks
and preserving extras first. Historical patches/backups remain in Git/GitHub;
credentials/passphrase stay excluded. Staging is hash-checked before removal.

Workspace space is also recovered from seven exact historical generated copies.
Five original-to-target patch recipes, including private pre-release variants,
are preserved in this archive. The portable generated-build proof independently
rebuilds each recorded SHA from the immutable original and those retained patches.
Cleanup waits for the fresh restoration to repeat this proof. Only listed exact
size/hash matches may be removed; original/current/preceding and unmatched ROMs
remain. Recipes make every removed generated copy reproducible without losing
unique work. The raw older copies are not additional game inputs.
