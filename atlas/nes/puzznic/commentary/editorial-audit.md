# Pass-002 editorial acceptance

Reused the completed [review](review.json) and checked the [redirect findings](../analysis/redirect/r2-boundaries/findings.md) against the consumers in [game.asm](source/game.asm). The phase-1 baseline and fixed CNROM PRG context [0,1,2,3] are unchanged. All 651 entries have review credit. The 683 unit records cover 357 distinct names. The 157 regions without a separate unit are two-byte inline source arguments documented at their calls.

## Control and naming

All 1,698 direct calls, jumps and conditional branches resolve to source labels. Each direct subroutine target has a named unit. The operand scan found no raw hexadecimal memory operands. Checked the marked-pair filters, accent flag and type masks against the bits actually set and cleared. Named the flash sentinels and used the pair terminator at both list resets. In WriteChannel the APU register offsets are now distinct from the saved stream offsets in voice RAM. The mute test precedes the control write, and restoring pulse one after the overlay sets all four register bits.

## Boundaries and interpretation

* DrawBlockLegend packs at most eight type indices. The palette lookup uses the type, while the address and attribute tables use doubled row indices. Renamed the source table LegendTypePalettes, preserving DisplayCoordinates in phase-1 metadata. An unfilled row can retain an earlier index. No established read reaches the detached return after MakeTypeIcon. The other detached returns and grid fragments retain their entry caveats.
* FlashSequence now identifies the 24-byte marked-pair path and unexplained suffix. GravnicStageIndex distinguishes the move byte from the zero final field. No physical split was needed.
* DecodeSoundEvent saves the next duration or a redirect target. The static descriptor walk covers 4,109 bytes after six zeros and finds 37 releases and 15 redirects from 49 roots. Shared paths preclude treating the roots as disjoint records. The seven direct latch stores select only banks 0 through 2. Preserved all four CHR banks.

Updated source locations and corresponding review summaries. No deferred ranges. [Remaining uncertainties](uncertainties.md) concern entry and meaning. [Final audit](audit.json) checks the inventory, names and rebuild.
