# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 structural questions for redirect

The six entries below remain Unknown. Their review credit covers the explanation of ambiguity only. All offsets include the iNES header. See the [previous reference search](../analysis/investigation.md) and [annotated listing](source/game.asm).

| File byte | CPU view | Evidence and discriminating test |
|---|---|---|
| $02DB7 | $ADA7 in pair 0 | [AfterDoorTransfer](source/game.asm#L1619) follows a tail jump to SetActorAnimation. Compare the corresponding door and street transitions and check for a split low/high handler that enters exactly here. |
| $16916 | $A906 in pair 5 | [AfterHallReturn](source/game.asm#L6138) duplicates the actual return at $A905. Compare the standalone no-op callbacks IgnoreIntroSkip and IdleEncounter against the scene initializer and timer pointer tables. A second empty handler and a stray byte still compete. |
| $175F8 | $B5E8 in pair 5 | [AfterResultsTransfer](source/game.asm#L7768) follows an unconditional RestartScene. Distinguish the timed target $B5E0 and the inventory target $B5E9 from any proposed entry one byte earlier. |
| $1D6AC | $D69C fixed | [UpdateRoutePose](source/game.asm#L11984) and [AlternateRoutePose](source/game.asm#L12047) are nearly identical. The final failed test in both goes to $D6BC. Compare their exact displacements and return ownership. The first chain has a plausible redundant terminator but no fallthrough reaches it. |
| $1E156 | $E146 fixed | [AfterLayerTransfer](source/game.asm#L13549) sits before RetireActorFromA. DrawActorLayers saves X on the stack and jumps to the restore at $E14B. A plain return at the isolated byte would not balance that stack. Check whether any independent callback enters without the saved index. |
| $1E5D1 | $E5C1 fixed | [AfterStopTransfer](source/game.asm#L14232) follows a tail jump to StopActor. Actor behavior four points to $E5B9, not the isolated byte. Compare sibling animation handlers and look for a separate one-shot hook or matched trailing return convention. |

The three fixed-bank examples are visible with either lower pair. A failed search for a direct call does not prove a data role. Each proposed redundant epilogue still needs structural support beyond being a legal return opcode.

## Other interpretation limits

- [QueuePeriodicPalette](source/game.asm#L14241) runs an index around three positions but AppendDisplayByte only stores A and increments X. A still holds the length three. The loop emits three equal bytes, with no load from the two nearby color-like triples at file $1E618. Their use remains uncertain. The earlier palette rotation description overstates what the instructions establish.
- [AddItemReward](source/game.asm#L15150) propagates carry through $049C and $049D. Elsewhere those bytes are the first two completion flags. Whether a naturally selectable reward can produce overflow is unresolved. The observation does not by itself challenge any code boundary.
- [CheckStreetAxis](source/game.asm#L15626) restores Y and its flags before returning. Its caller intent remains unclear. Some pose, tool and audio cue names describe the context where a pointer is used. They do not identify original source names or prove that every static handler is reached.
- The scene, text, map, sound and CHR spans preserve their physical identities. Several internal record boundaries, instrument assignments, tile identities and exact menu terminology remain unresolved. Uncertainty about these finer semantics does not require treating the surrounding structures as missing review.
