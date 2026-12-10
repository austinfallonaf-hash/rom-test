# Book labels alpha

The Japanese book title (7つ海 / の伝説) now reads **LEGEND / OF THE / SEVEN / SEAS**
in both original texture variants. One semantic title is rendered as four lines
per atlas. Cumulative coverage is 4,049 native drafts, 1,489 UI entries, 299 choices
and forty bitmap lines across sixteen resources. Earlier work stays byte-identical.

## Graphics

CI8 resources 0x300/301 keep their original 256x128 dimensions, 512-byte opaque
palettes, descriptors and 32768-byte pixel allocations. Only the original title
rectangles change. A row sampler copies the plate's horizontal gradient from
source row 67, clearing lettering while preserving the screws, binding, photographs,
spine, page marks and every outside pixel. Black/gray text uses existing opaque
palette entries. The patcher now guards the verified 32/128-row formats. Unsampled
captions still require transparent palette 0; opaque palettes require samples.
The earlier 16-entry CI4 limits and all previous outputs remain exact.

Original code binds models 0x14A/0x14B to textures 0x300/0x301. Both source spans,
arguments, calls and branch join mapping are guarded. Mesh/UV/rendering/code data
are unchanged. These bindings alone do not establish visible texture variants.
No new storage, palette, directory, loader or renderer patch is needed.

Apply releases/book-labels-alpha.bps directly to the exact Japanese original,
SHA256 02cda6221c10cba0705f351227e2d6c77e071bdb4f7aa8b5cd3c7c047a2b1881.
Do not stack patches. Target MD5 C4F20FCE0EDC5DB734F4A0A647BDF4F2; SHA256 28d1c829228162fc1aeb6fc1553649d4c7ad33107d9ee9ad09715dedbe8f2706.
CIC6102 remains C04924C8 D4A73357. Catalog: translation/book-labels-graphics.json.

## Validation

All 214 tests pass in source and fresh recovery. New cases cover sampled-row
column gradients and conflicting/invalid samplers, 128-row opaque CI8 atlases,
and backup archival index/history preservation plus unpublished-file/remote-tag
rejection. Actual-ROM proof reconstructs prior Ready ROM/BPS, permits only the
two original pixel allocations, checks every outside pixel/palette/directory and
model binding, preserves all other ROM bytes, and independently applies the BPS
through Floating IPS. Source/header checksum and Book tail remain exact.

Two exact-ROM C4F20FCE0EDC5DB734F4A0A647BDF4F2 cold boots use separate native
EEPROM copies. The File A regression retains day2/500G, saved player name グリアああ
and Merlin's HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. The Bot
Book console/list and entry transition are inspected; that interface does not
load the new model-binding code or these textures in its inspected sprite cache.
A separate unsaved File B Start reaches the opening camera, closed book, open
pages and ship narration. The closed cover visibly reads LEGEND / OF THE on the
left and SEVEN / SEAS on the right. This confirms the English title in the native
opening. No per-resource 300/301 identity or both-model label visibility is inferred
from identical text. The opening binding code is present at normalized RDRAM 0xBD01C,
matching the guarded overlay delta. The 100-slot sprite cache does not identify
these model textures, and neither full raw pixel buffer is found contiguously in
the later RDRAM snapshot; no complete native-cache equality is claimed.
Both runs quit normally. Reference/default and both runtime EEPROMs remain
identical. No name registration, item change, in-game save, savestate, old-ROM
state or forced RAM write occurs. Saved Japanese names remain data. Other model/
opening views, command/challenge branches, language/ending/hardware and full-game
QA remain.

Fresh encrypted recovery verifies 2,233 payload files plus manifest,
exact source revision, hashes/modes/safe symlink, original ROM, three unchanged
EEPROMs, emulator/profile and evidence. It repeats all tests, workspace/ROM/BPS
proof, profile regeneration and five historical patch recipes producing seven
targets, then copies the recovery persistent and verifies it again.

## Workspace storage repair

Older encrypted backups no longer accumulate as paths in HEAD. The newest two
snapshots remain in the current tree; historical files remain under their existing
published release history. backups/HISTORY.json records each immutable blob, tag
object and commit. All historical source, commits, refs/tags and canonical remote
ciphertext are retained. This prevents workspace comparisons from fetching every
old backup simply because it exists in the current tree. tools.archive_backups
checks the published annotated tag and every retired file identity; dry-run is the
default and --apply changes only the index/catalog.

Before local cache removal, all 64 old ciphertexts pass canonical size/SHA256 and
published-catalog checks, and every pack is proven ciphertext-only. Removing the
redundant caches frees 2356837304 persistent and 2511301009 RAM bytes. No source,
current recovery or refs/index change; every HEAD blob stays present. A baseline
diff also runs with lazy fetching disabled. The new RAM ledger is empty; the
resume helper recreates the standard alternate with zero eager downloads. Older
blobs lazy-fetch from canonical GitHub only when requested. No history is rewritten.

Current book-labels and preceding Ready snapshots/restores remain. Older title-logo
restoration is source/canonical/manifest-checked; extras are preserved before
cleanup after the new recovery proof, and its ROM is independently rebuilt from
its committed BPS. Preserve unmatched research and historical recipes. Impact
0x314, signs 0x101, raw 0x131 use, other images/encodings, contextual language editing,
command/challenge gameplay, ending/credit playback/names, Collector sales,
Latin-name persistence and hardware/GB/full-game QA remain.
