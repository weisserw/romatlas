# Second review of file 0x1C2E5 (7:$C2D5, one byte, $60)

Own view first, from the ROM bytes, the source and evidence-policy.md; then compared with ../r1-a1/unknown-byte-review.md. Script: c2d5_independent.py.

## Own view
- **Bounds:** exact. RTS at $C2D4 ends UnpackRoomView; $C2D6 is a called entry.
- **Into the byte:** no word $C2D4 or $C2D5 in PRG, no relative branch, no fall-through.
- **Reading the byte:** one indexed operand comes within 255 bytes below it, $C26A. Its index is limited to 0-15.
- **Code reading:** a leftover RTS is likely. The only fact for it is the value, next to another RTS.
- **Data reading:** a stray byte. Nothing refers to it. It is not fill, which is $FF in this ROM.
- **Verdict:** unknown.

## Comparison
The r1-a1 review holds. Its facts were reproduced with a separate script and its conclusion follows. Four points it did not consider:

| Point | Check | Effect |
| --- | --- | --- |
| Hardware readers | The sample channel can read $C000-$FFFF without any CPU operand. The game writes only 0 to $4010, never writes $4012 or $4013, and never sets bit 4 of $4015 ($FCB5 builds at most $0F). Sprite DMA always uses page 2. | Two more kinds of reader excluded |
| One-byte routines | Four accepted routines are a lone RTS: 5:$9102, 6:$91AF, 7:$CD27, 7:$DC8A. Each is a handler in an inline jump table. | Shows that the author wrote empty handlers. It makes the code reading more plausible, but each of these has a selector and $C2D5 has none |
| Other return after return | The only other code boundary where a return directly follows a return is 7:$F5FE, the RTI used by the IRQ vector. | That one has a vector. No precedent for an unreferenced one |
| Data after a return | The table at 5:$8218 starts with $40, the RTI value, directly after an RTS. | A return opcode's value in that position can be data. That table has a reader; this byte has none |

## Rejection review
- **Claim:** the byte is a one-instruction routine or leftover RTS.
- **Decisive evidence:** no reference of any kind. This rules out a decoded entry or read; it does not say what the byte is.
- **Constraints together:** exact bounds, opcode value, other dead code and empty handlers in the ROM. They make a leftover RTS plausible. None would look different if the byte were stray data.
- **Strongest competing reading:** one unused data byte. The spare bytes at 4:$A93C and 6:$AE16 are of that kind, but each follows a table.
- **Generic data:** fails too. The policy needs visibly non-instruction content, and a lone $60 is not that.
- **Remaining reason:** evidence-policy.md calls an unreferenced return opcode insufficient, and nothing independent was found to add to it.
- **Not tried:** a read trace over whole missions. It costs about ten times normal speed, and a negative result would not separate the two readings.

**Disposition: unknown.** Another revision of the game or original source could settle it; neither is available here.
