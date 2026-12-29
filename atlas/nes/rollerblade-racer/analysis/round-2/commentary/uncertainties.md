# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2 • pass-002

[Prior review](../analysis/redirect/r1-fixed/review.md) and [source](source/game.asm). Fixed upper slots 14 and 15. Physical offsets include the header.

* Sole unknown $1D8E9, bank 14 CPU $D8D9, line 4833. The RAM trampoline tail jump leaves no return here and all sixteen split pointer pairs select elsewhere. A spare RTS and a spacer still fit. Reopen R1-return for an independently supported split pointer, stack return construction or distinctive repeated layout. Replaying the same selector domain cannot distinguish these.
* SkipWholeActorPiece (1918) and PartialIrqRestore (9692) now have static contracts. Neither has a known entry. The IRQ jump aliases RAM $00 with no established continuation.
* MoveActorX enters the BIT operand in MoveActorY (5179). ReadVoiceCommand (8931) index 18 would point at noteOwner+6. No installed handler or natural use inferred. Specific sprite identities, stage features, status text visibility and some grouped graphics and sound boundaries remain uncertain.
