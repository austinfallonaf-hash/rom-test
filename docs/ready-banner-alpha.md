# Ready banner alpha

The shared challenge preparation graphic よーい now reads **READY**. It retains
its original cyan-to-green palette and dark shadow. Cumulative coverage is 4,049
native drafts, 1,489 UI entries, 299 choices and 32 bitmap captions in fourteen
resources. Earlier title artwork, text, Latin keyboard/defaults, saved names and
Book allocations remain exact.

## Storage and build

Resource 0x1C8 is CI8, not the CI4 format used by the adjacent Start/Goal banners.
Its 128x32 byte indices occupy 4096 bytes at 0xBA5C80; its 512-byte RGBA16 palette
at 0xBA5A80 and original descriptor remain untouched. Only those 4096 pixel bytes
change. Existing CI4 captions still use their 16-entry limit; high CI8 indices
require an explicit 256-entry mode. Source dimensions/hashes, bounded zlib streams,
transparent background, opaque inks and every directory alias/overlap are guarded.
Other CI8 atlas heights are discovery-only; the patcher intentionally accepts only
the verified 32-row banner format. No loader/renderer/game-code or storage change
is needed. The lettering uses the existing threefold bitmap font.

Six independent original challenge modules initialize the whole texture at x110 /
initial y-32 and alpha255, followed by Start resource 0x1C9. Ready has no crop call
in those initializers. Exact source spans, create/position/alpha calls, adjacent
Start references and six independently mapped overlay epilogue joins are guarded.
This establishes use in the shared preparation sequence, not visible gameplay.

Apply releases/ready-banner-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack earlier patches. Target MD5 D15F694026862F2489125C7B6685C2B8; SHA256 e3cb14d71035cfda390dbd3689647a4e7a90183fbe90eb2620bd55b9460c3f18.
CIC6102 remains C04924C8 D4A73357. Catalog: translation/ready-banner-graphics.json.

## Validation and discovery

All 210 tests pass in source and fresh recovery. Five new cases cover native tile
corners and partial bottom strips, high-index gradients and old CI4 limits,
in-place dispatch, source/format/bounded-stream guards and alpha/alias rejection.
Actual-ROM proof reproduces the previous title-logo ROM/BPS, permits only the new
pixel allocation, verifies the original palette/directory/readers/overlay joins,
preserves every other ROM byte and independently applies the BPS with Floating IPS.

Exact ROM D15F694026862F2489125C7B6685C2B8 cold-boots from an isolated native
EEPROM. File A retains day 2/500G, saved player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. The bot-roster Task
column is inspected with Right, C-right and D-pad right; no assignment panel or
challenge sequence is reached. Ready resource 0x1C8 is absent from the final
100-slot cache inspection. The new READY caption remains build/init-validated;
no live Ready/startup/animation or six-module gameplay coverage is claimed.
No task assignment, training charge, match, gameplay progress, name/item change,
in-game save, savestate, old-ROM state or forced RAM write occurs. Normal exit
leaves reference/default/runtime EEPROMs identical. Saved Japanese names stay
data. Earlier command/HUD, challenge, ending/credit, language and hardware/full-game
QA limits remain.

A new source-hashed inventory decodes 601 original CI8 atlases. It includes sprites,
icons, environment materials and unused art; 601 is not an untranslated count.
Resources 0x300/301 contain book-label lettering (7つ海 / の伝説), 0x314 has グキッ
impact lettering and 0x101 contains environment signs needing reading/context
review. Their live context and UV mapping are not established. Earlier sampled
blank/decorative book views do not identify these texture candidates. The separate
ten-resource raw RGBA16 inspection finds the already translated title artwork,
material/icon atlases and the unchanged 64 badge; it is not a full image inventory.

The encrypted snapshot verifies 2,164 payload files plus its manifest,
source revision, hashes/modes/safe symlink, three unchanged EEPROMs, emulator/profile
and evidence. Fresh recovery repeats tests, workspace/ROM/BPS proof, profile
regeneration, the 31-object cache ledger and five historical patch recipes producing
seven targets, then is copied persistent and reverified.

A 36-object historical ciphertext-only pack is SHA-verified in RAM before removing
its redundant persistent copy; 33 objects are written back persistent and three
older ciphertexts in a separate RAM pack. Both partitions verify in isolation
before the full staging copy is removed. This frees 274847728 persistent bytes,
without changing source/refs/index or current recovery data. The new immutable
31-object resume ledger references the unchanged collector canonical hashes;
the helper rechecks all 31 with zero fetches. Its 2400MiB bound stays unchanged,
with less than 6MiB raw-object headroom. Check storage before the next checkpoint.

Current ready-banner and preceding title-logo snapshots/restores stay. Older
command-hud recovery is checked against source/canonical/manifests with extras
preserved before generated cleanup after the new proof. Its ROM is independently
reproduced from the committed BPS before removal. Source/history/canonical
ciphertext and unmatched research remain intact. Contextual language review,
command/challenge gameplay, ending/credit playback and names, Collector sales,
Latin-name persistence, other images and hardware/GB/full-game QA remain.
