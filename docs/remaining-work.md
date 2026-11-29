# What remains to translate

The decoded main native table is fully drafted in English: **4,049 text-bearing
records out of 4,115 total**. The other 48 are cut-message placeholders and 18 are
portrait-only commands. They are intentionally untouched. This is a count for
one table, not a whole-game completion percentage.

Separate catalogs cover 1,048 ordinary UI entries, 299 choice blocks and 12 bitmap
captions in four resources. The latest batch translates 72 inventory entries in
four linked modules, closing 40 longer-copy candidates and 32 short/fullwidth
labels that the previous scan did not count. The 80-cell Latin keyboard and both
Guria/Palm default pairs are retained. Existing saved names remain data.

## Translation and discovery backlog

- **Other UI copies:** four exact original Japanese copies remain in this scan:
  Stars at 0x99C20, GB Link at 0x20BF1C, and character selection/confirmation at
  0x228188/0x2281A4. Trace their callers, usage and field widths before changing
  them. The scan excludes shorter and novel text, so four is an audit queue,
  not the total number of untranslated UI strings.
- **Text embedded in images:** the inventory is incomplete. Known Japanese
  examples include the simulator's total-power headings and the opening book
  cover. Only 12 captions across four bitmap resources have been replaced.
- **Language review:** terminology, transliterations and compressed wording need
  editing in context. Native-table draft coverage does not mean final prose.

## Validation backlog

A native save/quit/cold-reload round trip of a newly entered Latin name remains
to be tested. The File A Guria default and core reset path are build-validated;
the File B Palm default was observed on the preceding Latin checkpoint; this
build preserves those bytes.

The 72 newly translated inventory slots remain build/layout-validated; none was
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
