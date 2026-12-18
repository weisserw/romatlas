# Commentary uncertainties

Baseline: pass-003. No suspected classification error is open. The two fragments suspected in round 1 (09:ABE4, 0A:916A) are code since pass-003.

## Boundaries caused by coincidental constants (harmless)

The map split blocks or recorded "pointer" evidence where two unrelated constants happen to form an address. These blocks are marked as
continuations: 00:9888, 04:8B00 and 8F00 (evidence only), 07:AC01, AC03 and B405, 08:87A9, 0E:C6BC, 0F:FB20, FE70, FEC8, FF00, FF01, FFF8.
Tables described as pointers that are numbers: 09:AD38 and 0B:A7E0 (velocities).
09:9587 and 0C:9588 belong together (group flag palettes); so do 09:AD38 and AD3E.

## Meaning not settled

- Loss screen (05:B341): settled by captures that the pieces are three objects thrown by the fans, not figures. What the objects are stays open.
- CHR pages $28-$2B, $3C-$3F and $7E: only the CHR viewer (menu state 6) can select them, and no located code starts it. Why the art is there is unknown.
- DebugFlags ($0617): what it does is known and was run (darker blue title, no random gates before computer passes and headers). Its purpose is a guess.

## Reachability, not meaning

Match states 3 and 4 (free look), menu states 6 (CHR viewer) and 7, the volley jump action, HighlightOffsideFoulFixed, ForgetLandingPoint and
about 30 library routines have no located caller. Their notes say so. R1-L02 found no computed jump that could reach them.

## Probable slips in the game itself (described as the code behaves)

From reading the code only, unless a run is mentioned.

- UpdateFoulScene: the 30-frame wait in the offside scene is inverted, so the fade starts at once (confirmed in a run).
- ReplaceDismissedA and ReplaceDismissedB: the second search tests X instead of Y, so a dismissed defender is replaced by forward record 13 or 2.
- FlashVictoryColor uses only two of its four colors.
- LeaveResultScreen also stores the minutes per half in the IRQ split variables. A run showed no effect on the title screen.
- FormationSweeper_Zones: records 16 to 18 and 32 to 34 hold $05 for position 5, which is not a zone; the fallback then gives a target far off the map.
- ComputerPassToTeammateB accepts a narrower range of angles than ComputerPassToTeammateA.
- Lineup screen (09:B1C1): exchanging a substitute swaps cards with the wrong entries: the goalkeeper, the other side, or bytes behind the array.
  Confirmed in a run: in a match an opponent's red card can move to an own player.
- The password entry screen and the knockout rounds overwrite part of the boot signature, so the next reset is a cold start and loses the options
  (confirmed in a run; the reset was entered by setting PC).
- CoverVacatedZones: after a handover the scan restarts at player 8, and if the ball is in zone $80 it does not seem to end. Not run.
- Sound event $AD with a parameter other than 0 would go on reading from a wrong address. No track uses it.
- InitClosePlay tests for song 1, which does not exist.
- FaceBall divides the wrong distance by 4. Both DOWN_LEFT loads are unreachable, so six facings remain.
- BounceBall has a branch that is never taken.
- MoveControlledPlayer tests for a falling ball, but the outcome is the same either way.
- ApplyPlayerGravity clears the low byte of the vertical speed twice and leaves the high byte.
- KeeperParries compares the skill with the constant 5 because it reads a code byte of Random9 instead of calling it.
- AnimateConfetti moves sixteen pieces, but InitMenu_Trophy prepares only the first eight (confirmed in a run).
- FinishGroupStage writes one or two teams past the 16 bracket slots; they are lost (confirmed in a run).
- QueueCountryCode starts with a table read whose result is not used.
- InitMenu_TeamSelect tests for match type 1 and then does the same in both cases.
- Reset writes $1010 to the PPU address 16 times; EOR #$00 was probably meant to be EOR #$10.
- Multiply16x16 (no caller) runs 15 steps instead of 16.
