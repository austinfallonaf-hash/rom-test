# Developer configuration/status alpha

Nineteen fields in the original developer configuration/status panel are English.
They cover versions, companion flags, bot counts, resources, recall and battle
state. No developer access, edit function or gameplay behavior is enabled.
Literal Gria/Palm/Mikachi spellings follow the provisional glossary; existing
saved names remain data.

- ステータスのへんこう → Edit Status
- バージョン　　　　: グリア（きんぱつ） → Version: Gria (blond)
- バージョン　　　　: パーム（わるガキ） → Version: Palm (brat)
- おとうと？　　　　: いる → Brother?: Yes
- おとうと？　　　　: いない → Brother?: No
- ミカチ？　　　　　: いる → Mikachi?: Yes
- ミカチ？　　　　　: いない → Mikachi?: No
- ロボポンのかず　　: %d → Bot count   : %d
- そうこないのかず　: %d → Stored bots : %d
- パールトンのＭＡＸ: %d → Pearlton MAX: %d
- パールトンのＮＯＷ: %d → Pearlton NOW: %d
- メダル　　　　　　: %d → Medals      : %d
- オカネ　　　　　　: %d → Money       : %d
- にっすう　　　　　: %d → Days        : %d
- ＬＡＳＴそうじ　　: %d → Last clean  : %d
- かいしゅう　　　　: した → Recall: Done
- かいしゅう　　　　: していない → Recall: Not Done
- バトル　　　　　　: まけた… → Battle: Lost
- バトル　　　　　　: まけていない → Battle: No Loss

Cumulative coverage is 4,049 native drafts, 1,526 UI entries, 299 choices and the
unchanged 48 bitmap lines in nineteen resources. This is a partial English draft.

## Source and layout proof

The new fields occupy their original null-terminated allocations at
0x962F8..0x964EC. All nineteen original pointer loads/sprintf calls are guarded.
The eight numeric formats preserve %d exactly. Eleven reserved cells cover the
full signed 32-bit range, including a minus sign. At original body x50/font8,
the widest reserved result ends at x242, inside the 320-pixel screen. It occupies
25 bytes including the terminator, within the original 128-byte local buffer
from fp+0x30 up to the next local at fp+0xB0. Header stays x20/y20; body rows use
base y45 plus 14 per index, with original highlighting, scales and draw calls.
Paired version/companion/recall/battle choices retain their original joins.
The Pearlton MAX/NOW labels preserve the original terms without inferring a
resource or trading-rule meaning from their debug names.

The source module's delta is 0x80030460; its pointers and jump joins agree.
Only nineteen original text allocations and CIC6102 CRC1/CRC2 change from the
preceding Developer Menu build. Every other ROM byte, including flags, values,
control/edit code, font/coordinates, prior translations, bitmaps, keyboard,
book storage and final ROM-tail bytes, remains exact. No allocation grows and
no layout instruction, parser, renderer or loader is changed.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
reconstructs the prior Developer Menu ROM/BPS, guards every field and outside
byte plus readers/joins/buffer/bounds/formats, checks CIC6102 and independently
applies the cumulative BPS through Floating IPS.
Target MD5: 34B0B97DA61196C3ED26F0E5C785431C. Target SHA256: 933bd460dc22a3b0e2d1993f14b00d174bdfe70a89336f4d69e1233792350664.
CIC6102: 23F11A3F CE321E98.

Apply releases/developer-status-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Menu: translation/developer-status-menu.json. Graphics and
layout remain file-action-art-graphics and ending-rewards-layout respectively.

## Native scope and remaining discovery

Exact ROM 34B0B97DA61196C3ED26F0E5C785431C, CIC6102 23F11A3F CE321E98,
cold-boots from an isolated native EEPROM. File A retains day 2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, the existing Start/Delete popup, ship wake,
pause and Merlin profile are observed. The developer configuration/status panel
is not reached. All nineteen new fields remain build/reader-validated; none is
claimed visible natively. No developer function, flag/value edit or tool access
is enabled/forced. Normal exit leaves reference/default/runtime EEPROMs identical.
No item/name change, assignment, training charge, in-game save, savestate,
earlier-ROM state or forced RAM write is used. Saved Japanese names remain data.
Earlier model/impact/sign/file-action/command/challenge/ending/credit/Collector/
Latin-name, language/hardware/GB/full-game QA limits remain.

The broad unchanged uncompressed candidate queue falls from 47 to 32. Four new
labels were outside that scan because of short kana/full-width spacing. The
scan also omitted half-width kana: four still-untranslated status fields at
0x96124/134/144/154 are recorded separately. Other developer data/scene text,
romanized debug terminology, model-viewer fields near 0x1ED084 and Book fallback
0x10DA0C still require reader/context classification. Candidate totals are
incomplete discovery records, not untranslated totals. Contextual language,
images/copies/encodings and full-game/native/hardware QA remain.

## Recovery

AES256 recovery verifies 2409 payload files plus manifest, source revision,
hashes/modes/safe symlink, native saves, evidence and six regenerated emulator
profile files. Fresh recovery repeats all 214 tests, workspace/ROM/BPS proof and
five preserved historical recipes producing seven targets. It is copied
persistent and verified again before redundant RAM cleanup.

HEAD keeps current Developer Status and preceding Developer Menu snapshots.
HISTORY.json preserves 303 retired paths under immutable published anchors:
275 Ready, seven Book, seven Impact, seven File Action and seven Developer Menu
tag entries. These identify the tags holding archived paths. No source history,
tag or canonical snapshot is deleted/rewritten. The inherited Book RAM ledger
stays empty, with zero eager historical downloads. The older File Action
generated restore is source/canonical/hash checked with 52 extras preserved
before cleanup after new recovery. Its ROM is independently reproduced from
original+committed BPS before removal. Preserve original/current/preceding ROMs,
unmatched research, historical recipes and private assets.
