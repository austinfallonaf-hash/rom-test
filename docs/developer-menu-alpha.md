# Developer launch/tool menu alpha

Eighteen labels in the original developer launch/tool menu are now English.
This translates existing text; no developer access, tools, actions or state changes
are enabled. Normal gameplay visibility is not inferred from code use.

- オープニング → Opening
- ふねのなか → On Ship
- 1さいしょ → 1 Start
- 1つづき  → 1 Continue
- 2さいしょ → 2 Start
- 2つづき  → 2 Continue
- バトル → Battle
- ずかんモード → Bot Book
- Progじっこう → Run Prog
- ふね → Ship
- うみ → Sea
- セリフ → Lines
- サウンドテスト → Sound Test
- GBコンバート → GB Convert
- おみせ → Shop
- GBエサ → GB Food
- フラグ → Flags
- わざ → MV

MV is the compact move label before numeric fields beginning at x48. Cumulative
coverage is 4,049 native drafts, 1,507 UI entries, 299 choices and the unchanged
48 bitmap lines in nineteen resources. This remains a partial English draft.

## Source and layout proof

The new fields lie at 0x144C7C..0x144D94. Four start/resume strings use the original
pointer table at 0x144CC8, copied to the stack and selected by the existing mode
index before drawing at x96/y24/font8. Fourteen other labels have direct pointers
with original font8/x/y and scale1. Conservative eight-pixel-per-character bounds
keep labels before adjacent fields or the screen edge. MV ends at x40, before
unchanged numeric fields at x48/x84 and later positions. The sound label ends at
x104 before its number at x120; On Ship ends at x80 before the start mode at x96.
Three explicit fields retain their original boundaries with source zero-padding
guards: both Continue modes (12 bytes) and GB Food (8 bytes). No field grows.

Overlay delta 0x7FF773F0 maps the code and table to runtime pointers. The original
text entry at runtime 0x8004219C is ROM 0x42D9C, with resident delta 0x7FFFF400.
Selected-state/control joins remain intact. All text pointers, action/control code,
font settings, positions, numeric formatting, table words and all other ROM bytes
remain exact. No parser, renderer, loader or layout instruction changes are made.
All prior text/graphics/Latin-name and ROM-tail allocations stay exact.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
reconstructs the preceding File Action ROM/BPS, permits only eighteen guarded
text fields, checks every outside byte and the original reader/table/joins/bounds,
and independently applies the cumulative BPS with Floating IPS.
CIC6102 remains C04924C8 D4A73357. Target MD5: D8D54040C23E70B2B37C162F71C242AD.
Target SHA256: a0b13ec421f3a93a4279e09ee7df8a1453d609f9876afc7e3f07d2ca51f2f880.

Apply releases/developer-menu-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Menu: translation/developer-menu.json. Graphics remain
translation/file-action-art-graphics.json; layout remains ending-rewards-layout.

## Discovery and native scope

All 148 raw kind4 resources were source-hashed and rendered with a tiled IA16
interpretation for contact review. They appear to be effects, particles and
technical motifs, with no clear Japanese captions identified. This does not
establish the loader's format or a complete image/untranslated inventory.
The broad unchanged uncompressed UI candidate queue falls from 61 to 47; four
new short labels were outside that earlier scan. Remaining candidates still need
reader/context classification and include developer/status banks and a Book
fallback. These totals are discovery records, not remaining-translation counts.

Exact ROM D8D54040C23E70B2B37C162F71C242AD cold-boots from an isolated native
EEPROM. File A retains day 2/500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. File selection,
the existing Start/Delete popup, ship wake, pause and Merlin profile are observed.
The developer launch/tool menu is not reached. Its eighteen new fields remain
build/reader-validated; no native developer access or visible new label is claimed.
No developer function, flag edit, tool action or gameplay state is enabled/forced.
Normal exit leaves reference/default/runtime EEPROMs identical. No item/name
change, assignment, training charge, in-game save, savestate, earlier-ROM state
or forced RAM write is used. Saved Japanese names remain data. Earlier model/
impact/sign/file-action/command/challenge/ending/credit/Collector/Latin-name,
language/hardware/GB/full-game QA limits remain.

## Recovery

AES256 recovery verifies 2373 payload files plus manifest, source revision,
hashes/modes/safe symlink, native saves, evidence and six regenerated emulator
profile files. Fresh recovery repeats all 214 tests, workspace/ROM/BPS proof and
five historical patch recipes producing seven targets. It is copied persistent
and reverified before redundant RAM cleanup.

HEAD keeps current Developer and preceding File Action snapshots. HISTORY.json
preserves 296 retired paths under immutable published anchors: 275 Ready, seven
Book, seven Impact and seven File Action tag entries. These identify the tags
holding archived paths; no history/tag or canonical snapshot is deleted/rewritten.
The inherited Book RAM ledger remains empty, with zero eager historical downloads.
The older Impact generated restore is source/canonical/hash checked, with 52
extras preserved before cleanup after new recovery. Its ROM is independently
reproduced from original+committed BPS before removal. Preserve original/current/
preceding ROMs, unmatched research, historical recipes and private assets.

Other developer/status/fallback/short/novel text, image/encoding discovery,
contextual editing and native model/impact/sign/file-action/command/challenge/
ending/credit/Collector/Latin-name/hardware/GB/full-game QA remain. Saved names
remain data.
