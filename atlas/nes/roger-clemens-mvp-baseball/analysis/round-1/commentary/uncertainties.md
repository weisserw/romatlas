# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The five physical singletons below remain unknown. Each is $60 immediately
after a tail JMP and before a distinct continuation or handler. For redirect,
compare the stack contracts and encoded entries against independent occurrences
of this layout, including split handler tables and branches into shared returns.
The source notes give the exact boundaries. An opcode match alone cannot
distinguish a detached epilogue from residue.

|File|Source|Preceding path|Next path|
|---|---|---|---|
|$07FC9|[pair 1](source/game.asm#L2202)|DrawBottomMarker jumps to the composite renderer|SwapBattingSides|
|$14EC7|[pair 5](source/game.asm#L9349)|PrintGamesBehind jumps to the shared string writer|PrintWins|
|$1923E|[pair 6](source/game.asm#L15364)|ReleaseWaitingRunner jumps to hit credit|HoldAtBase|
|$1A13F|[pair 6](source/game.asm#L17010)|RecordRunnerOut jumps to the tag-slot update|ScanNextForceCandidate|
|$1CD5B|[fixed](source/game.asm#L20489)|TickAudioThroughBank jumps to the pair restore routine|OpenFlagSequence|

The standings and series fields, roster status bits, close-play variants,
CPU strategy and sounds are interpreted from readers and writers. Exact
baseball rule names, some action identities and the reason for particular
thresholds remain tentative. A lookup label names an operand base, which
can precede its first used byte. Static tables and tile storage do not
establish that every member is used. CHR groups reflect physical storage.
Some PRG tails and packed streams have unresolved internal divisions.
See [investigation](../analysis/investigation.md) for reachability and
[scenarios](../analysis/scenarios.json) for artificial state caveats.
