# Ending rewards alpha

Translates two remaining player-facing strings: the ending Caramel Seed reward
banner and the full Caramela collection heading. Cumulative coverage is **4,049
native drafts, 1,489 UI entries, 299 choices, 196 layout words and twelve bitmap
captions**, retaining the Latin keyboard/defaults. Earlier credit fields and name
provenance remain unchanged; language/context/ending/full-game review continues.

## Original storage and readers

The reward at 0x1B6F90 reads - You got a Caramel Seed! -. Its original direct
renderer call retains x 60/y83, font 8, scale/color and flags. The target 27 cells
end at x276, within the 320-pixel screen. It fits the original source+NUL byte
allocation; no pointers, event logic or inventory code change. Ending overlay
delta 0x7FF0E8D0 is independently supported by its encoded epilogue join.

The heading at 0x1D2320 reads Caramela, matching the story's treasure name. The
compact four-cell pause-menu label Gems remains unchanged. The original heading
initialization and seven-slot collection setup stay exact. Overlay delta
0x7FEE9ED0 has an independent immediate-epilogue join; source pointer/caller bytes
and the copied heading reader at 0x1D10F0 are guarded against the immutable ROM.
Six words apply the existing ASCII/Japanese repair: eight ASCII cells center at
x112 while original Japanese positions stay exact. Existing tests now cover six
copied title readers, ASCII 0..16 and required-word rejection. The previous 190
layout words and all 83 credit fields/fifty credit-reader words stay exact.

The hardcoded バケまる Book literal appears in fallback/developer branches.
This patch leaves it untouched pending context classification. Scanning kana
candidates is not a substitute for verifying their use or a whole-game count.

## Native coverage and limits

The exact ROM F11CB4DD8A0BB001B36B34B6D7740536 cold-boots from an isolated
reference EEPROM. File A retains day2/500G, player name グリアああ and Merlin's
HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese names
remain unchanged data. Native pause navigation selects the existing compact Gems
label, opening the seven-slot collection screen. Its new Caramela heading is
centered on the original plate, confirming offset 0x1D2320 and its ASCII centering
path. B returns to the pause menu. No acquisition, item/name change, game
progress, in-game save, savestate, older-ROM state or forced RAM value is used.
The ending reward message at 0x1B6F90 is not reached; it remains build/reader-
validated, with its original x 60/y83/font 8 and target right edge 276 checked.
All 83 earlier credit fields and name spelling/animation limits remain unchanged.
Normal emulator exit leaves reference/default/runtime EEPROMs identical.


coverage.json records exact new observed offsets. The ending reward message
remains build/reader-validated unless explicitly observed; ending/credit font
rendering and animations, official credit-name spellings, language editing and
a full playthrough remain. Hardware/GB operations, Collector sales and new
Latin-name persistence retain their earlier limits. Saved Japanese names remain
data; cold boots use isolated native EEPROMs and no older-ROM state.

## Workspace recovery

This Cloud restart cleared tmpfs and left the historical Git alternate missing.
Two inactive incomplete fetch files filled persistent disk. Their unindexed
cache bytes were removed after checking process use; source, refs, current/
preceding backups and private assets were preserved. All 25 recorded historical
ciphertext blobs were fetched directly into RAM using GIT_OBJECT_DIRECTORY plus
the persistent object alternate, then checked against their recorded SHA-256.

The new first-resume command is python -m tools.restore_git_cache. It recreates
the configured RAM alternate, reads the private identity ledgers included in
the encrypted recovery payload, requests missing historical objects directly
into RAM, and verifies all 25 sizes/SHA-256. HEAD, refs and index are checked
before/after. Requests are bounded by available RAM and 2,400 MiB. Only inactive,
unindexed temp fetch files are eligible for cleanup after checking Git processes;
complete packs, working files and active transfers are preserved. No Git history
or configuration is rewritten. The helper was separately exercised with the
restored cache and verified its idempotent path. A plain archive restore or Git
clone without this configured alternate skips the step. Asset restoration does
not depend on Git cache storage. See cache-resume.json and git-cache-check.log.

## Reproduction and recovery proof

All **187 tests** pass in source and clean restoration. No new test methods are
needed for the two guarded text fields; existing copied-reader cases now cover
Caramela. The portable actual-ROM proof permits only the two original allocations
and six title words relative to credits-alpha, checks original reward drawing
bounds and both caller/join mappings, and executes the title's ASCII/Japanese
centering. All previous 1,487 UI entries, 83 credit fields/fifty width words,
4,049 drafts, 299 choices, 190 layout words, graphics/Latin data, Book tail and other
code remain exact. The prior ROM/BPS and independent Floating IPS target reproduce.
Read-only chksum64 agrees with unchanged CIC6102 C04924C8 D4A73357.

Target 32 MiB; MD5 F11CB4DD8A0BB001B36B34B6D7740536; SHA-256 7da1656f4b28505ff76157276ba508020e6dd7501e2f1f866919f67b9385f515. Apply releases/ending-rewards-alpha.bps
directly to the exact Japanese original; never stack patches. RESUME.md gives
current catalogs and the build command.

The encrypted backup verifies **1,838 payload files**. Every ordered
96 MiB part, whole ciphertext, plaintext ZIP and sidecar verifies. Fresh restoration
checks source revision, payload hashes/modes, emulator library symlink, three
EEPROMs, evidence and six regenerated profile files; it repeats the full suite,
workspace rebuild and actual-ROM proof. The cache helper skips this plain Gitless
asset restore. Five old patch recipes still reproduce seven historical targets;
their completed raw-file deletion is not repeated. The verified restore moves
from /dev/shm to persistent workspace and hashes/modes/profile reverify.

Current ending rewards and preceding credits snapshots/restores stay. Superseded
detail-panel restoration requires source/canonical/manifest/extras checks and new
recovery before cleanup; unmatched extras are preserved. An older canonical ROM
requires independent original+committed-patch reproduction before removal.
Credentials/passphrase/Git metadata are excluded from the release payload.
