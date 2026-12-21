# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### Round 1 redirect question

Correct the evidence attribution for physical [47481,47506), pair 2 [4,5,14,15] at $B969. In CycleFinishFrames the loop at $B90F indexes 24 pose numbers ($B969,Y until Y reaches $18) then shows pose $0C. Check the final byte separately. The current map's $B95A → $EE7E explanation applies to the three-byte fill in CoverCreditNames at [63865,63868), pair 3 [6,7,14,15]. Compare both disassemblies in analysis/c2 and c3. This concerns the evidence field, with no reason yet to change Data. The four unclassified gaps remain as in analysis/investigation.md. Check especially the same speed fallback reached at $9AEA by two unsigned comparisons in CheckPlayerPush. The preceding transfer at $9A52 has no demonstrated incoming edge.

The physical source references are [CycleFinishFrames](source/game.asm#L4153), [FinishPoses](source/game.asm#L4259), [CoverCreditNames](source/game.asm#L7703), [ReturnFromBalloonCheck](source/game.asm#L17290), [CheckPlayerPush](source/game.asm#L17300) and [ReversePushedBalloon](source/game.asm#L17373). The push test compares speed and side. The faster balloon and opposite direction cases both reverse it.

Stage and ability names reflect the gameplay notes and static control flow. Bonus target behavior, dialogue variants, second controller routes and ending variants were read statically and may have additional conditions. Shared scratch aliases, flags and visual effect names reflect local consumers. Scripted objects and balloon slots identify mechanical roles, with no claim about every frame's visible subject. Layout subtable boundaries, the audio stream tail, some room triples and the provenance of apparent foreign-format remnants remain uncertain. The phase-1 references, nearby consumers, repeated records and actual pointer or stride patterns were checked before retaining generic ranges. No new trace coverage claimed.
