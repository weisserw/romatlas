# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 • pass-001

- PRG 6 dispatch selectors at [DispatchActionNibble](source/game.asm#L7251) and [DispatchHighNibble](source/game.asm#L8334) draw on the high four bits. Probe the words beginning at physical 50106 and 54472 against observed actor updates. The 16 possible indexes give a bound for testing, without establishing 16 populated handlers. Check initialization and masked writers before assigning a table extent.
- [StartMenuWindow](source/game.asm#L25374) sets X to 13 and A to zero before MapBankPair and the call to $DACD. Test the resulting [14,0,13,15] view from main mode 13. Similarly check [RunScene](source/game.asm#L25833) and PRG 1 [PrepareScene](source/game.asm#L2769). Follow mapper writes before claiming any downstream bank pair.
- PRG 8 has a supported tail including ResetTeamAllowances. Look at other middle and dual-window calls using A or Y equal to 8. The gap [65552,73634) is unresolved. No whole-window inference from the tail.
- The actor slots have a firm 11-byte stride from the indexed loops. Scene and selection code can reuse this space for shorter records. Scratch pairs and several control bytes also change meaning by mode. Statistic names describe arithmetic and grouping. Exact football rules, voice opcodes, candidate classes, and some layout choices remain tentative.
- Data review reused the byte patterns and boundary checks in [the investigation](../analysis/investigation.md), including mixed CHR-like rows and the sign-delimited sprite tuples. EmitSprites shows the stream format but identifies no single exhaustive table. Dense bit runs may have other uses. CHR slices organize physical planar tiles only.
