# Investigation ledger

## Pass 001 (round 1, disassembly)
Bank n is a 16 KiB PRG bank. Addresses are CPU addresses in the bank's usual window.

| Area | Method | Outcome |
|---|---|---|
| Bank 7 code, bank 6 sound and title/ending code | Recursive traversal from vectors, RAM NMI targets and bounded dispatch tables | Code. 4,493 of 7,180 instruction starts were also observed; no observed fetch outside the static set or at another CPU address |
| Bank 7 $C8E2, $C9AF | Traversal ran past BEQ | Branch is always taken (follows DEC/BNE); the following bytes are tables |
| Bank 7 $D4F0-$D507 | Search for callers, branches, tables | Dead code; byte-identical to $D433-$D44A |
| Bank 7 $FEF0-$FF78 | Same | Unreferenced second copy of mapper and reset code |
| Banks 0-6 $BE50-$BFFF | Compared with bank 7 $FE50 | Reset/mapper stub copy, differs only at $FEAD (10 instead of 4); runs as $FE50 if that bank powers up at $C000 |
| Bank 7 $FAE7-$FB44 | Full decode | Damaged remains of an older mapper/reset stub; marked Code, dead |
| Level, tileset, music, sprite, screen data | Walked with each consumer's own format (analysis/scripts/formats.py) | Tiles without overlap |
| CHR banks $1E-$1F | Compared with PRG bank 7 $E000-$FFFF | 6,689 of 8,192 bytes equal: older program image, never selected, not executable; Data |
| Bank tails (labels BuildResidue*, StalePasswordText, StubGapResidue*) | Hex, decode, search for calls to live routines, search for runs from other banks | No code found. Banks 1-5 contain copies of preview and collision data. The rest has no identified structure; Data by inspection, not by a known consumer |

## Weaker points
- "No reference found" for dead code and residue rests on static search plus partial execution.
- Six music patterns (49, 57, 70, 76, 88, 94) are in the pointer table but no order list uses them.
- Metasprite44 has count 4 but only 2 records before Metasprite45 starts; effect on screen not checked. (Boundary confirmed in the redirect; no script uses it.)
- Not executed under trace: music start/stop routines, level loader, some skill/trap handlers (0 observed fetches is noted in each region's evidence). Tracing was windowed, so several of these did run. (Superseded: level loader, song start and trap handlers were traced in the redirect.)

## Leads for later (1 and 2 closed by the redirect, 3 open)
1. Trigger climb-over (state 12), swing trap (20) and class-8 hazard (21).
2. Trace one level load and one song start to raise observed coverage.
3. Compare with a PAL dump, if the user has one, to settle the region.

## Round 1 redirect
Records: analysis/redirect/r1-open-questions/ (plan.md, result.md), leads R1-01 to R1-14.

| Area | Outcome |
|---|---|
| States 12, 20, 21, trap kind 2, level loader, song start | Observed; closes leads 1 and 2 above. Kind 2 is a collapsing floor, not a deadly tile |
| Bank tails 0-5 | Every byte has a source except the last 104 of bank 5. The entry "No code found ... rest has no identified structure" above is superseded for these banks |
| Bank 6 and bank 7 residue, stub gaps | No code at any alignment; origin unknown |
| Older image in CHR | One menu block older than bank 7 |
| Metasprite44, unreferenced patterns | Boundaries confirmed |
| Region | US 1992 well supported by text and sources; no dump comparison (lead 3 stays open) |

Observed instruction starts: 494 more than in observed-prg-offsets.json, listed in new-observed-offsets.json.

## Round 1 final commentary
- The map and state.json did not change. The redirect findings are now in the source comments; see commentary/editorial-audit.md.
- Main menu: A, B and SELECT all act on the selected choice, START begins the level from any choice. Code at bank 7 $C182-$C20E, confirmed with controller input only.
- Static reading added here: a queued digger sets the trap height-table index to 6, so it cuts the rise short only when pressed early. The redirect runs covered the early case.
- LemmingTrapSwung stays inside its 24-byte table because the walking step in the trigger tick advances the animation by one frame.
