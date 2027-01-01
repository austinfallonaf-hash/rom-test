# Collector interface alpha

Adds **25 UI entries**: title, Sell/Exit, dialogue and trade offers, confirmation
choices, Party/Stock tabs, and six stat labels/two numeric formats. Coverage is
**4,049 native drafts, 1,385 UI entries, 299 choices and twelve bitmap captions**.
The Latin keyboard/defaults remain. Other module/shop notices, credits, title and
bitmap text, language editing and full-game QA remain.

## Storage and layout

The original Collector bank is 0x1CD470..0x1CD7F0. Every new source allocation and
its original pointer caller is guarded in the local evidence; target ASCII fits
within source Shift-JIS plus NUL. No pointers or text are relocated. Literal
newline/page controls, numeric specifiers, game rules and price value are retained.
The independent encoded join at 0x1CC518 confirms overlay delta 0x7FEF8D90.

Six guarded words in the copied heading reader at 0x1C83CC apply the existing
ASCII/Japanese title repair. Collector is centered at x106; all original Japanese
headings retain their original centering. Existing tests now exercise all four
copied readers and reject any missing/wrong required layout word. The cumulative
layout has 134 words, retaining the previous 128 exactly.

Sell/Exit keep fixed x46/y65+16*row. Party/Stock use x100/y48/112 and fit within
the existing five-glyph roster-name extent. The unchanged %s%d%s offer receives
the original signed16 price between two translated fragments. Every possible
signed16 value yields three lines of at most sixteen cells, without increasing
the original formatted byte budget. The %3dP roster-price format is untouched.
The stat formats retain %3d/%2d and two/three prefix cells.

Yes has three trailing spaces and Cancel has six. These preserve original raw
strlen lengths of 6/12, because the shared popup computes its width from half the
longest byte length. Six visible Cancel cells fit the original six-glyph field.
Do not trim the intentional spaces. Successful trade and equipped-gear return
still follow the original code and require separate gameplay validation.

## Native observations and limits

The exact ROM 39B0D972F02496FD8DAF21F8DE11D14C cold-boots from an isolated
reference EEPROM. File A retains day 2, 500G, player name グリアああ and Merlin
with HP22/EP22/ATK29/DEF30/SPD20/CPU1/Orbs200, Charm and Fire v1. Saved Japanese
names remain data. Doctor/Recall -> Yes at Call Collector opens the new screen.
Collector is centered on its plate; the introductory two-line Pearlton message
fits. Sell/Exit display in the original menu. Sell opens Which bot do you want
to trade?, then a roster with Party/Stock, all six stat labels, aligned numeric
fields and Merlin's original values. Selecting the sole active Merlin displays
If only one bot is active, it can't be traded. A dismisses the guard; B returns
to the greeting/menu. Exit displays the three-line Come back if you want to
trade another bot. This confirms 17 new source offsets. The other eight remain
build/reader-validated: no-active-bot warning, both offer fragments, Yes/Cancel,
equipped-gear return and both additional-trade prompts. The original roster
price 113P is visible; no actual offer, trade, equipment return or save occurs.
The total-power bitmap below the bot portrait remains Japanese and is recorded
in the image backlog. Normal emulator exit leaves reference/default/runtime
EEPROMs identical. No savestate, older-ROM state or forced RAM value is used.


coverage.json lists exact newly observed offsets. Other strings remain build/
reader-validated. No older-ROM state is used. Saved Japanese names remain data.
Successful transactions, equipment return, unobserved branches, real GB hardware,
newly entered Latin-name save/reload, full playthrough and language review remain.

## Reproduction and recovery

All **179 tests** pass in source and a clean restoration. Portable actual-ROM
proof reproduces the previous GB operations ROM/BPS, checks that only 25 original
text allocations and six guarded words change, executes the heading instructions,
verifies source callers and the independent join, checks popup geometry, all
signed16 offer values and numeric/tab bounds, and independently applies the new
BPS with Floating IPS. Earlier 1,360 UI entries, 4,049 drafts, 299 choices, graphics,
Latin data and Book allocations/final 64 FF stay exact. Read-only chksum64 agrees
with CIC6102 CRC1/CRC2 C04924C8 D4A73357.

Apply releases/collector-interface-alpha.bps directly to the exact Japanese
original; never stack patches. Target is 32 MiB; MD5 39B0D972F02496FD8DAF21F8DE11D14C;
SHA-256 61425fde1ce4e1f4318831268144e807ce9d82ad6eee956bc12ca46d86c765f2. RESUME.md gives the guarded build command.

The encrypted recovery archive verifies **1,726 payload files**, all
ordered 96 MiB ciphertext parts, whole ciphertext, plaintext ZIP and sidecars.
An empty-directory restore checks source revision, every payload SHA, executable
modes, emulator library symlink, three EEPROMs, evidence hashes and six regenerated
exact-ROM profile files. It repeats tests, workspace rebuild and actual-ROM proof,
plus the five older archived generated-patch recipes. Those seven historical raw
copies were already removed; their deletion is not repeated. The verified fresh
restore moves from /dev/shm to persistent /workspace/work and its hashes reverify.
Current Collector and preceding GB operations snapshots/restores stay. Superseded
GB Link restoration is removed only after source/canonical/manifest/extras checks
and the new recovery pass; unmatched extras are preserved. An older canonical ROM
requires independent original+committed-patch reproduction before removal.

Git now uses standard promisor partial-clone storage plus non-cone sparse checkout.
Older encrypted blob content is fetched from canonical GitHub on demand; source,
patches, refs and metadata remain local, as do current/preceding backup parts.
A sanitized ledger records canonical availability, hash-verified cache eviction
and a real historical ciphertext lazy fetch with SHA-256 validation. Use the
filtered sparse-clone instructions in backups/README.md on a limited disk.
The archive excludes Git metadata/credentials and the passphrase.

The automatic workspace diff eagerly fetches historical binary archives despite
-diff attributes. A bounded SHA-verified historical ciphertext cache uses a Git
RAM alternate; source/current/preceding/private assets remain persistent. See
backups/README.md for its resume procedure, especially after a tmpfs reset.
