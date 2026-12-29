# Rejection review: 0x3C254

The only unknown byte of the ROM. File offset 0x3C254, page 15, CPU $C244, banks [-,-,30,31], value $60. Primary evidence: [byte-c244.txt](byte-c244.txt), [refscan.txt](refscan.txt).

## Claims compared

| claim | content |
|---|---|
| Code | one `RTS` that the assembler emitted: an empty routine, or a second return after `ReadControllerPort` |
| Data | one stored byte whose value happens to be $60: a constant, a separator or padding |

Which of the two code forms it is, who called it, and whether it runs are separate questions. They are not needed for the classification.

## Earlier decision and what it rules out

Disassembly and commentary left the byte unknown because an unreferenced return opcode alone is not enough structure. That is right for the opcode alone. The missing caller rules out neither claim: a stored constant would need a reader, and there is none either.

## Decisive evidence

1. **No reference of either kind.** The word $C244 does not occur anywhere in PRG. $C243 occurs once, across two fields of the initial save image. No absolute, indexed or bytecode operand from $C144 to $C244 can read the byte; all matches are calls and the service table. The only address built from immediate bytes is $C167. Neutral between the claims.
2. **Exact bounds.** `ReadControllerPort` returns at $C243. `AttributeByteOffset`, which is called, starts at $C245.
3. **Everything around it is code.** $C000-$C980 is 2,433 bytes of hand-written native code without a gap. Only four intervals are not decoded instructions: three tables with a known reader, and this byte.
4. **No padding of this kind.** All 21 fill regions of the ROM are $FF. All 62 short separators are $00. None is $60. Routines in this block start at 30 odd and 27 even addresses, so nothing is aligned.
5. **The same form is used on purpose in the same kernel.** `RTS RTS` occurs six times in native code. The second one is an empty routine reached by a table or call in all five other cases ($C6A2, $C746, $C7FF, $C800, $FD0A).
6. **Genghis Khan has the same kernel without the byte.** 25 neighbouring blocks have the same order and the same lengths there; after its controller routine there is nothing. So neither neighbour needs the byte, and it is not a field of a shared structure.
7. **Later Koei kernels keep empty hooks in this area.** Nobunaga's Ambition II has seven single-`RTS` hooks after its palette upload, and Romance of the Three Kingdoms II has one that runs in ordinary play. Bandit Kings has one that its NMI handler calls.

## Constraints considered together

Items 3 and 4 remove each concrete data role that was found: constant (no reader), separator (wrong value), alignment (none used), field of a neighbouring table (none adjacent). What is left in both remaining explanations, an empty routine or a doubled return, is an assembled `RTS`, which is code. Item 5 shows that this kernel's author did write such routines.

## Strongest competing interpretation

A byte directive with the value $60, for example a leftover flag or patch byte, would look the same and would also have no reader. Items 5 to 7 are analogies: they show what the author usually did, not what this byte is. The five empty routines were recognised because something refers to them, so counting only them favours the code reading.

Archived titles disagree on this kind of byte. Bandit Kings and Gemfire, both from the same publisher, left lone `RTS` bytes unknown. Nobunaga's Ambition II, Boy and His Blob, Captain Skyhawk and Cybernoid accepted them as code. The Gemfire case is weaker: its byte lies between a native routine and compiled bytecode, not inside a gap-free native block.

## Result

**Supported proposal: Code, Static, 1 byte, confidence 0.8, no reachability claim.** It needs independent review by disassembly. The inference rests on the surroundings, not on the opcode.

If the reviewer decides that analogy is not enough, the byte stays unknown for this reason: nothing specific to this address separates an assembled `RTS` from a stored $60. No further test in this ROM would change that. Running the byte would only show what `RTS` does. Another build of this game, such as the Japanese one, or original source could settle it.
