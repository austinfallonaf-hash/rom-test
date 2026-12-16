# Command HUD alpha

Translates **ACTIONS**, **HUNGER**, **STRESS** and **TODAY'S MENU** in original
CI4 HUD/menu plates. Coverage is **4,049 native drafts, 1,489 UI entries,
299 choices and twenty-seven bitmap captions in eleven resources**, retaining
196 layout words and the Latin keyboard/defaults. This remains a partial draft.

## Original artwork and readers

Resource 0x331 contains Actions/Hunger/Stress in a 256x64 CI4 atlas (8,192 pixel
bytes). Resource 0x332 contains Today's Menu in a 192x128 atlas (12,288 bytes).
Its Japanese header is ほんじつのメニュー; the earlier battle-meter classification
was wrong. Resource 0x333 is a caption-free gauge, left unchanged. Exact original
directory descriptors, full palette/pixel hashes, dimensions, bounds and aliases
remain guarded. source-atlases.json records locations, rectangles and identities.

The CI4 rasterizer now supports a per-row source palette sample outside each
caption, preserving the colored plates instead of clearing their background to
transparency. Only text rectangles change; all outside pixels, original palettes,
borders, numeric markings, bars, menu slots and gauge data remain exact. The
new bitmap apostrophe makes Today's Menu grammatical. Original stored strip
heights 32 and 64 are accepted with exact descriptor/size checks; previous outputs
remain byte-identical. No new ROM storage, palette or renderer code is needed.

The original create/read paths at 0xD32D8 and 0xD39F8 position these resources at
x 30/y160 and x 138/y52, priority 16. The original selected-bot caller at 0xEFDF0
passes command state/root+5FC, the plan/root+900 and selected bot data. Its call,
internal HUD call and independent branch to the stack/register epilogue confirm
the 0x7FFF1650 mapping. Source spans, coordinates and resource 333 gauge reference
are guarded. All readers/callers/game code remain exact. This source/data proof
does not establish which UI states were visibly reached.

## Native coverage

Exact ROM 2FB9C21990D43C6F08AE5CDE5902DA13 cold-boots from an isolated native
EEPROM. File A retains day 2 / 500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Existing status
headings stay intact. Native ship navigation reaches 3F/Deck; L and B are checked
there. The preceding baseline also checks L/C buttons in the bedroom. None of
these actions opens the command/menu panels. Neither new resource is in the
final cache, so all four new captions remain build/reader-validated. No visible
HUD/menu/assignment branch is claimed. No task assignment, training charge,
match, gameplay progress, item/name change, in-game save, savestate, old-ROM
state or forced RAM write occurs. Normal exit leaves reference/default/runtime
EEPROMs identical. Saved Japanese names remain data. Earlier challenge,
full-game/ending/hardware/language QA limits remain.

Every new caption remains build/reader-validated unless explicitly listed as
observed in coverage.json. Native command-state/assignment and wider scene/branch
coverage remain QA. The previous challenge captions also retain their documented
build-only status. Existing saved Japanese names remain save data. Other image/
encoding discovery, title-logo artwork, unverified book views, language/context
editing, ending/credits and official names, hardware/GB, Collector sales,
Latin-name persistence and a full playthrough remain.

## Disk and recovery maintenance

Persistent disk was low after repeated encrypted snapshots. A cache-only Git pack
contained 39 published historical ciphertext blobs and no source objects. Its
39 identities were matched to the existing canonical SHA256 ledger and current
Git paths. A verified full RAM copy kept them available during the split. Then
36 blobs were independently checked in a new persistent pack, and 3 older blobs
in a separate RAM pack. The full staging copy was removed only after both
partitions passed isolated size/SHA256 checks. This freed **215,938,862 persistent
bytes** without changing HEAD/refs/index, source or current recovery snapshots.

The updated immutable ledger local/command-hud-evidence/git-ram-cache.json covers
**28 historical ciphertext objects** (the original 25 plus 3) and references the
unchanged collector canonical ledger. The existing resume helper rechecked all 28
with zero fetches. Their total size fits its unchanged 2,400MiB budget. A pack
writer initially hit a cross-filesystem rename; its full verified staging copy
remained intact while GIT_OBJECT_DIRECTORY was set to RAM so temporary and final
output shared a filesystem. Both resulting partitions then verified separately.
The compaction evidence/scripts and helper output are included in the backup.

Run python -m tools.restore_git_cache FIRST after Cloud resume. Check disk before
builds or snapshots. Current/preceding assets remain persistent; the configured
historical RAM cache is disposable and reproducible from canonical ciphertext.
No Git configuration or history was rewritten. The entire source/payload and
local/remote references are checked again at the final checkpoint.

## Reproduction and recovery

All **200 tests** pass in source and a fresh restoration. Three new cases cover
sampled plate gradients with an apostrophe and preserved surrounding pixels,
invalid sampler columns/types, and a guarded double-height atlas. Actual-ROM
proof reconstructs the preceding ROM/BPS, permits only the 8,192/12,288 pixel
spans, checks every outside pixel and both palettes/full raw directory, preserves
all previous text/code/graphics/Latin/Book bytes and the gauge, verifies original
HUD/menu source/coordinates/caller/epilogue mapping and independently applies the
BPS with Floating IPS. Read-only chksum64 agrees with CIC6102 C04924C8 D4A73357.

Target 32MiB; MD5 2FB9C21990D43C6F08AE5CDE5902DA13; SHA-256 c56c0610dd50d0467a9b201910de7aed95e4a232db2a85bf48825647752a3993.
Apply releases/command-hud-alpha.bps directly to the exact Japanese original;
never stack patches. RESUME.md records catalogs and the build command.

The encrypted backup verifies **2,049 payload files**, every ordered 96MiB
part, whole ciphertext, exact decrypted ZIP and sidecar. Fresh recovery repeats
source/hash/mode/symlink checks, three EEPROMs, six regenerated emulator-profile
files, tests, workspace rebuild and actual-ROM proof. Five historical recipes
still reproduce seven targets. Verified recovery moves into persistent workspace
and is rechecked. Current command-hud and preceding challenge-banners snapshots/
restores stay. Superseded title-options source/canonical/manifests/extras are
checked before cleanup after new recovery; 46 unmatched extras are preserved.
Its older canonical ROM is independently reproduced from original plus committed
BPS before removal. Credentials/passphrase/Git metadata are excluded.
