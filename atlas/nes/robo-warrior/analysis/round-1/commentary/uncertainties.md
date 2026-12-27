# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 structural questions

* The one-byte gaps at physical $1F691, $1F705, $1F77D and $1F7FD correspond to CPU $F681, $F6F5, $F76D and $F7ED in fixed slots [14,15]. Inspect DrawNormalParts, DrawVerticalParts, DrawHorizontalParts and DrawMirroredParts in source/game.asm. Both horizontal clipping branches reach the second INY after reading Y and X. The accepted path consumes tile and jumps beyond both increments. Test whether a shared post-Y rejection contract, with only Y consumed, restores the next triple exactly in all four orientations. Compare the expected instructions and flag liveness at the join against a one-byte filler hypothesis. Natural selection is a separate question.
* Physical $13D9B at $BD8B in [8,9,14,15] follows the return reached from $BD16. Look for another call contract or a return pattern at the boundary before the paired per-boss parameters at $BD8C. An adjacent return alone leaves a separator or data prefix plausible.

The branch and data boundaries above are in [the assembly](source/game.asm) at lines 6278–6370 and 23329–23730. Keep the physical offsets as the durable references when later edits move lines.

## Meaning and scope

* The stage names for boss behavior, shop, dark area, travel and ending describe the mechanics seen in code. Sprite IDs, exact enemy species, effect names and natural routes for each item and scene are not all known. Several zero-page and object arrays are reused between states. The symbols give the main local role. In particular, stage and boss timers can alias positions, counters and work pointers in different phases.
* MusicCommandVectors (line 6873) supports eighteen commands. The $ED case would read into code. PlayPitchRun can also read one byte past its twelve-byte pitch series. Neither edge justifies moving a structural boundary. StoreDemoPad looks like an input recorder, but targeting the switchable PRG window does not establish writable cartridge storage.
* The first-pass evidence for panel strides, pattern transfers and table consumers was reused and checked against the actual access forms. A directory's arithmetic continuation does not guarantee valid panel data. Tiles past the transfer spans, extra audio parameters, the small unreferenced direction group and uniform tails lack confirmed consumers. Their limits are marked in source. The direct and synthetic stack targets are interpreted statically. No new execution or unedited progression claim follows from this review.
