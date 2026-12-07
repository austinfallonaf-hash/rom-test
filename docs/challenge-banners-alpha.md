# Challenge banners alpha

Translates four shared minigame captions: **START**, **GOAL MET**, **GAME OVER**
and **TIME**. Cumulative coverage is **4,049 native drafts, 1,489 UI entries,
299 choices and twenty-three bitmap captions in nine resources**, retaining
196 layout words and the Latin keyboard/defaults. This is a partial English draft.

## Original storage and readers

Raw CI4 resources 0x1C9 and 0x1CA each contain a 192x64 atlas, a 32-byte palette
and 6,144 packed pixel bytes. The directory, both original palettes and all loader,
code, existing text/graphics, keyboard/default data and Book tail remain exact.
Only the two original pixel allocations change. No new storage is used.
source-atlases.json records original descriptor bytes, exact offsets, palette/
pixel hashes, rectangles and generated identities.

The first atlas has Start in y0..32 and the quota-clear banner in y32..64.
GOAL MET follows the existing Goal HUD wording. The second atlas has Game Over
in y0..32 and Time in y32..64; the original text is Time, not Time Up. Original
palette gradients and transparent background remain, with dark shadows. The
existing five-by-seven font now supports scale 3 for these larger banners; every
new glyph/shadow fits its original 192x32 row. Previous scale 1/2 outputs remain exact.

Thirty-six original create/crop readers are traced across six challenge overlays.
At startup, Start is assembled from two 192x16 strips cropped at y0 and y16;
their original positioning/animation is preserved. Goal Met uses the lower 192x32
row. Game Over and Time use the upper/lower 192x32 rows. Existing independent
immediate-epilogue joins confirm all six overlay mappings. The portable proof
checks exact resource IDs, crop calls, x/y/width/height arguments and untouched
code spans. It does not substitute source proof for observed gameplay.

## Native scope

Exact ROM 1711D02BCD470ECC0E807C303E37B22F cold-boots from an isolated native
EEPROM. File A retains day 2 / 500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Existing status
captions remain intact. Returning to ship reaches Bed; the floor/navigation menu
and bedroom arcade object are inspected. Neither task-column controls in the
preceding baseline nor the final arcade interaction reaches a challenge. The
new banner resources are absent from the final native cache; none of the four
new captions is claimed as observed. They remain build/crop-validated, with
challenge playback/scoring/animation and branch QA outstanding. No task assignment,
training charge, match, gameplay progress, item/name change, in-game save,
savestate, old-ROM state or forced RAM write occurs. Normal exit leaves reference,
default working and isolated runtime EEPROMs identical. Existing saved names
remain data. Earlier full-game/ending/hardware/language limits remain.

All new banner branches remain build/crop-validated unless explicitly recorded
as observed in coverage.json. No forced RAM state or old-ROM savestate establishes
coverage. Full challenge playback, scoring, animations and other gameplay paths
remain QA. Existing saved Japanese names remain data.

## Discovery and workspace recovery

An offline inventory decodes all 249 original CI4 atlases, including character
sprites, icons, already translated material and unused data. It is not 249
untranslated images. The source directory/palette/tile mapping and contact sheets
are recorded in the private evidence, with a compact discovery index. Resource
0x131 contains unclassified file-action labels but has no direct a0-create
reference in the scanned code; it is not automatically patched. Japanese HUD
headings in 0x331/332/333 still need native/context classification. Other formats,
encodings, modules and images remain outside this inventory.

Sampled earlier opening-book captures show a blank cover and decorative marks;
the earlier claim that this was known Japanese text is uncorroborated. Other views
still need review. Title-logo artwork remains Japanese. Language/context editing,
ending/credit playback and official names, hardware/GB, Collector sales, Latin-name
persistence and full-game QA remain. Discovery counts are not completion percentages.

This Cloud restart cleared the RAM Git alternate. Automatic historical fetches
filled persistent disk while the recovery helper fetched the 25 recorded ciphertext
objects directly into RAM. All identities verified; the helper removed 1,218,875,392
inactive incomplete-cache bytes and preserved source/refs/index. Resume with
python -m tools.restore_git_cache FIRST, before Git checks or large writes.
Check disk before builds/new snapshots; use /dev/shm staging and verified retention.

## Verification and reproduction

All **197 tests** pass in source and fresh restoration. The added case checks
threefold text/shadow scaling against nearest-neighbor pixels, including bounds
and unsupported-scale rejection. The actual-ROM proof reconstructs the previous
ROM/BPS, permits only two original 6,144-byte spans, verifies both palettes and the
entire raw directory, all 36 readers/six overlay joins, full prior code/text/graphics/
Latin/Book bytes, and independent Floating IPS target reproduction. Read-only
chksum64 agrees with unchanged CIC6102 C04924C8 D4A73357.

Target 32MiB; MD5 1711D02BCD470ECC0E807C303E37B22F; SHA-256 36cb76f8f23c4e23dcaad30e0591b551c2d2b6504e390b3cb5a90959ee19d6f2.
Apply releases/challenge-banners-alpha.bps directly to the exact Japanese original;
never stack patches. RESUME.md records catalogs and build commands.

The encrypted backup verifies **1,991 payload files**, every ordered 96MiB
part, whole ciphertext, exact decrypted ZIP and sidecar. Fresh recovery repeats
source/hash/mode/symlink checks, three EEPROMs, six regenerated emulator-profile
files, tests, workspace rebuild and actual-ROM proof. Five historical recipes
still reproduce seven targets. Verified recovery is moved persistent and rechecked.
Current challenge-banners and preceding title-options snapshots/restores stay.
Superseded power-caption source/canonical/manifests/extras are verified before
cleanup after new recovery; 44 unmatched extras are preserved. Its older canonical
ROM is independently reproduced from original plus committed BPS before removal.
Credentials/passphrase/Git metadata are excluded.
