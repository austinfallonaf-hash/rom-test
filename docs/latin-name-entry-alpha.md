# Latin name entry alpha

Name entry now defaults to an 80-cell Latin grid: uppercase/lowercase letters,
digits and punctuation. The Kana button switches to the unchanged Katakana
grid; ABC returns to Latin. This replaces Hiragana entry. Existing Hiragana/
Katakana names still render because the original font map is unchanged.

Both resident and file-module default-name pairs use Guria/Palm, provisional
romanizations. File A and B initialization clear a 12-byte buffer and copy the
NUL-terminated file-module defaults. A native preliminary test exposed this
second path; the final patch handles both pairs. Existing saves are not renamed.

## Layout and implementation

The engine retains five two-byte glyph slots. Every Latin key uses the original
font's fullwidth ShiftJIS pair, rather than inserting single-byte ASCII into
that field. The former Hiragana bank's 80 pointers and 75 mutable four-byte cells
are reused. The shared space cell remains exact because Katakana borrows it.
Both Katakana pointers/cells, font map and name-entry navigation code stay exact.

The 24-byte resident and 28-byte file-module padded allocations hold both names.
Guria uses ten bytes plus terminator/padding; Palm starts twelve bytes after it.
Three guarded instruction words relocate Palm pointers by four bytes: two core
initializer references and one File B copy argument. Reader/copy code guards,
source bytes, palette boundary, charset/row shape and overlaps are checked by
tools/name_entry.py. No ROM-tail storage or new game input code is introduced.

Catalogs: translation/latin-name-menu.json (976 entries; Hira becomes ABC),
translation/name-entry-layout.json (110 guards), translation/name-entry-keyboard.json,
with the existing native story, choices and parts graphics catalogs.

## Verification

Two isolated cold boots use final ROM B5F92D35BA4F1453AC6D127060877C10,
with no older-ROM states or savestates. New File B opens the Latin grid with
Palm, accepts a fifth Latin letter, automatically selects OK, and displays
PalmA in the native password confirmation and registration flow. The existing
File A still loads day 2, 500G, player name グリアああ and Merlin's original stats,
Charm and Fire v1. Its Doctor/Rename editor switches Kana to the unchanged
Katakana grid and shows ABC to switch back. Native checks enter/remove a space
and &, clear the old nickname with B, enter Ab3zQ, and use Del to remove Q.
The five-slot field automatically selects OK when filled. The bot rename is
not committed. No sixth-character rejection is claimed: the next A at full
length activates OK. Both runs quit normally; reference/default and both
runtime EEPROMs remain identical. No in-game save is performed. A newly entered
Latin name's save/quit/cold-reload round trip remains untested. File A's Guria
default and the resident reset paths are build-validated, not observed here.


All 173 tests pass, including all 80 decoded key pointers, two-byte defaults,
terminators, both required relocation paths, changed source/context rejection,
Katakana alias protection and builder overlap rejection. The actual-ROM proof
allows only nine guarded spans relative to inventory-notices-alpha, reproduces
that preceding ROM/BPS with current tools, and independently applies the new
BPS through Floating IPS. It preserves 975 other UI entries, 4,049 native drafts,
299 choices, four bitmap resources, 107 earlier guards, 184 Book allocations and
the final 64 FF bytes. Read-only chksum64 agrees on CIC-6102 CRC1/CRC2:
616E6D98 8F7E2106.

Final ROM MD5: B5F92D35BA4F1453AC6D127060877C10. SHA-256: 9c94caae0ef1281f3e2690b0b42e69a0b92772ac39b961e9bc70e24e54d64b1e. Size 32 MiB.
Apply releases/latin-name-entry-alpha.bps directly to the exact original ROM.
Use the full build command in RESUME.md, including --keyboard.

## Recovery and remaining work

The split AES-256 backup restores 1,432 payload files into a new directory.
All hashes, source revision, executable modes, emulator library symlink, six
regenerated profile files, evidence and native saves are checked, followed by
the 173-test suite and exact-ROM rebuild/proof. The recovery passphrase stays
outside Git. Current Latin and preceding inventory snapshots/restores are kept.
The older 1,310-file training restore and committed ciphertext are verified against
manifest/source/canonical assets. Its 39 generated extras are preserved before
removing the superseded generated tree after the new restoration passes.
Historical source, BPS patches and ciphertext remain in Git/GitHub.

See docs/remaining-work.md and translation/remaining-work-audit.json for the
remaining UI-copy/image inventory and editing/playthrough work. Main-table
English draft coverage is complete, but the game is still a partial translation.
