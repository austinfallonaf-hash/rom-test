# Inventory overlays alpha

This batch translates **72 UI entries** across four separately linked inventory
modules: categories, overflow instructions, discard questions/results, Yes/No,
New/Held headings and six comparison stat rows. Coverage is **4,049 native drafts,
1,048 ordinary UI entries, 299 choices and twelve bitmap captions**. The 80-cell
Latin keyboard, both Guria/Palm default pairs and earlier translations remain.
This is a partial English draft; native overflow/discard branches are unplayed.

## Callers and wording

Each module has its own four-category pointer table and direct references to
all eighteen string allocations. Pointer values independently establish each
ROM/RAM mapping; an encoded shared-join jump confirms the mapping against code.
The evidence contains original source bytes/hashes, reference addresses and
readable disassembly. No event/dispatcher/formatting logic is changed.

| Module data base | ROM/RAM delta | New allocations |
| --- | --- | --- |
| 0x16c31c | 0x7ff5b030 | 18 |
| 0x1b6fd4 | 0x7ff0e8d0 | 18 |
| 0x1cd7f4 | 0x7fef8d90 | 18 |
| 0x1e7120 | 0x7fee7cd0 | 18 |

Gear/Apps/Seed/Food and New/Held match the preceding inventory wording.
A condition optionally prepends Inventory full. and a newline to Drop one item.
The unchanged %s%s formatter appends either discard suffix to a converted name.
Both English suffixes start with a newline, reserving a full sixteen-cell name
above Drop it? or Dropped. The composed intro and name/suffix forms fit two
sixteen-cell lines. Category/version pointers and all formats remain exact.

## Popup byte lengths

The shared Yes/No routine copies both NUL-terminated labels and computes width
from the larger byte strlen: max(lengths)//2*12+12. The original labels occupy
four and six bytes, giving 48 pixels. Use **Yes plus one trailing space** and
**No plus four trailing spaces** to retain those lengths and that exact width.
Visible labels have at most three glyphs. Trimming the padding would change
popup sizing. These are ordinary UI strings, distinct from 299 native choices.
The source popup copy/strlen/maximum/width code remains byte-identical.

## Numeric composition

ATK/DEF/SPD/PWR retain five-cell prefixes; RAM retains four plus its trailing M;
EP retains five. Original %3d fields, units and numeric columns remain. Five
arguments per module load signed16 directly and reserve six decimal cells.
Gear RAM computes 10*x and app RAM computes 10*(x+1), requiring seven cells.
Every source value -32768..32767 is checked at every one of 28 call sites:
**1,835,008** formatted cases preserve value, numeric column and total row width.
Direct rows are at most eleven cells; scaled RAM is at most twelve.

## Native verification and limits

The exact final ROM B0E1E00611D27E22311708B0DF022EB8 cold-boots from an isolated
reference EEPROM copy. File A retains day 2, 500G, player name グリアああ and
Merlin's original stats, Charm and Fire v1. The existing Gear canvas displays
EQUIPPED/SPARE PARTS, Charm and ATK 7 / DEF 8 / SPD 0 / RAM 10M with an empty spare
list. Only gear-canvas.png is the actual Gear canvas; earlier helper captures
show the pause/party navigation. No item or part is changed. None of the 72 new
inventory-module slots is reached: all remain build/layout-validated. Overflow,
comparison, positive/cancelled discard and their Yes/No popup remain unplayed.
Normal exit leaves reference/default/runtime EEPROMs identical. No in-game save,
savestate or earlier-ROM state is used. Saved names remain data. Earlier Latin
name persistence and other full-game QA remain outstanding.


All 72 new contexts remain build/layout-validated. The regression does not
reach overflow selection, positive/cancelled discard, these comparison panels
or their popup labels. No inventory is artificially filled and no item is
discarded. Module-local caller proof does not establish which event paths are
reachable in a full playthrough, nor native drawing in an unreached panel.
Earlier Latin-name save/quit/cold-reload and full-game QA remain outstanding.
Existing saved Japanese player/bot names are data, not untranslated headings.

## Preservation and reproduction

Only 72 original text allocations differ from latin-name-entry-alpha. All 976
previous UI, 4,049 native drafts, 299 choices, 110 guards, four graphics programs/
owners, Latin keyboard/default data, 184 Book allocations, code/checksums and
final 64 FF bytes remain exact. Current tools reproduce the previous ROM/BPS.
All **173 tests** pass in source and clean restoration. Portable actual-ROM
proof verifies allowed changes, source contexts, four mappings/joins, composed
messages, popup byte lengths and every numeric case. Independent Floating IPS
application reproduces the new ROM. Read-only chksum64 agrees with CIC-6102
CRC1/CRC2 **616E6D98 8F7E2106**. No new ROM storage is consumed.

Use the build command in RESUME.md, including --keyboard. Apply
releases/inventory-overlays-alpha.bps directly to the exact original Japanese
ROM. Target size 32 MiB. MD5 B0E1E00611D27E22311708B0DF022EB8; SHA-256 77dd24c1b36871d82822a770bc1cc0b38e2a0f350d7cc46b0c97c70b81389f89.

## Recovery and backlog

Both ordered AES-256 parts, their index and three checksum sidecars are required.
A fresh restore verifies **1,470 payload files**, source revision, modes,
emulator library symlink, native saves/evidence and all six regenerated profile
files, followed by the full suite, rebuild and portable proof. Chunks are 96 MiB,
below GitHub's 100 MiB limit. The automated round trip streams the verified
ordered parts into GPG, avoiding a redundant joined ciphertext file. Generated
cipher/plaintext copies are removed only after their recorded hashes agree.
The passphrase stays outside Git. Sparse patterns uniquely include current and
preceding backup slugs and agree with the state and recovery instructions.

Current inventory-overlays and preceding Latin snapshots/restores are retained.
The superseded 1,347-file inventory restore is checked against its manifest,
source and canonical assets; generated extras are preserved before its test
tree is removed after the new restore passes. Historical source, patches and
ciphertext remain in Git/GitHub. Original/current/preceding and unmatched
canonical ROM assets remain separate from generated restore/staging copies.

The longer exact-copy audit now has four candidates (Stars, GB Link and two
character-selection labels). The 72 new slots include 40 previously counted
candidates plus 32 shorter/fullwidth labels that scan missed. This is not a
complete UI/image inventory or a whole-game percentage. See docs/remaining-work.md.
