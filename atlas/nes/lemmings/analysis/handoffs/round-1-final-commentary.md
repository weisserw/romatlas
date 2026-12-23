# Handoff: round 1, final commentary and editorial audit

- Input: pass-001 (map unchanged) and round-1-redirect.md. Changed: comments, names, records. No byte changed kind.
- `commentary.py audit` passes: byte-identical, 669 regions, 307 units, editorial audit reviewed.
- Archive recipe: builds, renders the same source text, and the rendered source verifies byte-identical. No archive was written.

## Done
- All corrections and additions of the redirect handoff applied through analysis/scripts/commentary. Eight leads set to verified.
- Whole source and symbols.inc read once; fixes and accepted limits in commentary/editorial-audit.md.
- gameplay.md controls corrected; investigation.md updated; uncertainties.md rewritten with closed and open items.

## Differs from the instructions
- **Menu:** A, B and SELECT all act on the selected item, not only A. Code (bank 7 $C1D3, mask $E0) and a controller-only run agree
  (analysis/scripts/menu_buttons.py). START begins the level from any choice, as stated.
- **Digger on trap victims:** the write sets the table index to 6. It cuts the rise short only when pressed early; a late press goes back to
  that point. The late case follows from the tables and was not run.

## Open
- Explosions in tileset 1, a solved Mayhem level, the origin of the remaining leftover bytes, and the US/European difference.
- 533 immediates stay as numbers (distances, positions, counts, stub copies included).
- The coordinator's phase table in analysis/progress.md still says "in progress" for this phase.
