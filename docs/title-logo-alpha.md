# Title logo alpha

The title now reads **ROBOPON**, with **CARAMEL / OF THE / SEVEN SEAS** below it.
This working English title uses simple bitmap lettering; it replaces the original
Japanese mechanical logo and subtitle ribbon artwork. It is a draft redesign,
not an official English logo. The separate 64 badge remains byte-identical.

Cumulative coverage is 4,049 native drafts, 1,489 UI entries, 299 choices and
31 bitmap caption lines in thirteen resources. The new title has two semantic
fields rendered as four lines. Existing Latin keyboard/defaults, saved names,
all earlier translations and Book allocations stay exact.

## Storage and build

Raw RGBA16 resources 0x3E7 (256x128, 65,536 bytes at 0x10846E0) and 0x3E8
(192x96, 36,864 bytes at 0x10946E0) keep their original descriptors and allocation
sizes. Native 64x32 tile packing is reproduced in both directions. No palette,
resource directory, sprite loader, renderer, MIPS code or new storage changes.
Source descriptors and full pixel hashes, recovered linear input, exact dimensions,
bounded zlib streams and all overlapping/aliased allocations are checked.

The font supports the fivefold title size in addition to the earlier sizes;
existing outputs remain exact. The first two-line subtitle reached under the 64
badge in the exploratory boot; the final three-line text fits to its left.
Transparent replacement canvases intentionally remove the old logo/ribbon.

Apply releases/title-logo-alpha.bps directly to the exact Japanese original:
source SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Target MD5 61EA20B5F8CDAA2AC3A70825C484B78E; SHA256 b8b686209fe7f4e8cb5fcc8d60222490bf6c7c1387206386f5a0384be7c026e0.
CIC6102 remains C04924C8 D4A73357. Catalog: translation/title-logo-graphics.json.

## Validation

All 205 tests pass in source and fresh recovery. Five new cases check known tile
corners across both axes, clearing/preservation and dispatch, source/stream/alias
guards, invalid formats and fivefold glyph/shadow/alpha scaling. Actual-ROM proof
reproduces the preceding command-hud ROM/BPS, permits only the two original pixel
allocations, preserves the full raw directory and 64 badge, and independently
applies the new BPS with Floating IPS. Every other ROM byte stays exact.

Exact ROM 61EA20B5F8CDAA2AC3A70825C484B78E cold-boots from an isolated native
EEPROM. The final title visibly reads ROBOPON and CARAMEL / OF THE / SEVEN SEAS,
with every line to the left of the original 64 badge. Both complete title caches
(65536/36864 bytes) and the unchanged badge cache (24576 bytes) equal their final
ROM allocations exactly. The static title is observed; wider animation, attract,
VS and ending branches are not claimed. An exploratory earlier iteration with
two subtitle lines overlapped the badge; the final three-line version corrects it.
Native File A retains day 2 / 500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Existing saved Japanese
names remain data. No new name/item, gameplay progress, in-game save, savestate,
old-ROM state or forced RAM write is used. Both exploratory and final runs exit
normally with reference/default/runtime EEPROMs unchanged. Earlier command/HUD,
challenge, ending/credit, language and hardware/full-game QA limits remain.

The encrypted snapshot verifies 2,099 payload files, exact source revision,
hashes/modes/safe symlink, original ROM, native save, emulator/profile and evidence.
A fresh restore repeats all tests, build/BPS proof, profile regeneration, cache-ledger
validation and five historical patch recipes producing seven targets.

The unchanged 28-object RAM ledger is restored and SHA-verified on Cloud resume.
This resume refetched all 28 directly into RAM and removed 864817152 inactive
incomplete-fetch bytes. Current title-logo and preceding command-hud ciphertext
and verified restores remain persistent. Superseded challenge-banners source,
canonical ciphertext, manifests and extras are checked before generated cleanup;
its ROM is independently reproduced from original + committed BPS. No history,
canonical ciphertext, source, unmatched research or recovery credentials is deleted.

Other image/encoding discovery, resource 0x131 use, other book views, contextual
language editing, command/challenge branches, ending/credits/names, Collector
sales, Latin-name persistence, hardware/GB and full-game QA remain. Atlas/candidate
counts are discovery scopes, not remaining translation counts.
