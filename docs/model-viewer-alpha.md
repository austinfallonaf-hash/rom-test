# Viewer controls and stat-panel alpha

Twelve original fields are now English/ASCII: stage, character and animation
controls, six stat labels and three value-punctuation fields. Anim abbreviates
animation to stay within the original label width. HP/EP/CPU were full-width
ASCII and escaped the broad kana scan; the colon/spacing copies needed review too.
Original controls, numeric arguments and drawing behavior stay intact.

| ROM offset | Original label | English label |
| --- | --- | --- |
| 0x1ed084 | ステージ :%d | Stage:%d |
| 0x1ed094 | キャラクタ:%d | Char:%d |
| 0x1ed0a4 | モーション:%d | Anim:%d |
| 0x1ed0b4 | ＨＰ | HP |
| 0x1ed0bc | ＥＰ | EP |
| 0x1ed0c4 | こうげき | ATK |
| 0x1ed0d0 | ぼうぎょ | DEF |
| 0x1ed0dc | すばやさ | SPD |
| 0x1ed0e8 | ＣＰＵ | CPU |
| 0x1ed0f0 | ：　%3d | : %3d |
| 0x1ed0f8 | ：　　%2d | :  %2d |
| 0x1ed10c | ：　--- | : --- |

Cumulative coverage: 4,049 native drafts, 1,572 UI entries, 299 choices and the
unchanged 48 bitmap lines in nineteen resources. This remains a partial draft.

## Source and layout proof

All twelve allocations at 0x1ED084..0x1ED10C retain their original null-terminated
sizes and pointer readers. The complete viewer selector at 0x1E7EDC..0x1E8564
retains its stage 0..11, character 0..49 and animation 0..12 bounds, original %d
arguments, controls, font8/scale1 and return. Relative position is xbase+18 with
rows ybase+6/19/32. Stage:11 is the maximum eight-cell English output; all outputs
are no wider than the originals. Its buffer fp+0x40..fp+0xC0 holds 128 bytes;
maximum English output needs 9 including NUL. Absolute native placement is unobserved.

The complete stat-panel reader at 0x1EA88C..0x1EB528 retains all populated/blank
branches, printf arguments, draws and return. HP/EP/ATK/DEF/SPD/CPU draw at
xbase+14, rows ybase+86+12*index; compact labels end at or before xbase+38,
ahead of numeric column xbase+54. Values retain %3d/%2d tokens and original
rendered punctuation/spacing widths. Even conservative signed-int32 extrema
fit 15 bytes including NUL in the unchanged 64-byte buffer fp+0x38..fp+0x78.
The separate empty-name ----- literal is untouched. No numeric values are changed.

Overlay delta 0x7FED2C00 agrees with original text pointers and loop jumps.
Every source instruction, reader argument, control/return join and byte outside
the twelve string allocations stays exact. Edits lie outside CIC6102 coverage;
the header, CRC1/CRC2, bootcode, other translations, bitmaps, keyboard, book
storage and tail remain exact. No renderer/parser/loader/layout/access/action
changes. Source proximity does not establish all call-site or native use.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
reconstructs prior Data Menu ROM/BPS, checks fields/pointers/functions/joins/
bounds/buffers/formatting/no width growth and every outside byte, validates
CIC6102 and independently applies the cumulative BPS through Floating IPS.
Target MD5: E681921B4E35D44A6A81D09C80D79884. Target SHA256: 993c33a80db7e6c1548283e6b23a7a5b82297fb90526a06bb2dfd239444692ab.
CIC6102: EA932246 2097987A.

Apply releases/model-viewer-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Menu: translation/model-viewer-menu.json. Graphics/layout
remain file-action-art-graphics and ending-rewards-layout respectively.

## Native scope

Exact ROM E681921B4E35D44A6A81D09C80D79884, CIC6102 EA932246 2097987A,
cold-boots from an isolated native EEPROM. File A retains day 2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, the existing Start/Delete popup, ship wake,
pause and Merlin profile are observed. The new viewer controls and associated
stat-panel fields are not identified in these screens. All twelve new fields
remain build/reader-validated; no new-field visibility, exact source-copy use,
absolute placement or all call-site coverage is claimed. No viewer/developer
access, action, flag or gameplay state is enabled/forced. Normal exit leaves
reference/default/runtime EEPROMs identical. No item/name change, assignment,
training charge, in-game save, savestate, earlier-ROM state or forced RAM write
occurs. Saved Japanese names remain data. Earlier model/impact/sign/file-action/
command/challenge/ending/credit/Collector/Latin-name, language/hardware/GB/
full-game QA limits remain.

## Recovery and remaining work

AES256 recovery verifies 2,556 payload files plus manifest, source revision,
hashes/modes/safe symlink, native saves, evidence and six regenerated emulator
profile files. Fresh recovery repeats 214 tests, workspace/ROM/BPS proof and five
preserved historical recipes producing seven targets. The persistent copy is
rechecked before redundant RAM cleanup.

HEAD keeps Model Viewer and preceding Data Menu snapshots. HISTORY.json preserves
331 retired paths under immutable published anchors. History, tags and canonical
snapshots remain intact. Older Scene Selector recovery is source/canonical/hash
checked, with 52 extras preserved before generated cleanup after new recovery;
its ROM is reproduced through original+committed BPS before removal. Preserve
original/current/preceding ROMs, unmatched research, source and private assets.

Bot Editor's 45-retired-ciphertext cache proof/recipe remains in its own evidence
directory. It verified 3,432,704,052 cached bytes and canonical RAM-only lazy
retrieval before removal, preserving source/HEAD/refs/index/current recovery.
Inherited Book RAM ledger stays empty with zero eager historical downloads.

The broad kana queue falls 7 to 1 (Book fallback バケまる at 0x10DA0C). This is not a
whole-game untranslated total. Short/full-width/romanized/other encodings,
additional copies/images, contextual language, actual ending and full-game/
native/hardware QA remain. Existing saved names stay data.
