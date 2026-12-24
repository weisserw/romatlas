# Commentary progress

Status: complete on pass-003. All 923 regions and 564 units are reviewed, and the final editorial audit is recorded (editorial-audit.md). Remaining ranges: none.

- Hand-written material: commentary/notes/ (ram.txt for RAM, constants and types; chr.txt; header.txt; bNN.txt per bank).
- `python3 tools/annotate.py apply` rebuilds source/game.asm from phase1-state.json (pass-003) and the notes. It refuses if game.asm was edited by hand, so change the notes, or merge hand edits into them first.
- `python3 tools/annotate.py gaps` lists unnamed targets and uncommented routines (all zero). `python3 tools/review.py` refreshes review.json from the notes.
- Then run `commentary.py verify`, `read` and `audit`. review.py leaves the editorial_audit entry alone.
- Open meanings and runtime results: uncertainties.md. The round 1 version of this directory is in analysis/round-1/commentary/.

Readability on this checkpoint
- Address-derived labels: 0 of 2572. The toolkit naming check, called on its own, reports nothing.
- Named routines without a comment: 0 of 545. RAM operands without a name: 0. Numeric ROM addresses in instructions: 0.
- Round 2 read the code of all 13 code banks again. Notes standing above the wrong code were moved. Uncommented runs of 45 or more instructions: 11, the same as before (reasons in analysis/handoffs/r1-commentary.md).
- Immediates: about 1660 symbolic, 3000 numeric. The numeric ones are speeds, offsets, timers, tile and colour numbers, masks and zeros.
- .incbin remains for the 128 CHR banks, the iNES header and unused fill.
- Songs, effects, metasprites, screens and dialogue are laid out by format.

## Archive repair
On 2026-12-23, after the audit, 237 text rows were respelled as hexadecimal bytes for archiving, with no change to comments, labels or assembled bytes. Current game.asm sha256: fe9a52dda1dbf3e3daeadf42f37407c61b1f4c02a9b7952ffacbc6037f7be473. See archive-repair.md.
