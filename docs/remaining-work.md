# What remains to translate

The decoded main native table is fully drafted in English: **4,049 text-bearing
records out of 4,115 total**. The other 48 are cut-message placeholders and 18 are
portrait-only commands. They are intentionally untouched. This is a count for
one table, not a whole-game completion percentage.

Separate catalogs cover 976 ordinary UI entries, 299 choice blocks and 12 bitmap
captions in four resources. The latest batch adds an 80-cell Latin name keyboard,
retains Katakana and romanizes the two defaults in both core and file module to Guria/Palm.
These are provisional romanizations. Existing player/bot names remain save data.

## Translation and discovery backlog

- **Other UI copies:** 44 exact original Japanese copies of already-known longer
  UI strings remain outside the translated allocations. They include repeated
  comparison headers/stats in other overlays. Trace callers, field widths and
  actual usage before translating; some may be unused or embedded suffixes.
  This scan excludes shorter and novel text, so 44 is a candidate queue, not the
  total number of untranslated UI strings.
- **Text embedded in images:** the inventory is incomplete. Known Japanese
  examples include the simulator's total-power headings and the opening book
  cover. Only 12 captions across four bitmap resources have been replaced.
- **Language review:** terminology, transliterations and compressed wording need
  editing in context. Native-table draft coverage does not mean final prose.

## Validation backlog

A native save/quit/cold-reload round trip of a newly entered Latin name remains
to be tested. The File A Guria default and core reset path are build-validated;
the new File B Palm default is observed in the final-ROM editor.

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
