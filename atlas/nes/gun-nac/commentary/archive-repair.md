# Archive repair (2026-12-17)

## Diagnosis
The archive script stores the annotated source as references to the generated
baseline plus labels, constants and comments. It refuses new data literals. The
commentary renderer had spelled 177 rows of on-screen text as quoted strings,
while the baseline spells the same bytes as `.byte` numbers. The first such row,
in TitleText, stopped the archive.

## Edits
- `commentary/source/game.asm`: the 177 quoted `.byte` rows are now hexadecimal
  `.byte` rows with the same values, each marked `; ASCII text`. They are the title,
  options, staff roll, shop, story and ending texts. Nothing else changed: labels,
  existing comments, row boundaries and the line count are the same, so
  all source locations in review.json stay valid.
- `commentary/tools/apply.py`: the one statement that wrote quoted strings now
  writes the new form, so a later rendering gives the same source. The source was
  rendered with it, and `last-produced.sha256` follows.
- `commentary/review.json`, `commentary/editorial-audit.md`, `commentary/progress.md`
  and `analysis/handoff-commentary-final.md`: a short note on this repair. No
  review status, region or unit was changed.
- `analysis/current-audit.json`, `commentary/audit.json`, `commentary/verification.json`
  and the reading copy were refreshed by their own tools.
- `archive-options.json`: this document was added. The game object was kept.

The earlier files are kept locally in `analysis/archive-repair-backups/`.

## Verification
- A line-by-line comparison with the backup found 177 changed rows. Each new row
  decodes to exactly the old string.
- The rebuild is byte-identical to the original ROM.
- The strict editorial audit passes with 2130 regions and 860 units.
- The ROM, the frozen baseline, the map and the state are unchanged.
- A disposable test archive reported ok, exact_source, byte_identical and
  editorial_complete as true.

## Residual limitations
- The texts are no longer readable at a glance in the source. Their labels still
  name them, and the bytes are plain ASCII. The wording was deliberately not copied
  into comments, because the archive must not carry original data.
- The repair did not re-examine any interpretation. The open points in
  `commentary/uncertainties.md` still stand.
