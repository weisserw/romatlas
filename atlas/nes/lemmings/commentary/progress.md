# Commentary progress

Round 1 complete for all source, including the final editorial audit. Remaining ranges: none.

- Source: 247 code regions and 422 data, text, image and padding regions named and commented.
- review.json: 669 of 669 entries and 307 units reviewed; editorial_audit reviewed.
- Final pass: redirect corrections applied (leads R1-01 to 06, 09, 11), then one read of the whole source.
  Changes and accepted limits are in editorial-audit.md, open questions in uncertainties.md.
- Renamed: MINUTES_MAX_TENS to TEN_SECONDS_MAX, MAX_CEILING_Y to MAP_TOP_Y, largeOneShotTrap to
  toTriggeredTrap. The menu pointer sprites are now SPR_MENU_POINTER.
- Last verification: byte_identical true (verification.json), audit passed, archive recipe renders
  the same source and builds. Reading copy refreshed. No archive was written.

## How the source is made
commentary/source/game.asm is generated from the frozen before/ copy and hand-written notes in
analysis/scripts/commentary: s7a.txt and s7b.txt (bank 7), s6.txt (bank 6), fix.txt (operands),
detail.txt (notes inside long routines, both banks),
data.txt (data). symbols.inc is edited by hand. To change something, edit the notes, then run
from the workspace:

    python3 analysis/scripts/commentary/build.py
    python3 /root/romatlas/scripts/commentary.py verify .
    python3 analysis/scripts/commentary/arch.py      # archive recipe check
    python3 analysis/scripts/commentary/review.py    # summaries and line numbers

review.py sets every entry to reviewed, so run it only after reading what changed. It leaves
editorial_audit alone. Direct edits
to game.asm are lost when build.py runs again; editing it by hand is fine once the notes are
abandoned.

## Left as numbers on purpose
533 immediates (stub copies in every bank included):
pixel distances, screen positions, bit masks for tile position, loop counts, zero and one.
