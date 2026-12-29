# Round 2 redirect handoff

- Input: pass-002 (byte identical, 131088/131088 classified, 0 unknown). ROM, maps/, state, commentary/ and toolkit unchanged.
- Classification leads: none. Text leads: R2-T1 to R2-T8, status ready, in analysis/leads.json with places, evidence and wording.
- Evidence: analysis/redirect/round-2/ (streams.py, rt2.py, one JSON per run).

| Lead | What the source gets wrong | Priority |
|---|---|---|
| R2-T1 | Clip sprites at the screen edges: the comments hide the wrong ones | high |
| R2-T3 | Extra-turn prizes keep the pad only if slot one is human; otherwise the player ends up on pad 2 | high |
| R2-T4 | Reel, firework and sign counts are loop passes, not frames (5 and about 2.5 frames each) | high |
| R2-T2 | ClearPatternTable1 can fill a page with $80 | medium |
| R2-T5 | Cursor image delay counts calls; with B the cursor moves five pixels, not four | medium |
| R2-T6 | The waiting Spot repeats seven frames, not eight | low |
| R2-T7 | A stopped channel can be read again every 256 frames | low |
| R2-T8 | Five small wording points | low |

## What was checked
- Comments against instructions in all bank 7 files except the search part of computer.asm, which round 1 covered. In banks 0-6
  the block descriptions and stubs were read, but clip contents and frame counts were not checked again.
- New in round 2 and found right: bank 1 stub range (run at $16, $50, $80, $81, $F0), burst sound and spark pairing, bank 7's
  own stub (no register value can start a stub with bank 7 at $8000, because such a start already has bank 7 at $C000), and the
  corrected operands in AdvanceTurn, VictoryScreen and DrawPlayerTypePanel. The last two groups by reading only.
- Doubt not confirmed: Start on the options screen might pause instead of leaving, because the television clip calls CheckPause.
  With PlayState 1, where a pause is possible, it left for the title in 4 of 4 runs with different timing. No lead.

## Classification review
Round 1's review still holds. pass-002 differs from pass-001 only in the PeriodTable boundary and the $FF fill after it, and
nothing found in this pass gives a new reader, pointer or entry. Its open points ($C8E5, $AE59, $B10A, $BBB3, the eight pieces
without a caller) have no consumer to trace. No classification question has a credible next test.

## Limits
- edge, rest and stubx call code directly; prizepad, reels and fire edit RAM. They show mechanics, not natural use. spot, cursor
  and clear used buttons only (clear also wrote PlayState with the value it already has).
- Times are from the emulator. The page filled in R2-T2 depends on timing and may differ on a console.

## Next
Another disassembly round is not justified. The text leads can go straight to commentary or final editorial acceptance.
Toolkit issues: none new.
