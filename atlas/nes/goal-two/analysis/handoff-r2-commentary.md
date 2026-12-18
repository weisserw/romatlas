# Handoff: round 2 commentary

Phase complete. Input: pass-003. The map, analysis/state.json, input/game.nes and commentary/before are unchanged.

- Scope: new baseline from pass-003; notes carried over by physical range; R1-L07; second reading of the 13,776 instructions read only once in round 1.
- Verification: `commentary.py verify` ok=true, byte_identical=true. commentary/reading-after.asm was refreshed afterwards from the same source.
- Review: 3,222 of 3,222 regions reviewed, 2,258 units. Editorial audit pending.
- Record per bank, with error counts: commentary/progress.md. The round 1 tree is in analysis/round-1/commentary.

## R1-L07

Every item was checked against the code and applied. Three were adjusted:

| Item | Outcome |
|---|---|
| $05 zones | Applied, but the codes are in the sweeper table. The handoff said 4-3-3 because the formation names were rotated in round 1; they are corrected |
| QueueOverviewColumn, QueueOverviewRow | Inline notes already said this; the headers now say it too |
| WarmStart | Extended: $0610 to $063F is kept. A reset after the knockout rounds have overwritten the signature is a cold start (from the code, not run) |

No item was rejected.

## Most important corrections

- Formation names rotated (bank 6 tables, SwapWings routines, bank F swap lists); ReflectAlong and ReflectAcross swapped; BallAlong is 2Y - X.
- LaunchThrowIn was named ClearanceKick; RunOutAndClearA/B were named RunAtGoalA/B.
- FieldRole2_Support: defenders chase an opponent with the ball, not a loose ball. MoveControlledPlayer: the player runs by himself whenever no direction is held.
- Sound events for volume and duty were swapped. DrawMetasprite XORs the tile offset. PauseState values were misdescribed.

## For redirect (none affects classification)

1. Does exchanging a substitute in the lineup screen (09:B1C1) move a card to another player in a run?
2. Does the offside scene really fade at once (00:849D)?
3. Does a reset during the knockout rounds start cold?

No suspected classification error is open.

The stretches read twice in round 1 also contained a few errors, found here only where related code led to them. If the editorial audit samples,
it should sample those 161 stretches (commentary/notes/read-twice-r1.txt).

After changing notes, run build.py, review.py, verify and read in that order.
