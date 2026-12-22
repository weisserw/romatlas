# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 questions for redirect

- Fixed PRG slots [0,1,2,3]. [Graphics check](../analysis/c1/graphics.py) and [result](../analysis/c1/graphics.txt) test the three packed nametables, frame dimensions and 148 descriptor products. Physical [25717,28926) is contiguous terrain cells. Check whether these exact splits warrant refining structural labels. The terrain IDs and the extra frame at CPU $E440 lack complete gameplay interpretations.
- Compare the $98BF pitch and turn pointer table with ChooseCraftFrame. The two masks together account for the 24 entries including the repeated level pose. The greeting uses the last section pointer at $C118 (physical 16680) to select CPU RAM $0100, with an empty overlay at $C13A. The source has no reason to treat that RAM as more PRG.
- The isolated pair at $A0A0 (physical [8368,8370)) matches HUD columns but lacks a known reader. Compare DrawHudLabels and any indexed references to nearby bytes. The contact lookups around $A485 and $A48D overlap and may reuse velocity data. Check reachable frame indices before naming finer fields.
- Landing depends on the armed marker, player slot, approach speed and pitch. The forced scenario establishes the downstream path only. Natural play through the full approach, exact meaning of every overlay, title decoration and every sound variant remain open.
