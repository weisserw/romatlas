# Review of file 0x1C2E5 (bank 7, CPU $C2D5, one byte, $60)

Script: c2d5_checks.py, orphans.py, callerless_checks.py (this directory). Static evidence only, except where stated.

**Exact claim tested.** The byte is code: a one-instruction RTS that belongs to neither neighbour. Alternative claim tested: it is generic data.

**Decisive evidence**
- Bounds are exact. $C2BA-$C2D4 is a live routine ending in RTS; $C2D6 is a live entry called from $C0EE and $C293. The byte is alone between them.
- No route into it: the words $C2D4 and $C2D5 occur nowhere in PRG in either byte order (this covers direct calls, jump tables and RTS-style tables); no relative branch in range reaches it; all indirect jumps resolve to tables or far-call ids that do not contain it.
- No reader found: the only absolute indexed operand within 255 bytes below it is $C26A, a 16-entry table read with Y 0-15 ($C263 cpy #$10). No immediate pointer pair falls in $C1D6-$C2D5.

**What this rules out.** A live entry through any decoded path, and a live data read through any decoded operand. It does not say whether the author's byte was an instruction or data.

**Constraints considered together**
1. Position between two code regions, with no gap at any other code/code boundary of this kind. Supports a remnant, not its type.
2. The value is the RTS opcode directly after an RTS. This is the pattern itself, not a second fact.
3. The ROM does keep dead code: 15 callerless blocks, 4:$8829 (RTS) and the immediates at 7:$F3C5, $F3C9, $F3D3, $F3D7. This shows dead code is plausible here.

**Is the standard consistent with accepted bytes?** Yes.
- The callerless blocks have what this byte lacks: several instructions, calls or branches that land on known instruction starts, balanced stack use, and exact ends.
- 4:$8829 is the closest match: a lone RTS that never executes, because LDA #$01 / BNE always branches. It is still the encoded fall-through of that BNE inside one routine, so its instruction boundary comes from its neighbour. $C2D5 follows an RTS and is no instruction's successor.
- 7:$EF39, $EF5E, $F3C1 and $F3CF are ordinary entries with direct callers, so they are no precedent.

**Strongest competing interpretation.** One unused data byte. This ROM has such bytes directly before a routine: 4:$A93C (before $A93D) and 6:$AE16 (before $AE17). Both follow the table they pad, which $C2D5 does not, so they weaken but do not refute the code reading.

**Remaining reason.** The code reading is the more likely one, but it rests on one byte pattern plus plausibility. No independent constraint separates a leftover RTS from a leftover data byte, and evidence-policy.md names an unreferenced return opcode as insufficient. The generic-data route also fails: the byte is not visibly non-instruction content.

**Disposition: unknown.** What would change it: a version or revision of the game with the same routine and a reference to this address, or original source. Neither is available locally. No further test on this ROM is known that could separate the two readings.
