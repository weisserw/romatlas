# Pass 003 interpretation limits

[Round 1 questions](../analysis/round-1/commentary/uncertainties.md) · [Redirect comparisons and experiments](../analysis/redirect/r01-tails/result.md) · [Pass 003](../analysis/progress.md)

The matching frame setters and equal selector lengths support [RoutePoseSpareReturn](source/game.asm#L12078) at file $1D6AC as static code. Nothing shows entry at $D69C. The final mismatches both branch to $D6BC.

The [batch exception](../analysis/manual-fallback.md) assigns five isolated $60 bytes to generic Data with Manual provenance. Their original roles remain unknown. Each can encode RTS or be an inert remnant. The [boundary comparisons](../analysis/redirect/r02-boundaries/result.md) establish neither interpretation. The [reference scan](../analysis/redirect/r01-tails/check.txt) found no dispatch or split setter supporting entry. An independent callback, computed continuation or complete parallel routine predicting the same slot would change the assessment. Do not infer a general trailing return convention from the pose example.

| File offset | CPU view | Limit of current evidence |
|---|---|---|
| [$02DB7](source/game.asm#L1627) | Pair 0 $ADA7 | The door jump bypasses it. A sibling at file $02E55 continues without a spare return. |
| [$16916](source/game.asm#L6166) | Pair 5 $A906 | The hall returns one byte earlier. Another scene starts one byte later. A separate empty handler is possible. |
| [$175F8](source/game.asm#L7798) | Pair 5 $B5E8 | The timer enters at $B5E0, which restarts the scene. The inventory target is $B5E9. Other returns after restarts have independent exits. |
| [$1E156](source/game.asm#L13590) | Fixed $E146 | The layer code must restore X. The proposed split literal instead supplies a frame address and actor Y. |
| [$1E5D1](source/game.asm#L14273) | Fixed $E5C1 | Other jumps to StopActor have no spare return. A separate hook remains unsubstantiated. |

## Other interpretation limits

- [CheckStreetAxis](source/game.asm#L15670) preserves the unsigned comparison in carry. No caller establishes its use.
- [QueuePeriodicPalette](source/game.asm#L14283) emits three copies of $03. The adjacent color-like triples have no known reader.
- [AddItemReward](source/game.asm#L15193) extends carry into city flags. The full set of distinct awards totals 7,890 from zero. Whether duplicate awards can accumulate remains open. The [ending amount](source/game.asm#L4437) is part of the background. The edited ending run does not show an earned score.
- The third string's role and the zero word at offset eight in each [item record](source/game.asm#L4500) are unclear. Other open details include internal scene and text boundaries, instrument assignments, tile identities and original names for tools, poses and cue pointers.
