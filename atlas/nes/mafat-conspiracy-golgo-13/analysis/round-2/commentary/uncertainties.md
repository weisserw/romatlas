# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 • pass-001

All file ranges below are inclusive and include the iNES header. See [the source](source/game.asm) by symbol and the [disassembly ledger](../analysis/investigation.md) for provenance.

* $00010–12 precede OpenTextGate. Compare the three following JMP gates with NullJumpSlot at file $1C08B, CPU $C07B, inside the fixed three-byte API. Both apparent null jumps encode the same destination. TargetStates also stores a null word at file $0B347 in slot four, showing a vacant-looking dispatch entry in a different format. Check whether the shared spacing, boundaries and other gates establish a reserved JMP slot without requiring a valid execution path to address zero. The phase table alone cannot prove that claim.
* $0FE88–0FFAD follows PaletteSets in physical bank 7. Compare aligned subintervals with fixed-bank movement, attack, removal and camera culling. Track relative branches separately from absolute call targets and compare the first and last partial instructions. A structural copy would not establish execution at its apparent original CPU address.
* $1C8AD precedes StayInStage. Check for a caller that must drop one saved byte. $1E407 lies between RasterSequence and Irq. Check beyond the last five-byte record for a separate return target. $1E5F0 precedes Nmi. Compare return paths and neighboring interrupt variants. $1EF5F separates StreamMapCell from ComputeColumnOffset. Check for references into the return independent of the preceding tail jump. Opcode shape alone leaves each byte ambiguous.
* Mode five has a menu and audio controls. The scene selector and text browser also exist, but an ordinary player route to them remains unconfirmed. Several class and effect names describe observable movement or drawing only. Stage lists, sound streams, scripts and pattern groups retain aggregate asset boundaries. Individual unused selectors, every tile’s game identity and the original authoring formats are unresolved.
* DispatchStripCommand writes into the banked ROM address window. The CPU destinations coincide with StripWriteAddresses, but storage as a mutable cursor is unproven. The instruction operands and backing bytes remain separate.
