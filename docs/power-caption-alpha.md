# Power caption alpha

Translates the shared bot-detail bitmap badge そうごうりょく (overall power) as
POWER. Cumulative coverage is **4,049 native drafts, 1,489 UI entries, 299 choices
and thirteen bitmap captions in five resources**, retaining 196 layout words and
the Latin keyboard/defaults. This remains a partial draft requiring language and
full-game review.

## Original storage and replacement

Native Store inspection identifies resource **0x5A4 / 1444**, a 128x192 RGBA16
panel. Its exact original compressed allocation is 6,632 bytes at 0x1B1C018,
SHA-256 60c0d3ee942b209f707563ca8664ed6e10cdf0107b6f83b08ceb2251024efceb.
The recovered, untiled 49,152-byte source image hashes to
e82f3c791747b7bcaf133333948dca8c6e011fe9a07eb87fe80b4b7e8fb65e17.
Baseline evidence belongs to the exact preceding F11CB4DD ROM, whose resource
is byte-identical to the original compressed source.

The rectangle [31,38,77,47) replaces only the Japanese badge lettering with the
existing five-by-seven POWER font, gold ink and a black shadow. A new optional
solid RGBA16 background lets this narrow sloping white badge keep its bevel.
There is no safe outside sample column inside the badge on every row; existing
captions keep their sampled backgrounds unchanged. Solid backgrounds are used
only with the existing full-color HVQ patch stream. The row-palette format retains
its existing three-color/sample contract and is not used by this caption.

The existing guarded HVQ patch program embeds the unchanged original compressed
source and patches the decoded image. The 7,452-byte payload reclaims the original
File resource 0x5B5 allocation at **0x1B4DF94**, capacity 17,556 bytes. File already
has a guarded independent replacement at 0x1B4281C. Original ownership, hash,
non-aliasing, relocation and capacity checks remain mandatory. The 10,104-byte
unused suffix remains exact. No new code, pointer reader or ROM-tail allocation
is needed. The dispatcher, earlier four resource payloads/descriptors, all text,
keyboard/default data, 184 Book allocations and final 64 FF bytes remain exact.

## Native coverage and limits

Exact ROM MD5 09A725AA551CC56BE812AD2B7C6A29B9 cold-boots from an isolated native
EEPROM copy. FILE A/B remain intact; File A retains day 2, 500G, saved player name
グリアああ and Merlin with HP22/EP22/ATK29/DEF30/SPD20/CPU1, Charm and Fire v1.
Native Store navigation and Yes open the bot detail panel with the new POWER
badge on its white plate. All 49,152 bytes of the decoded resource 0x5A4 cache
match the generated image exactly. Right selects empty storage with dashes;
Left restores Merlin and POWER. B returns to Store. No deposit or withdrawal
is confirmed. Normal exit leaves reference, default working and isolated runtime
EEPROMs unchanged. No in-game save, savestate, old-ROM state or forced RAM write
is used. Only the Store path is natively confirmed for the new badge; Collector,
simulator and other copies/reuse remain unobserved. Existing saved names remain
data. Prior language/ending/hardware/full-game QA limits remain.

The complete new native cache matches the generated image, including every pixel
outside the caption. Shared resource use does not establish that every Collector,
simulator or other panel branch was reached. Their exact copies/reuse remain QA.
No actual deposit, withdrawal, sale, bot/name/item change, save, forced RAM write
or old-ROM state is used. Existing Japanese saved names remain data.

Title mode/audio and opening book images still need discovery/replacement.
Ending/credit playback, official credit-name spelling, language/context editing,
hardware/GB operations, Collector sales, new Latin-name persistence and a full
playthrough retain earlier limits. The kana discovery queue is unverified and
incomplete; it is not a whole-game remaining count.

## Reproduction and recovery

All **188 tests** pass in source and a fresh restoration. The added solid-badge
case checks background colors and surrounding pixels; malformed RGBA16 colors
are rejected. The portable actual-ROM proof reconstructs the preceding ROM/BPS,
permits only one descriptor plus one payload, executes the actual emitted MIPS
with delay slots and an O32-clobbering decompressor stub, verifies owner/capacity/
suffix and every outside pixel, and independently applies the new BPS using
Floating IPS. The real native cache separately verifies the real decompressor.
Read-only chksum64 agrees with CIC6102 C04924C8 D4A73357, unchanged from before.

Target 32MiB; MD5 09A725AA551CC56BE812AD2B7C6A29B9; SHA-256 980e74fda829d06c4feeeba1bf1c2b040469b452b6586ca15685c538f46b619e.
Apply releases/power-caption-alpha.bps directly to the exact Japanese original;
never stack patches. RESUME.md records catalogs and build commands.

The encrypted backup verifies **1,882 payload files**. Ordered 96MiB parts,
whole ciphertext, exact decrypted ZIP and sidecars verify. Fresh restoration
repeats payload/source/hash/mode/symlink checks, three unchanged EEPROMs, six-file
emulator-profile regeneration, tests, build and actual-ROM proof. Five old patch
recipes still reproduce seven historical targets. The fresh restore moves into
persistent workspace and re-verifies; current and preceding ending-rewards
snapshots/restores remain. Superseded credits source/canonical/manifests/extras
are verified before cleanup after new recovery. Its older canonical ROM is
independently reproduced from original plus committed BPS before removal.
Credentials, passphrase and Git metadata are excluded from the payload.

On Cloud resume run python -m tools.restore_git_cache FIRST, then the workspace/
save/remote check. The historical RAM cache was restored and all 25 recorded
ciphertext identities verified this turn, without changing source/refs/index.
