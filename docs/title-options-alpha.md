# Title options alpha

Translates the title's **STORY GAME / VS GAME** mode labels in both dim and
highlighted variants, plus **STEREO / MONO** audio labels. These six bitmap
captions bring coverage to **nineteen captions in seven resources**, alongside
4,049 native drafts, 1,489 UI entries, 299 choices and 196 layout words.
This remains a partial draft requiring context/language and full-game review.

## Original indexed resources

The raw-resource directory begins at 0x68C940, with 1,008 sixteen-byte records;
its data base is 0x690840. Mode resource 0x133 has descriptor
0003008000200020003fd36000001000. Its original 32-byte palette begins at
0xA8DBA0; 4,096 packed CI4 pixel bytes begin at 0xA8DBC0. Audio resource 0x3EB
has descriptor 000300400020002000a148a000000800, a 32-byte palette at
0x10A50E0 and 2,048 pixel bytes at 0x10A5100. Source palettes/pixels and every
record remain guarded by exact hashes/descriptor bytes and allocation/alias checks.

The native atlases decode to 128x64 and 64x64 palette indices in 64x64 tiles,
with high nibble first. The directory's stored height field remains 32. The
existing title crop loops establish the atlas rows independently: mode callers
at 0x1A6C30 select resource 0x133 and crop y = state*32 + mode*16, width 128,
height 16; audio callers at 0x1A6DA0 crop y = audio*32, width 64, height 32.
Both unchanged loops and their original overlay mapping 0x7FF139F0 are checked.
No interpretation of an atlas field changes the original directory or renderer.

English mode labels occupy the four original 128x16 rows, using the existing
five-by-seven font scaled twice. The selected/dim palette colors remain distinct.
Audio labels occupy only y 0..16 and y 32..48, using the five-by-seven font at normal
scale and original red/yellow or green gradient indices. The sound icons at
y 16..32 and y 48..64 remain exact. Index 0 remains transparent, and caption inks
are checked against the original opaque palette entries. Every pixel outside
these rectangles is unchanged. Palettes, descriptors, loaders, title logic,
logo/copyright, and all five prior bitmap replacements remain exact. No new
allocation or ROM-tail space is used; only two original pixel spans change.

## Native coverage and limits

Exact ROM CD21BFE0B568A4A05E2A31EAB59606FD cold-boots from an isolated native
EEPROM. The title menu displays highlighted STORY GAME and STEREO. Z switches
the audio caption to MONO, retaining its sound icon; another Z restores STEREO.
Both complete native CI4 caches (mode 4096 and audio 2048 bytes) match the generated
atlases exactly. A enters the unchanged FILE A/B screen. Native File A retains
day 2 / 500G, saved player name グリアああ and Merlin's original stats, Charm and
Fire v1. The dim Story row and both VS Game rows are not observed being drawn;
full cache equality is not per-state gameplay coverage. Dummy audio is used, so
actual sound-output quality is not evaluated. No versus match, game progress,
item/name change, in-game save, savestate, old-ROM state or forced RAM write is
used. Normal exit leaves reference/default/runtime EEPROMs identical. Saved
Japanese names remain data. An earlier exploratory same-ROM boot reached an
attract demo; it was closed with its isolated EEPROM unchanged. Final captures
and log belong to this fresh cold boot, without loading that demo or any state.
Prior ending/language/hardware/full-game QA limits remain.

Full cache equality verifies all emitted atlas bytes, not every mode/state being
drawn. The dim variants and VS Game remain build/crop-validated unless explicitly
recorded in coverage.json. No versus match, second-controller behavior or actual
audio-output quality is claimed. The emulator uses the project's dummy audio
backend; the toggle/caption and unchanged game code are checked visually.

The Japanese logo/title artwork and opening-book images remain in the backlog,
along with other image/copy discovery, language/context editing, ending/credit
playback and official name spellings, hardware/GB operations, Collector sales,
new Latin-name persistence and full-game QA. Existing saved names remain data.
The broad kana queue excludes images/other encodings and is not a remaining count.

## Reproduction and recovery

All **196 tests** pass in source and fresh restoration. Eight new cases check
native CI4 nibble/tile order, gradient inks and outside pixels, exact original
allocation/palette preservation, bounds/malformed compressed input, directory/
source changes, aliases, transparency and mixed-program loader guards.
The portable actual-ROM proof reproduces the preceding ROM/BPS, permits only the
4,096 + 2,048 pixel allocations, checks the entire unchanged raw directory,
palettes, sound icons, crop loops and overlay mapping, preserves all previous
text/code/graphics/Latin/Book bytes and independently applies the new BPS with
Floating IPS. Read-only chksum64 agrees with unchanged CIC6102 C04924C8 D4A73357.

Target 32MiB; MD5 CD21BFE0B568A4A05E2A31EAB59606FD; SHA-256 acc2cded9b3107e4ee7572f2e71a97ae8e2279d5e9a431a89779f084494487e8.
Apply releases/title-options-alpha.bps directly to the exact Japanese original;
never stack patches. RESUME.md records the current build command/catalogs.

The encrypted backup verifies **1,930 payload files**, every ordered
96MiB part, whole ciphertext, exact decrypted ZIP and sidecar. A fresh restoration
repeats source/hash/mode/symlink checks, three EEPROMs, six-file emulator-profile
regeneration, tests, workspace rebuild and actual-ROM proof. Five historical
patch recipes still reproduce seven targets. The verified restore is moved into
persistent workspace and rechecked. Current and preceding power-caption
snapshots/restores stay. Superseded ending-rewards source/canonical/manifests/
extras are checked before generated-tree cleanup after new recovery; 44 unmatched
extras are preserved. Its older canonical ROM is independently reproduced from
original plus committed BPS before removal. Credentials/passphrase/Git metadata
are excluded from the payload.

On Cloud resume run python -m tools.restore_git_cache FIRST, then the workspace/
save/remote check. All 25 historical ciphertext identities were already present
in RAM and reverified this turn, without changing source/refs/index.
