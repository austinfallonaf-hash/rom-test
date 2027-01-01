# What remains to translate

The decoded main native table is fully drafted in English: **4,049 text-bearing
records out of 4,115 total**. The other 48 are cut-message placeholders and 18 are
portrait-only commands. They are intentionally untouched. This is a count for
one table, not a whole-game completion percentage.

Separate catalogs cover 1,573 UI entries, 299 choices and 48 bitmap captions in nineteen
resources. This batch translates Bakemaru and fits English Book names; graphics stay exact.
The 80-cell Latin keyboard and both default-name pairs remain.
Existing saved names remain data.

## Translation and discovery backlog

- **Other UI:** a broader kana scan uncovered the battle-cry bank, now translated.
  The main GB simple and colored status/error, operation-guide, loading/save
  tables and three operation labels are now translated. Other module copies
  still need tracing. Additional unverified candidates include
  other module/developer text and romanized technical terminology.
  Twelve viewer/stat/punctuation fields at 0x1ED084..0x1ED10C are now English/ASCII;
  their complete reader functions and original formatting arguments stay exact.
  Eleven data-menu/header fields at 0x95AA0..0x95D4C are now translated;
  original text/action tables and readers stay exact.
  The fifteen scene-selector labels at 0x96178..0x96280 are now translated;
  their event IDs and playback controls stay exact.
  The configuration/status bank at 0x962F8..0x964EC is now translated.
  The four half-width kana fields at 0x96124..0x96154 and three romanized
  stat fields are now translated with the bot-editor heading. Other romanized debug
  terminology still needs review beyond the broad kana scan.
  The eighteen launch/tool labels near 0x144C7C are now translated. The ending reward banner and Caramela heading
  are now drafted. The credit fields are
  now drafted; names and ending context still need review. The six minigame pause/counter/time banks
  are now translated. Other minigame/image discovery remains incomplete. Some are debug strings or false
  positives. Readers, boundaries and layout need tracing before translation.
  The earlier longer exact-copy queue was empty because it excluded novel/short
  text; neither scan establishes a whole-game remaining count.
- **Title menu:** mode/audio labels and both mode states are now translated.
  Native scope is in local/title-options-evidence/coverage.json. The main title and subtitle now use English bitmap lettering; the separate
  64 badge remains unchanged. Native coverage is in local/title-logo-evidence/coverage.json.
- **Text embedded in images:** the inventory is incomplete. The title logo and subtitle now have English
  lettering. Raw HUD resources 0x331/332 now have English
  captions; resource 0x333 is a caption-free gauge. The closed opening-book title is now observed natively; both model variants
  and other views remain unverified. The shared bot-detail resource 0x5A4 now
  reads POWER; other panel copies/reuse need separate confirmation. Only 48 captions
  across nineteen bitmap resources have been replaced.
- **CI8 image discovery:** 601 atlases are indexed, including sprites and unused
  material. Resources 0x300/301 now have English book labels (Legend of the Seven Seas);
  model/texture bindings are guarded, with native scope recorded separately. Resource 0x314 now reads CRACK; 0x101 reads Clear Mirror / Still Water, from
  the traditional right-to-left idiom 明鏡止水. Exact live sign use/UV coverage
  remains unclassified. All 148 raw kind 4 atlases have an IA16 interpretation/contact review,
  with no clear Japanese captions identified. Reader-format verification and other
  image/encoding discovery remain. These counts are not
  remaining translation totals.
- **Language review:** terminology, transliterations and compressed wording need
  editing in context. Native-table draft coverage does not mean final prose.

## Validation backlog

Book-name scope is local/book-name-evidence/coverage.json.
Bakemaru and nine layout words are build/reader-validated. Native Book-list
readability and exact observed paths are recorded separately; special-name
visibility, longest-name use and additional Book states still need native review.
The broad kana queue is now empty. It excludes other encodings/copies/images
and does not establish whole-game completion.

Viewer/stat-panel scope is local/model-viewer-evidence/coverage.json.
Twelve fields are build/reader-validated. Native visibility, absolute placement and all call-site reuse remain unconfirmed.

Data-menu scope is local/data-menu-evidence/coverage.json.
Eight menu entries/three headings are build/reader-validated; native access remains unconfirmed.

Scene-selector scope is local/scene-selector-evidence/coverage.json.
Fifteen labels and their reader/event table are build-validated; native access/playback remains unconfirmed.

