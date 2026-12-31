# Pass-001 editorial acceptance

The source and its inventory are reviewed against the unchanged pass-001 map and state. The [previous reading checks](progress.md) remain applicable. The [redirect review](../analysis/redirect/r1/review.md) changed the evidence for the following paths. Source locations are in [game.asm](source/game.asm). Existing line numbers were preserved.

* Lines 15222–15397 connect stage-zero behavior $41 to the four-entry directory, camera gate, timed patrol legs and state $82. Names now distinguish the leg timer, frame gate and volley threshold. The edited arrival confirms these handlers, without establishing a natural victory.
* Lines 24125–24140 and 24650–24673 distinguish the eight replacement rows from the complete quadrant groups. Scene nine has no qualifying material-E tile. The next single byte still admits competing code and data readings. No source label assigns it either role.
* Lines 24180–24403 identify the early higher-slot exit and the negative-page path around the coordinate refresh. A normal two-bit quadrant and the possibility of stale scratch are both explicit. The shot collision path, edit masks and cache extraction were checked against these limits.
* Lines 499, 6297–6338, 9914–9921 and 9960 now express the borrow digit relative to the money array and distinguish the saved layout selector from the sprite priority mask. Updated the per-unit CPU addresses for fragments that start inside a region while retaining their original bank views.

The [final audit](audit.json) accepted all 917 entries and 1,350 units, checked symbol definitions, verified a byte-identical rebuild and refreshed [reading-after.asm](reading-after.asm). The image SHA-256 is 4d5071d720cc02d5219671ed13e12ee503388b43d65c91fc51a3cc44e2e5b307. No known editorial gaps remain for the current source. [Remaining uncertainties](uncertainties.md) include physical [0x1F2CB,0x1F2CC). Whole-ROM classification remains incomplete.
