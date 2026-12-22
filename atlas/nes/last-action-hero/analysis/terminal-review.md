# Last Action Hero — structural decision at pass-002

The [first redirect](redirect001.md) proposed nine groups. The [second disassembly](handoff002.md) verified all nine, adding 28,807 classified bytes. The remaining r001-review question was reassessed in [redirect 002](redirect002.md). Its two candidate intervals are the entire unknown complement, with physical positions including the 16-byte header.

| Bank and CPU address | File offset | Bytes from preceding jump through next instruction | Role still possible |
|---|---:|---|---|
| 7 at $D70B | 63259 | 4C 76 D6 **60** A9 02 | GuideStageExit return or residue |
| 15 at $E593 | 124323 | 4C A3 83 **60** A2 3F | UpdateScrollEdges return or residue |

The first jump reaches StartStageDelay. That routine calls ClearStageSprites and returns. The second reaches MergeAttributeRow and proceeds through column processing to GatherAttributeRuns, which returns. Neither path falls through to the bold byte. A branch reaches GuideLeft immediately after the first byte. ResetSlotArrays starts independently after the second.

The comparison covered 702 canonical absolute jumps. Of 11 followed by a return opcode, nine had distinct incoming control flow at the return. Those nine jumps are at 8:BE81, 13:C33C, 13:C355, 13:C364, 13:C375, 13:C66C, 14:8A46, 14:9CF5 and 15:F104. Neither remaining site has a predicted return separate from the tail call. The two identical placements could reflect an earlier edit, but cannot establish their own independent template. No PRG word or split action-table entry supplies either address or its predecessor. This check does not rule out every computed address. The [rejection review](redirect002.md) explains the indirect vector, stack and data alternatives.

Leave both unclassified. Reopen for evidence of another entry producer, a matching independently established redundant epilogue, or a data consumer identifying one of these boundaries. Executing a return by setting the PC directly cannot decide its original role.
