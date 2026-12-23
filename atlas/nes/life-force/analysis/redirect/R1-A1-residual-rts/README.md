# R1-A1: the two residual $60 bytes (static, no new runtime)

Input: pass-001. Tool: `python3 census.py` (read-only); output: census.txt.

**Earlier disposition.** Unknown, because no reference exists and an unreferenced return opcode alone is not enough. That lack of a reference rules out a known entry. It does not rule out code. What changed here: the reference search is complete enough to test the data reading, and the surrounding idiom was counted.

**Claim.** 5:8220 (file 82480) and 7:EF6D (file 126845) are each a one-byte code region, `RTS`. Not claimed: that either is ever executed, or why it was left there.

| Constraint | 5:8220 | 7:EF6D |
|---|---|---|
| Left neighbour | `JMP $E3B8` at 821D, live | `RTS` at EF6C, live |
| Right neighbour | live routine 8221 | entry EF6E (no known caller) falling into live EF72 |
| Exact bounds | instruction boundaries on both sides | same |
| Branch, JSR, JMP to it | none | none |
| Absolute or indexed operand from 255 below to 1 above | none | none |
| Address or address-1 as a word anywhere in the ROM | none | none |
| Immediate pair building the address | none | none |
| Read in auxiliary runs | no | no |

- Only two `JMP (ind)` exist (D592, EF34); both take words from tables that are fully listed. No RTS trick exists: no PHA is left on the stack before an RTS.
- Split low/high tables were tested only by byte coincidence at distances 2-128 in data. Coincidences exist, as expected in 15 KB of data; none is at a known split table. This is the weakest negative.
- **Idiom, tail jump then RTS:** 546 absolute JMPs; 40 are followed by $60. In 39 of them the RTS is live, as the target of an earlier branch in the routine. 5:8220 is the 40th, with the branch missing.
- **Idiom, RTS then RTS:** 3 cases. In two (7:DF8D, 7:FC99) the second RTS is a live branch target. 7:EF6D is the third.
- **Dead code is normal at this spot:** EF55, EF59 and EF6E, all within 25 bytes of EF6D, have no known caller either.
- **Data reading:** banks 5-7 hold 201 other data islands. None is one byte long. $60 is 85 of their 15365 bytes (0.55%), so a stray data byte would rarely be $60, let alone twice.

**Competing readings**
- One-byte constant: needs a reader; none found by any form above.
- Padding or alignment: EF6D is not aligned, and the unreferenced filler elsewhere is $00 or $FF.
- Operand or tail of an instruction: both neighbours decode exactly up to and from the byte.

**Limits.** This is an inference. The byte counts are supporting evidence, not proof, and they come from the same decoder. Disassembly should review it independently and may reject it.