Bot-editor scope is local/bot-editor-evidence/coverage.json.
Eight fields/seven printf arguments are build/reader-validated; native editor access remains unconfirmed.

Developer-status scope is local/developer-status-evidence/coverage.json.
Nineteen fields/eight printf arguments are build/reader-validated; native tool access remains unconfirmed.

Developer-menu scope is local/developer-menu-evidence/coverage.json.
All eighteen labels are build/reader-validated; native developer access is unconfirmed.

File-action artwork scope is local/file-action-art-evidence/coverage.json.
The three labels are build-validated; live resource use remains unclassified.

Impact/sign native scope is local/impact-signs-evidence/coverage.json.
Source popup/lifetime proof and sign-atlas bounds do not establish all live uses.

Book-label native scope is local/book-labels-evidence/coverage.json.
Source bindings and complete-cache identity do not establish all visible model variants.

Ready banner native scope is local/ready-banner-evidence/coverage.json.
Six original full-texture initializers do not establish observed challenge gameplay.

Title-logo native coverage is recorded in local/title-logo-evidence/coverage.json.
The final static title is observed; wider animation/attract/versus branches remain QA.

Command HUD native scope is recorded in local/command-hud-evidence/coverage.json.
Source/pixel/reader proof does not establish visible command-menu branches.

Shared challenge-banner native scope is recorded in local/challenge-banners-evidence/coverage.json.
Source crop/overlay proof does not establish observed challenge gameplay. The CI4
inventory covers 249 original atlases, including sprites, icons and unused data;
it is not an untranslated count. Resource 0x131 now has three English file-action labels; its live use/context
remains unclassified.

Title mode/audio native coverage is recorded in local/title-options-evidence/coverage.json.
A full atlas cache match does not establish every mode, highlight or gameplay branch.

POWER badge native coverage is recorded in local/power-caption-evidence/coverage.json.
Shared resource identity does not establish every panel branch.

The ending reward banner needs actual ending playback. Caramela title coverage
is recorded in local/ending-rewards-evidence/coverage.json; the compact Gems menu
alias remains intentional. The Book species-ID50 literal now reads Bakemaru;
all three readers and ID/lookup logic remain intact. Native special-name
visibility remains unconfirmed. Native saved names remain unchanged data.

All 83 new credit fields remain build/reader-validated until actual ending playback
is observed. Review kana-based name romanizations, font fit and card animations.
The field/pointer/width proof does not establish ending gameplay coverage.

The shared shop/storage detail fields need review beyond exact offsets listed in
local/detail-panels-evidence/coverage.json. Native coverage is distinct from the
source/reader proof; unobserved values and empty/member branches remain QA.

The Collector trade branches need review beyond the exact offsets recorded in
local/collector-interface-evidence/coverage.json. Successful sales, equipment
return and multiple-bot/storage contexts remain untested.

A native save/quit/cold-reload round trip of a newly entered Latin name remains
to be tested. The File A Guria default and core reset path are build-validated;
the File B Palm default was observed on the preceding Latin checkpoint; this
build preserves those bytes.

The 60 earlier GB entries need native review except for offsets explicitly observed
in the GB operations evidence. The earlier missing-Pak panel was observed as English,
with an unresolved duplicate-copy identity. Hardware/transfer/error recovery
remain untested.

The 22 earlier minigame entries need native review except for exact offsets observed
in that release's evidence.

The 165 battle cries need native speaker/context review unless explicitly listed
in this release's evidence; source slot validation does not establish gameplay
branch coverage.

The 72 earlier inventory slots remain build/layout-validated; none was
reached natively in this regression check. Their code/format proof does not
establish runtime drawing or gameplay branch coverage.

Most full-game branches have not been played through. Review dialogue fit,
name substitutions, pagination, scrolling and event choices in a full playthrough.
Earlier release notes distinguish observed screens from build-only contexts;
training success, ghost/O-control paths, overflow/discard comparisons, uncommon
name lengths, late-game branches and hardware-specific features remain among
the outstanding checks. Verify new changes on exact-ROM cold boots and native
EEPROM saves; older-ROM savestates cannot establish compatibility.

The machine-readable audit is translation/remaining-work-audit.json. Its source
hash, exclusions and candidate offsets make the counts reproducible. It does
not claim a complete image/novel-UI inventory or an overall completion percentage.
