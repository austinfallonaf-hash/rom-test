# Developer scene-selector labels alpha

Fifteen original scene-selector labels are English. They cover five opening
segments, character arrivals, stage scenes, Dr. Zero conversations and runner
growth. Existing event IDs, scene actions and developer access remain intact.
Mikachi/Cam/Dr. Zero spellings follow the provisional glossary. Runner Growth
uses the existing gardening term; these debug labels do not add plot context.

| Event ID | Original label | English label |
| --- | --- | --- |
| 1000 | オープニング１ | Opening 1 |
| 1100 | オープニング２ | Opening 2 |
| 1200 | オープニング３ | Opening 3 |
| 1300 | オープニング４ | Opening 4 |
| 1400 | オープニング５ | Opening 5 |
| 1700 | ミカチとうじょう | Mikachi Arrives |
| 4000 | キャムとうじょう | Cam Arrives |
| 5100 | カメのえんしゅつ | Turtle Scene |
| 7100 | ７めんのえんしゅつ１ | Stage 7 Scene 1 |
| 7200 | ７めんのえんしゅつ２ | Stage 7 Scene 2 |
| 7300 | ７めんのえんしゅつ３ | Stage 7 Scene 3 |
| 8000 | ゆうれい | Ghost |
| 9000 | Ｄｒ０のかいわ１ | Dr. Zero Talk 1 |
| 9100 | Ｄｒ０のかいわ２ | Dr. Zero Talk 2 |
| 8100 | ランナーせいちょう | Runner Growth |

Cumulative coverage is 4,049 native drafts, 1,549 UI entries, 299 choices and the
unchanged 48 bitmap lines in nineteen resources. This remains a partial draft.

## Source and layout proof

The fifteen fields at 0x96178..0x96280 remain within their original null-terminated
allocations. Pointer table 0x96294 contains fifteen original absolute pointers;
a 60-byte copy places it at fp+0xB0. Fifteen half-word event IDs at 0x962D0 are
copied to fp+0xF0. The index retains its original 0..14 wrapping bounds.
The unchanged formatter %d:%s receives the selected event ID and English label.
It draws one selected pair at x50/y60/font8/scale1. All event IDs are four digits;
the longest English output is 20 characters/21 bytes including the terminator,
ending at x210 inside the 320-pixel screen. The original output buffer spans
128 bytes from fp+0x30 up to the pointer-table local at fp+0xB0.

The complete selector function at 0x8F654..0x8F8F4, text-pointer and event-ID
tables, formatter/padding and control/epilogue joins remain exact. Overlay delta
0x80030460 agrees with original pointers/jump targets. Only fifteen original text
allocations plus CIC6102 CRC1/CRC2 change from the preceding Bot Editor ROM.
Every outside byte, previous translation, bitmaps, keyboard, book storage and
ROM-tail space stays exact. No allocation, parser, renderer, loader or layout
instruction changes. No developer access or scene playback action is enabled.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
reconstructs the prior ROM/BPS, checks fields/tables/formatter/function/bounds/
joins and every outside byte, validates CIC6102 and independently applies the
cumulative BPS through Floating IPS.
Target MD5: 0032E8A1E8BBF07C213813CFAFEF0606. Target SHA256: a04a3efa659d65c6a484dd09d14f7118ebd1957a5df9418ba575662e2fd3e140.
CIC6102: 6101414E B5E31C69.

Apply releases/scene-selector-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Menu: translation/scene-selector-menu.json. Graphics/layout
remain file-action-art-graphics and ending-rewards-layout respectively.

## Native scope

Exact ROM 0032E8A1E8BBF07C213813CFAFEF0606, CIC6102 6101414E B5E31C69,
cold-boots from an isolated native EEPROM. File A retains day 2/500G, saved
player name グリアああ and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200,
Charm and Fire v1. File selection, the existing Start/Delete popup, ship wake,
pause and Merlin profile are observed. The developer scene selector is not
reached; all fifteen new labels remain build/reader-validated, with no new-label
visibility or scene playback claimed. No developer access, selected scene/event,
flag or gameplay state is enabled/forced. Normal exit leaves reference/default/
runtime EEPROMs identical. No item/name change, assignment, training charge,
in-game save, savestate, earlier-ROM state or forced RAM write occurs. Saved
Japanese names remain data. Earlier model/impact/sign/file-action/command/
challenge/ending/credit/Collector/Latin-name, language/hardware/GB/full-game
QA limits remain.

## Recovery and remaining work

AES256 recovery verifies 2484 payload files plus manifest, source revision,
hashes/modes/safe symlink, native saves, evidence and six regenerated emulator
profile files. Fresh recovery repeats 214 tests, workspace/ROM/BPS proof and five
historical recipes producing seven targets. It is copied persistent and verified
again before redundant RAM cleanup.

HEAD keeps Scene Selector and preceding Bot Editor snapshots. HISTORY.json
preserves 317 retired paths under immutable published anchors. No source history,
tag or canonical snapshot is deleted/rewritten. Older Developer Status restoration
is source/canonical/hash checked, with 52 extras preserved before generated
cleanup after new recovery; its ROM is independently reproduced through
original+committed BPS before removal. Preserve original/current/preceding ROMs,
unmatched research, historical recipes, source and private assets.

The previous Bot Editor checkpoint's 45-retired-ciphertext cache proof/recipe is
preserved in local/bot-editor-evidence. It verified 3,432,704,052 cached bytes and
canonical RAM-only lazy retrieval before removal, preserving source/HEAD/refs/
index/current recovery. The inherited Book RAM ledger stays empty; zero eager
historical downloads are configured. Historical snapshots remain lazy-fetchable.

The broad uncompressed discovery queue falls from 31 to 16. It still omits short,
half-width/romanized and other encodings, and is not an untranslated total.
Developer data/menu labels near 0x95AA0..0x95D4C, romanized technical terms,
model-viewer fields near 0x1ED084, Book fallback 0x10DA0C, other images/copies,
contextual language and native/full-game/hardware QA remain. Saved names stay data.
