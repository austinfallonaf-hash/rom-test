# File-action artwork alpha

A separate raw file-action bitmap now reads **START GAME**, **COPY DATA** and
**DATA LOTTO** for ゲームかいし, データコピー and データくじびき.
The three lines preserve their original orange, blue and green colors and dark
shadows. This is resource 0x131; its exact live menu use remains unclassified.
The existing native Start/Delete text follows another path and is unchanged.

Cumulative coverage is 4,049 native drafts, 1,489 UI entries, 299 choices and
48 bitmap lines across nineteen resources. This remains a partial English draft.

## Source and build proof

Resource 0x131 is a 64x64 CI4 atlas from the original raw-resource directory. Its
descriptor uses width 64/strip height 32, 32 palette bytes and 2048 pixel bytes.
Three 64x16 rectangles change; the lower sixteen blank rows stay exact. Palette,
descriptor, directory and every other ROM byte, including all previous work,
remain identical to the preceding Impact build. No engine, reader or loader
modification is needed. The existing CI4 alias, stream, palette, dimensions,
caption-budget and rectangle guards apply unchanged.

No direct addiu-a0 resource initializer is found. Three addiu-a1 values equal
0x131; an immediate match alone does not establish a texture reader. No crop,
module, menu branch or native identity is inferred from those coincidences.
The atlas inventory is discovery, not a remaining-translation total.

All 214 existing tests pass in source and fresh recovery. Actual-ROM proof
rebuilds the prior Impact ROM and BPS exactly, permits only the original 2048-byte
pixel span, preserves every outside pixel/palette/directory and other ROM byte,
and independently applies the new cumulative BPS using Floating IPS.
CIC6102 remains C04924C8 D4A73357. Target MD5: B58BB62F48C8EB4FE26B763DE93089D6.
Target SHA256: 7f1985f72351353eb91b50c1e417c6c30a2cf94123524fd89c6f9e166430cf39.

Apply releases/file-action-art-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Catalog: translation/file-action-art-graphics.json.

## Native scope

Exact ROM B58BB62F48C8EB4FE26B763DE93089D6 cold-boots from an isolated native
EEPROM. File A retains day 2/500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. The file screen,
existing Start/Delete popup, ship wake, pause menu and Merlin profile are observed.
Resource 0x131 is absent from a 100-slot sprite-cache snapshot during File A
load/status navigation. None of its three new lines is claimed observed; all
remain build-validated, and the bitmap's exact live menu use is unclassified.
Normal exit leaves reference/default/runtime EEPROMs identical. No item/name
change, assignment, training charge, in-game save, savestate, earlier-ROM state
or forced RAM write is used. Saved Japanese names remain data. Earlier model,
impact/sign/command/challenge/ending/credit/Collector/Latin-name, language,
hardware/GB and full-game QA limits remain.

## Recovery

Fresh AES256 recovery verifies 2330 payload files plus manifest, exact
source revision, hashes/modes/safe symlink, native saves, evidence and six
regenerated emulator-profile files. It repeats all 214 tests, workspace/ROM/BPS
proof and five historical patch recipes producing seven targets. The restore is
copied persistent and reverified before redundant RAM cleanup.

HEAD retains current File Action and preceding Impact snapshots. HISTORY.json
preserves 289 retired paths under immutable published anchors: 275 Ready, seven
Book and seven Impact. Those names identify the tags holding the archived paths;
no history/tag/canonical snapshot is deleted or rewritten. The inherited Book
RAM ledger is empty; restore_git_cache recreates the standard alternate without
eager historical downloads. Other ciphertext lazy-fetches only on explicit use.
The older Book generated restore is source/canonical/hash checked with 52 extras
preserved before cleanup after new recovery. Its ROM is independently reproduced
from the committed BPS before removal. Preserve original/current/preceding ROMs,
unmatched variants, historical recipes and research.

Continue raw kind 4/other image discovery, short/novel UI and developer-text
classification, contextual editing and native model/command/challenge/impact/sign/
ending/credit/Collector/Latin-name/hardware/GB/full-game QA. Saved names are data.
