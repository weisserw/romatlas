# Round 3 classification exception

The user explicitly authorized generic Data with Manual provenance and unknown meaning for the five single bytes below, waiving structural proof only for this batch. The saved state, current export and pass-002 each contained exactly these gaps among 976 regions. Offsets count from the beginning of the file, including the 16-byte header.

| Decimal offset | Length | Hex offset | 8 KiB PRG bank | Prior ambiguity |
|---:|---:|---|---:|---|
| 84610 | 1 | 0x14A82 | 10 | Drum path. A possible BIT skip overlaps the ordinary load and leaves its high operand behind. |
| 85016 | 1 | 0x14C18 | 10 | Effect path. The corresponding skip would also leave $07 outside the instruction. |
| 102220 | 1 | 0x18F4C | 12 | The attached probe jumps past a possible RTS. None of the recorded portal subtypes selects it. |
| 122497 | 1 | 0x1DE81 | 14 | The six passive handlers begin one byte later. The preceding jump bypasses this possible RTS. |
| 122618 | 1 | 0x1DEFA | 14 | Similar walkers end at the tail jump. The stacked item address resumes after this possible RTS. |

The [round 2 review](redirect/r2/review.md) explains the competing interpretations for R1-NOISE and R1-RET. The distinction between executable code and intervening storage remains unresolved here. The exception adds no evidence of execution, nonexecution, or a data format. The other 262,155 bytes retain their prior structural support. Keep these five bytes separate in any evidence-based tally. See the [pass register](progress.md) and [source notes](../commentary/uncertainties.md).
