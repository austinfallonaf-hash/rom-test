# Developer bot-editor labels alpha

The original bot editor now has an English heading and Attack, Defense, Speed,
Stress, Hunger, Orbs and Chores labels. This covers four half-width kana fields
missed by the earlier scan and three romanized stat names. Existing ASCII debug
identifiers, names, values, edit controls and developer access remain unchanged.

- キャラクタのステータスへんこう → Edit Bot Status
-  chikara: %d →  Attack : %d
-  mamori : %d →  Defense: %d
-  hayasa : %d →  Speed  : %d
-  ｽﾄﾚｽ   : %d →  Stress : %d
-  ｸｳﾌｸ   : %d →  Hunger : %d
-  ｴﾈﾀﾞﾏ  : %d →  Orbs   : %d
-  ｵﾃﾂﾀﾞｲ : %d →  Chores : %d

Cumulative coverage is 4,049 native drafts, 1,534 UI entries, 299 choices and the
unchanged 48 bitmap lines in nineteen resources. This is a partial English draft.

## Source and layout proof

The heading at 0x96074 and seven stat formats at 0x960F4..0x96154 stay within
their original allocations: 122 bytes in total. All seven %d arguments remain
exact and reserve eleven display cells for signed 32-bit output. Their widest
conservative result occupies 22 bytes including terminator and ends at x218,
inside the original 128-byte local buffer and 320-pixel screen. The original
header stays at x20/y20; body uses x50/font8 and y60+14*row, retaining highlighting
and scale1. The same bot-record fields are read at offsets 0x20/22/24/40/3F/38/4A.
The module delta remains 0x80030460. All pointer loads/sprintf calls, formatted
body drawing, source/edit code, font settings and coordinates are guarded.

Only eight original text fields and CIC6102 CRC1/CRC2 change from Developer Status.
Every outside ROM byte, including earlier translations, graphics, names, keyboard,
book storage and final ROM-tail space stays exact. No field grows and no layout
instruction, parser, renderer or loader changes. All 214 existing tests pass in
source and fresh recovery. Actual-ROM proof reconstructs the prior ROM/BPS,
checks fields/arguments/buffer/bounds/reader code and independently applies the
new cumulative BPS through Floating IPS.

Target MD5: 30AAFE3BEC9C90489D9DAFBC8CE6A46F. Target SHA256: 05ec098a82df4dcbd314b4d28909896599b1f889dc7ea63715fc2c6918ff74eb.
CIC6102: FA16A62E A35BDFAF.
Apply releases/bot-editor-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Menu: translation/bot-editor-menu.json. Graphics/layout
remain file-action-art-graphics and ending-rewards-layout respectively.

## Native scope

Exact ROM 30AAFE3BEC9C90489D9DAFBC8CE6A46F, CIC6102 FA16A62E A35BDFAF,
cold-boots from an isolated native EEPROM. File A retains day 2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, the existing Start/Delete popup, ship wake,
pause and Merlin profile are observed. The developer bot editor is not reached;
its new heading and seven stat fields remain build/reader-validated, with no
native new-field visibility claimed. No bot-stat edit, developer function or
access is enabled/forced. Normal exit leaves reference/default/runtime EEPROMs
identical. No item/name change, assignment, training charge, in-game save,
savestate, earlier-ROM state or forced RAM write occurs. Saved Japanese names
remain data. Earlier model/impact/sign/file-action/command/challenge/ending/credit/
Collector/Latin-name, language/hardware/GB/full-game QA limits remain.

## Workspace cache repair

The workspace contained 45 loose Git ciphertext copies of retired snapshots,
occupying 3,432,704,052 bytes. Each was verified against its published annotated
tag/commit/blob and archived part size/SHA256 before removal from the local cache.
Source objects, current HEAD blobs, refs, index, private assets and both current
recovery snapshots remain intact. An explicitly requested retired blob was fetched
from canonical GitHub only into a separate RAM object directory and matched its
recorded size/SHA256. Verified staging and the probe were then removed from RAM.
All historical archives remain under their published refs; nothing canonical is
deleted or rewritten. The inherited RAM ledger stays empty with zero eager
historical downloads. Proof: local/bot-editor-evidence/retired-loose-cache.json;
recipe: evict_retired_loose.py. The repair runs before this source checkpoint,
with the starting revision recorded; newly retired/current paths stay distinct.

## Recovery and remaining work

AES256 recovery verifies 2448 payload files plus manifest, source revision,
hashes/modes/safe symlink, native saves, evidence and six regenerated emulator
profile files. Fresh recovery repeats 214 tests, workspace/ROM/BPS proof and five
preserved recipes producing seven historical targets. It is copied persistent
and reverified before redundant RAM cleanup.

HEAD keeps Bot Editor and preceding Developer Status snapshots. HISTORY.json
preserves 310 retired paths under immutable published anchors. No source history,
tag or canonical snapshot is deleted/rewritten. Older Developer Menu restoration
is source/canonical/hash checked, with 52 extras preserved before generated
cleanup after new recovery; its ROM is independently reproduced through
original+committed BPS before removal. Preserve original/current/preceding ROMs,
unmatched research, historical recipes, source and private assets.

The broad uncompressed queue falls from 32 to 31. Four half-width fields are now
translated; the three romanized stats also lay outside that kana scan. Other
developer data/scene labels, romanized technical terms, model-viewer text near
0x1ED084 and Book fallback 0x10DA0C still need tracing. Short/other encodings,
images/copies, contextual editing and native/full-game/hardware QA remain.
Candidate totals are incomplete discovery records, not untranslated totals.
Saved Japanese names remain data.
