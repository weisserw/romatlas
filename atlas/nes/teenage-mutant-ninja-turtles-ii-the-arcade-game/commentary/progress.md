# Pass-003 commentary handoff

The [prior copy](../analysis/round-2/commentary/) preserves pass-002, including instructions saved as plain text. Both fresh frozen inputs and source/mapping.json match the [current checkpoint](../maps/pass-003.json). All 1,949 previously classified records match in full. Generated assembly differs only by three lines introducing the manual byte. Reused the verified pass-002 edits with stable source anchors. The [review](review.json) now partitions 524,304 bytes into 1,950 reviewed regions and 3,085 reviewed units, including the header, all PRG and CHR. All unit names have definitions. No deferred ranges.

Checked long stretches between comments and the affected paths in the refreshed listing.

- [Frame selection](reading-after.asm#L17149) returns before [ByteBeforeRangeDispatch](reading-after.asm#L17168). This source-only name preserves the uncertainty of Manual Data at physical 90232. [DispatchRangeAction](reading-after.asm#L17177) doubles the one-based type. Four words point to AttackReturn. [Range checks](reading-after.asm#L17208) distinguish a selected action from the two carry-clear exits by Z.
- [Contact tests](reading-after.asm#L24850) restore health based on action state. [Another variant](reading-after.asm#L43101) restores it only if the sentinel survives. [Slot assignment](reading-after.asm#L47550) uses player frames and facing to pick a pointer and consumes one row byte per qualifying odd slot. [Heading changes](reading-after.asm#L43843) use comparison carry to turn modulo 32 before replacing velocity.

[Uncertainties](uncertainties.md) include exact row bounds, unconfirmed callers, three bank-sensitive calls and the authorized byte's structural role. No map, reachability or lead changes. [Fresh verification](verification.json) matched the input byte for byte. Refreshed the [reading copy](reading-after.asm) and confirmed it contains the final assembly verbatim. Final editorial acceptance pending.

## Final acceptance

[Editorial review](editorial-audit.md) complete. [Strict audit](audit.json) passed with 1,950 reviewed regions and 3,085 reviewed units. The fresh rebuild matched the input byte for byte. The sole Manual Data exception remains structurally unresolved.
