# Time Lord manual classification exception

The user explicitly authorized generic Data with Manual provenance and unknown meaning for only the two residual physical file ranges in pass-001. The exact decimal [offset, length] pairs are [[5719,1],[8734,1]], including the iNES header in the offset origin. The saved store, exported map and frozen pass-001 map each left exactly these two bytes uncovered. The effective 8 KiB PRG slots are [0,1,2,3].

| Lead | File offset | CPU address | Preceding transfer | Next selected handler |
| --- | --- | --- | --- | --- |
| R1-01 | $1657 | $9647 | $9644 JMP $B413 | $9648 |
| R1-02 | $221E | $A20E | $A20B JMP $FE3A | $A20F |

Both values are $60. Each jump bypasses the byte. Neither an independent entry for an RTS nor a data consumer was established. Comparable tails sometimes abut another handler directly. The [rejection review](redirect/r1/review.md) therefore leaves an orphaned return and a non-code remnant plausible at both positions. No assertion of padding, execution, reachability or specific use follows from the exception.

Pass-001 accounts for 131,086 evidence-backed bytes, comprising 35,195 code bytes and 95,891 other bytes. The two additional Manual Data bytes are an administrative classification only. See [progress](progress.md) for verification and the final handoff.
