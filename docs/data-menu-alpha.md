# Developer data-menu alpha

Eight original developer menu entries and three data-check headings are English.
These labels identify character, parts, app and combination data, configuration,
character editing, scenes and bot stats. Original actions stay intact. Scenes
points to the selector translated in the preceding checkpoint. Technical printf
identifiers and other romanized debug terminology still need separate review.

| ROM offset | Original label | English label |
| --- | --- | --- |
| 0x95aa0 | キャラクタ（ＤＡＴＡ） | Char Data |
| 0x95ab8 | パーツ　　（ＤＡＴＡ） | Parts Data |
| 0x95ad0 | ソフト　　（ＤＡＴＡ） | App Data |
| 0x95ae8 | くみあわせ（ＤＡＴＡ） | Combo Data |
| 0x95b00 | へんこう | Change |
| 0x95b0c | キャラのへんこう | Char Edit |
| 0x95b20 | キャラげき | Scenes |
| 0x95b2c | ロボステータスをみる | Bot Stats |
| 0x95b6c | パーツデータのチェック | Check Parts Data |
| 0x95c44 | くみあわせデータのチェック | Check Combo Data |
| 0x95d4c | ソフトデータのチェック | Check App Data |

Cumulative coverage: 4,049 native drafts, 1,560 UI entries, 299 choices and
unchanged 48 bitmap lines in nineteen resources. This remains a partial draft.

## Source and layout proof

All eleven fields at 0x95AA0..0x95D4C fit original null-terminated allocations.
The eight original text pointers at 0x95B44 are copied 32 bytes to fp+0x38.
The index retains 0..7 bounds. Action table 0x95A30 remains exact, including slot 6
target 0x8F654 (scene selector). Menu font8/scale1, x30 and y30+14*index are
unchanged. The longest menu label is 10 cells versus 11 original glyphs, with a
conservative 8-pixel right edge 110. Both highlighted/plain draw branches keep
the original third argument 40, whose meaning is not inferred here.

Three direct header readers at 0x8A410/0x8AF7C/0x8BAEC retain their pointers,
font8/scale1, x20 and y30+13*index. Maximum heading length 16 cells, right edge 148.
The complete menu/controller 0x89D78..0x8A294, eight text/action pointers,
header readers and control/return joins remain byte-exact. Overlay delta
0x80030460 agrees with original pointers/jumps. Only eleven text allocations
and CIC6102 CRC1/2 differ from the preceding Scene Selector ROM. Every outside
byte, previous translation, bitmap, keyboard, book storage and ROM-tail space
stays exact. No allocation, parser, renderer, loader, layout or action changes.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
reconstructs prior ROM/BPS, checks all fields/tables/readers/function/bounds/
joins and every outside byte, verifies CIC6102 and independently applies the
cumulative BPS through Floating IPS.
Target MD5: CF7E9C70E957750FD8980F713389410F. Target SHA256: ad49aac483bedc0fb706e2abd2be09c39f27335e20d326ddce3f4538e0da8201.
CIC6102: EA932246 2097987A.

Apply releases/data-menu-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Menu: translation/data-menu.json. Graphics/layout remain
file-action-art-graphics and ending-rewards-layout respectively.

## Native scope

Exact ROM CF7E9C70E957750FD8980F713389410F, CIC6102 EA932246 2097987A,
cold-boots from an isolated native EEPROM. File A retains day 2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, the existing Start/Delete popup, ship wake,
pause and Merlin profile are observed. The developer data menu and check
screens are not reached; all eleven new fields remain build/reader-validated,
with no new-label visibility or action playback claimed. No developer access,
action, flag or gameplay state is enabled/forced. Normal exit leaves reference/
default/runtime EEPROMs identical. No item/name change, assignment, training
charge, in-game save, savestate, earlier-ROM state or forced RAM write occurs.
Saved Japanese names remain data. Earlier model/impact/sign/file-action/command/
challenge/ending/credit/Collector/Latin-name, language/hardware/GB/full-game
QA limits remain.

## Recovery and remaining work

AES256 recovery verifies 2,520 payload files plus manifest, source revision,
hashes/modes/safe symlink, native saves, evidence and six regenerated emulator
profile files. Fresh recovery repeats 214 tests, workspace/ROM/BPS proof and five
historical recipes producing seven targets. It is copied persistent and verified
again before redundant RAM cleanup.

HEAD keeps Data Menu and preceding Scene Selector snapshots. HISTORY.json
preserves 324 retired paths under immutable published anchors. No history/tag
or canonical snapshot is deleted/rewritten. Older Bot Editor restore is
source/canonical/hash checked, with 52 extras preserved before generated cleanup
after new recovery; its ROM is independently reproduced through original+
committed BPS before removal. Preserve original/current/preceding ROMs, unmatched
research, historical recipes, source and private assets.

The previous Bot Editor checkpoint's 45-retired-ciphertext cache proof/recipe
remains in local/bot-editor-evidence. It verified 3,432,704,052 cached bytes and
canonical RAM-only lazy retrieval before removal, preserving source/HEAD/refs/
index/current recovery. Inherited Book RAM ledger stays empty with zero eager
historical downloads. Historical snapshots remain lazy-fetchable.

Broad uncompressed discovery queue falls 16 to 7. It omits short/half-width/
romanized and other encodings and is not an untranslated total. Model-viewer
labels near 0x1ED084, Book fallback 0x10DA0C, romanized technical terms, other
images/copies, contextual language and native/full-game/hardware QA remain.
Saved names stay data.
