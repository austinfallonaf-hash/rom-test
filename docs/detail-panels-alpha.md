# Detail panels alpha

Adds **19 UI entries** in two shared bot-detail readers: six stat labels and
three numeric/unavailable-value formats per module, plus the Store heading.
Coverage is **4,049 native drafts, 1,404 UI entries, 299 choices and twelve bitmap
captions**, retaining the Latin keyboard/defaults. The cumulative layout has
140 guarded words. Other module/shop notices, credits, title/bitmap text,
language/context review and full-game QA remain.

## Original storage and drawing

| Module | New text offsets | Overlay delta | Independent immediate-epilogue join |
| --- | --- | --- | --- |
| Shared shop detail | 0x119780..0x1197E0 | 0x7FFA5140 | 0x115274 |
| Storage detail/title | 0x1414A8..0x141510 | 0x7FF82D20 | 0x13A284 |

Every original string, allocation and pointer caller is guarded. New ASCII fits
inside original Shift-JIS plus NUL, with no relocation. HP/EP/ATK/DEF/SPD/CPU use
no more visible cells than their source labels. No frame or stat-position code
changes. The first five stat values are loaded with signed16 lh; original %3d
is retained, with a two-cell prefix and the same decimal contents. Every signed16
value preserves the original visible prefix/number length and formatted byte
budget. The unavailable form : --- retains five visible cells.

CPU uses the original lbu code, subtract-one and 32-bit shift of one; it is not
a signed16 stat input. The proof executes all 256 byte codes through the actual
MIPS sequence in both modules. All decimal contents, original %2d specifier and
three prefix cells remain exact in meaning and length. At most fourteen cells
are needed for arbitrary signed32 output. This is a geometry-preservation check,
not a claim that malformed EEPROM CPU codes are game-valid or fit a normal panel.
Valid gameplay values and branch fit still need native context review.

Store is copied into the original heading context by 0x13E3CC. Its drawing code
at 0x13E688 is byte-identical to the existing Book/Collector heading reader.
Six guarded words apply the same ASCII/Japanese repair: Store centers at x130,
while the original そうこ and all original Japanese positions stay exact. Existing
unit tests now cover five copied readers, every ASCII length 0..16 and missing/
wrong required-word rejection. Earlier 134 layout words are unchanged.

## Native observations and limits

The exact ROM 308B6A7D8DEF748BEF41F724BC6791AF cold-boots from an isolated
reference EEPROM. File A retains day2/500G, player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese names
remain data. Native ship navigation reaches 1F/Store; Yes at Deposit or withdraw
bots? opens the new Store heading centered on its plate. The right detail panel
shows HP/EP/ATK/DEF/SPD/CPU with Merlin's unchanged values and aligned numeric
prefixes. Right selects an empty storage position; all six values show aligned
three-dash placeholders. Left restores Merlin's original values. B exits the
panel. No deposit, withdrawal, item/name edit or in-game save is performed.
All ten storage-module offsets are confirmed by these captures. The nine shared
shop-module entries remain build/reader-validated, as do unobserved values and
other gameplay branches. The total-power bitmap under the name remains Japanese
and is recorded in the image backlog. Normal emulator exit leaves reference,
default and isolated runtime EEPROMs identical. No savestate, older-ROM state
or forced RAM value is used.


coverage.json records exact observed new offsets. Unreached readers/branches
remain build/reader-validated. No saved Japanese name is rewritten. Hardware,
newly entered Latin-name save/reload, successful Collector transactions, GB
transfer/recovery, language review and a full playthrough remain outstanding.

## Reproduction and recovery

All **179 tests** pass in source and a clean restoration. The actual-ROM proof
permits only 19 original text allocations and six Store title words relative to
collector-interface-alpha. All earlier 1,385 UI entries, 4,049 drafts, 299 choices,
134 layout words, graphics/Latin data, Book allocations/final 64 FF, other code
and CIC6102 CRC C04924C8 D4A73357 stay exact. It verifies both source/pointer maps
and joins, executes heading and CPU instructions, checks every signed16 stat
value, numeric prefix/number geometry, placeholders and label bounds. The prior
catalogs reproduce the prior ROM/BPS, and Floating IPS independently applies
the current BPS to the exact target. Read-only chksum64 agrees with the CRC.

Apply releases/detail-panels-alpha.bps directly to the exact Japanese original;
do not stack patches. Target 32 MiB; MD5 308B6A7D8DEF748BEF41F724BC6791AF;
SHA-256 dab12386884857424876506761f25337563743c18ed105b616fb6b0bca97f292. RESUME.md gives the guarded build command.

The AES256 recovery archive verifies **1,764 payload files**. All ordered
96 MiB parts, whole ciphertext, plaintext ZIP and checksum sidecars verify. Fresh
restoration checks source revision, every payload hash, executable modes, emulator
library symlink, three unchanged EEPROMs, evidence and six regenerated exact-ROM
profile files, then repeats tests, workspace rebuild and actual-ROM proof. Five
older archived patch recipes still reproduce seven historical targets; those raw
copies were already removed, so their deletion is not repeated. The verified
fresh restore moves from /dev/shm to persistent workspace and hashes reverify.

Current detail panels and preceding Collector snapshots/restores are retained.
Superseded GB operations restoration requires source/canonical/manifest/extras
checks and new clean recovery before cleanup; unmatched extras are preserved.
An older canonical ROM may be removed only after independent original+committed
patch reproduction and new recovery. Private assets remain encrypted on canonical
GitHub; Git metadata, credentials and passphrase are excluded from the archive.

The bounded historical Git RAM alternate and promisor/sparse configuration are
unchanged. They address automatic workspace-diff ciphertext prefetch while source,
refs, private assets and current/preceding backup parts remain persistent. Follow
backups/README.md after a tmpfs reset; the encrypted asset restore is independent
of Git cache storage. Historical research gzip builds/patch recipes are preserved.
