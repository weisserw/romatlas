# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

Physical file offsets include the 16-byte header and use half-open hexadecimal intervals. See [current listing](source/game.asm) and the [predecessor ledger](../analysis/r1/predecessors.tsv). Read addresses under their page contracts, including the fixed high pair [14,15].

| File range | CPU and effective slots | Boundary question for redirect |
|---|---|---|
| $00240..00241 | $8230 [0,1,14,15] | PulseBoundary, line 1028. A return already ends the pulse restoration. Compare single-byte table exits like HoldEnvelope with the envelope and voice exit words and test for an independent alternate target. |
| $16251..16254 | $A241 [10,11,14,15] | AimBoundary, line 14822. The view-change tail precedes a possible JMP to ClearSnowSlot. Compare ReleaseIndicator and other disposal paths. Check for a separate return contract or an alternate branch, including stack effects. AbortActor pops the helper return on removal, so that mechanism alone does not enter this gap. |
| $1EF63..1EF66 | $EF53 [10,11,14,15] in mode nine | PanelBoundary, line 20261. The timer reset returns immediately before a possible phase increment and return. Compare panel sequencing and shared advance tails, including the two sides of the completion sign test. |
| $1EFC5..1EFC6 | $EFB5 [10,11,14,15] in mode nine | RoundPanelBoundary, line 20334. A tail transfer to DrawSnowPanel precedes a return-like byte. Test whether any phase word, separate path or alternate stack continuation can reference this byte. |

None has an ordinary incoming edge in the current walk. These comparisons are questions, not new structural proof. No claims about unused code or original linker intent.

RAM aliases are contextual. The same storage holds a pressure gauge, a clock or judging fields in different events. Scratch names describe common roles, with many temporary lifetimes shorter than a routine. Animation identities, exact sound names, detailed course themes and some flag combinations remain uncertain. The controls and slot mechanics are inferred from consumers and state transitions. The limits of callers supplying event or stream codes are not generally proven. In particular TerrainHandlers has five words despite a three-bit mask, and EffectCommands and MusicCommands have eight secondary entries each. Do not extend those arrays from comparisons alone.

Small records were checked against their consumers and neighbors. ScoreTextDelays at page 5 $AD65 is read through the biased $AD5F,Y lookup from score six upward. CloseBoxOffsets is indexed from the previous byte and its valid cursor set is less clear. ParkTransitionBytes and PressureGap lack established readers. Larger packed material such as the late stream banks, course data and sprite components retains binary spans with the supported field order and base names explained at use. A recognized directory does not establish every internal asset boundary. CHR names are physical slice indices independent of current mapping.
