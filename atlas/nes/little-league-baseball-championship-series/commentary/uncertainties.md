# Commentary uncertainties

## Meaning unknown
- State 28 (LastScene_Init): no code writes it. State 29 is only a marker inside SpeedGame_Run. Named by mechanism.
- Data without a reader: 4:9620, 6:972C, 6:A7AD, 6:ADE2, 0:AE00, roster bytes 7, 13, 15, pitching bytes 4 and 5, 5:A3B2.
- Text without a reader: 1:A2CE, 1:A4CD (Japanese wrong/correct), 5:ACB0. Label tiles 2:B801 were not decoded into words.
- RAM without a reader: $0505, $0506, $051A, $052A, $064C.
- Layouts 10, 13 and 16, and CHR bank 25 (named only by split record 5), have no user found.
- Routines without a caller: listed in analysis/investigation.md. 0:AC55 purpose is unclear.

## Meaning inferred, not proven
- PlayerFlags bits 2-6 are named from the computer manager's use of them only.
- "Pressure" and "recovery" as the sense of roster byte 11 and pitching bytes 6 and 7.
- Computer pinch-hitter rule at 5:A666 compares the batter with the other team's pitcher; probably an original mistake.
- 4:ACF3: if no runner matches, the batter object's speed is changed. Whether this can happen was not tested.
- Why a tied simulated game is thrown away five times in eight (7:F0ED); UmpireBanners tile pairs.
- Pause seems disabled by an all-zero table (PauseAllowed).
- Fielder role names and the pictures' names (victory, defeat, champion, parade) come from selection logic and the rendered tiles.

## Corrected phase-1 readings
- CHR: sprites use PPU $0000 and backgrounds $1000 (PPUCTRL is set to $90), the reverse of the phase-1 description.
- Object 13 is the field umpire, not the ball. The fourth byte of an animation record is its number of steps.
- 1:A967 is the password character table; its reader is at 1:A8A7, indexed from the character code.
- 1:8A60 and the other layouts are now named by the screen that selects them.
- Uniform $FF areas are plain fill, not copies.

## Open after the round-2 recheck of banks 6 and 7
- 7:DD94: the wall test at the landing point gives nonzero for every wall state; CatchExpected is named by its effect.
- 6:96FB: Tmp4 holds a running time or a map coordinate when it is compared with $1E.
- 6:AE04: back-up role $0C stands to the right of second base but takes over home.
- 6:8983: RunnerTimeLeft is in the unit of the throw estimate; its relation to frames was not measured.
- Probable original slips, by reading only: 6:8288 (missing slot offset), 6:A3FF (AND with Tmp4), 6:A5D3 (reversed role choice),
  6:AB83 (foul test that cannot succeed), 6:8091 (ready state that never lasts), 6:B1EB (unsigned speed test).

## Open after the round-2 recheck of banks 0 to 5
- Roster bytes 7, 13, 15, pitching bytes 4 and 5, 4:9620, 5:A3B2, 0:AE00, 6:972C, 6:A7AD and 6:ADE2 have no reader; no copy of 6:972C, 6:A7AD, 6:ADE2 and 5:A3B2
  was found in another bank.

Settled in this pass: 1:93EE is a leftover of a menu song of bank 0. Bit 5 of FieldCollision is set in no entry. The only song bytes that no track
reaches are 0:A77F-A785.

## Settled by the round-2 redirect (applied in round 3)
Answers and runs: `analysis/redirect/r2-b/findings.md`. 7:EED3 (the walked batter of a simulated game never reaches base), 2:BBE5 (the picture is
destroyed, only a reset helps), 4:AB98 (energy goes to roster slot 0), 1:AC37 and 6:B5EB (BounceSpin is always 0 when read), 0:B2BE (two rolls),
0:ACF2 (the demo can pick one team twice), 5:9DC3 (label drawn in the second side's place), 5:A75C (the entry after the six is 0, animation 0).

## Left by the round-3 editorial audit
- UmpirePlaces was described from the index arithmetic at 5:A767; the resulting places were not compared with the picture.
- LeapMode 3 is compared at 6:A9CD, but none of the eleven stores to LeapMode writes 3.
