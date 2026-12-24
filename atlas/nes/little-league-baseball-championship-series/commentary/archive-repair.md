# Archive repair (2026-12-23)

## Diagnosis
scripts/archive.py stores the commented source as references to the frozen phase-1 baseline plus editorial tokens. The baseline spells all
data as hex bytes or `.incbin`, so it has no text literals. The commented source showed 361 `.byte` rows with quoted ASCII, which the recipe
refuses ("unrepresentable source edit in bank1.asm"). No other construct in the source tree was refused.

## Edits
| File | Rows respelled | Content |
|---|---|---|
| bank1.asm | 93 | team names, menus, positions, substitution labels |
| bank2.asm, bank3.asm | 3, 4 | continue prompt, power analysis headings |
| bank4.asm | 244 | roster records, ordinal endings |
| bank5.asm | 17 | round titles, mode menu, password screen and alphabet, speech |

- Each row now lists the same values as hex. Labels, existing comments and line numbers are unchanged, so review.json needed no change.
- Short interface labels have an end-of-line reading aid. Roster names, the password alphabet and the speech have a format note only.
  Their wording can be read from the restored bytes as ASCII; it is deliberately not repeated in comments.
- In string lists the first two bytes are a screen position. The quoted form had shown some of them as letters; the aids now say so.
- commentary/tools/strings_to_bytes.py makes this change. v.sh runs it after cm.py and units.py, so a later render keeps the repair.
  units.py must run before it, because it compares the source with the plain render.
- archive-options.json: this document added; the game object is unchanged. Its release year, 1990, agrees with analysis/gameplay.md and
  with a fresh search (Wikipedia, TCRF, Giant Bomb).

Originals of every edited file are in analysis/archive-repair-backups (local only).

## Verification
- An independent comparison decoded all 361 changed rows, old and new: equal values, and no other line differs.
- The notes, rendered in a scratch copy with the updated tool order, reproduce the repaired source and review.json exactly.
- `commentary.py audit`: ok, byte-identical, 1521 regions, 1018 units, editorial audit in place.
- ROM, frozen baseline, phase-1 state and before/ have the same hashes as before the repair.
- The archive script was run against a disposable destination: ok, exact_source, byte_identical and editorial_complete all true.

## Limitations
- The editorial audit of round 3 still stands on its own limits (editorial-audit.md). This repair reviewed only the changed rows and
  adds no review credit.
- Roster and speech rows are less readable in the listing than before.
