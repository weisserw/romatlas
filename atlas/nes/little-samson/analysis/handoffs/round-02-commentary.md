# Round 2 commentary handoff

**Status:** finished, including the final editorial audit. **Input:** `maps/pass-004.json`; the map was not changed.
**Verification:** `commentary.py verify` byte-identical, `commentary.py audit` passed, reading copy refreshed.

## Done
- Round 1 commentary kept in `analysis/round-01/commentary/`; notes and review credit carried over to pass-004.
- RD-001, RD-003 and RD-006 to RD-012 applied and set to verified. RD-008 rests on the redirect round's search, which was not repeated.
- Editorial pass over the whole source. What was read in full, by first rows or only by heading is in `commentary/editorial-audit.md`, with the kinds of defects fixed.
- `archive-options.json` written with the document lists: all handoffs are included, the five Markdown files of the round 1 copy are omitted.

## For the coordinator
- `archive-options.json` still needs the NES `game` object (title and description, with a checked release year).
- `analysis/annotations.json` and `analysis/current-audit.json` were not produced: the workflow documents name them but define no contents, and the archiver takes them only when present.
- The audit first rejected six upper-case names containing FADE, FACE or DEAD as addresses. They are ordinary words; the constants were reworded, and TK-004 in `analysis/toolkit-issues.md` records it.

## Unresolved
See `commentary/uncertainties.md`: data and variables without a known reader, the picture of `LedgeUnroller`, the role of `CreepingWall` in play, and four apparent oversights in the game code that were not observed in play. No new leads.

## Do not assume
- The audit checks inventory, marks, names and the rebuild. It does not judge explanations, and the review marks are set by `apply.py` when notes exist.
- Few descriptions were checked in the running game. Many animation numbers, timers and positions are plain numbers.
- After the fixes the source was checked by search, not read again from the top.
