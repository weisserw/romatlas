# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 • pass-001

See [investigation](../analysis/investigation.md) for physical evidence and [annotated source](source/game.asm) for local contracts. MMC3 upper slots are physical 14 and 15. Keep the following ranges unknown until redirect assesses them.

* File $1C33D, source line 1915. Compare the sprite tuple cursor at TryActorPiece with the scene renderer's four-byte discard. The known actor branches skip only two or three bytes and the previous instruction returns. Check whether an independent four-byte path has a supported entry state.
* File $1D8E9, line 4830. Test the RTS candidate against both handler columns and alternate return conventions. Class zero already has a separate empty handler.
* File $1FCD8..$1FCE1 inclusive, line 9685. Compare saved A/X/Y and the stack depth at ReturnFromSplit with the proposed partial exit. Inspect what code, if any, could occupy the $1000 RAM mirror. The preceding jump skips all ten bytes.
* MoveActorX enters the BIT operand in MoveActorY, line 5176. Both paths use the same low/high add. The overlapping LDY is an alternate CPU interpretation of already accounted bytes.
* ReadVoiceCommand, line 8928, can index one word beyond the eighteen supported destinations. No extension or natural occurrence inferred. Specific meanings of some sprite sets, stage features, status text visibility, and the internal divisions of grouped switched graphics and sound records remain uncertain.
