# Independent review: byte 0x3C254

Round 2 disassembly. Reviews `analysis/redirect/r1-a01/rejection-review.md`. File offset 0x3C254, page 15, CPU $C244, banks [-,-,30,31], value $60.

**Decision: accepted as Code, Static, confidence 0.75, label `UnreferencedReturn`. No claim that it is ever reached.**

## Facts checked again against the ROM

| fact | result |
|---|---|
| bytes | `D0 F6 60 | 60 | AD 56 00`: the loop and return of `ReadControllerPort` end at $C243; `AttributeByteOffset`, called from $C8F8 and $C925, starts at $C245 |
| address as a word | $C244 nowhere in PRG; $C243 once, across fields of the initial save image; $C245 only as the two calls plus two chance matches in tiles |
| readers | every address operand from $C145 to $C244 in native code is a call or the service table; no interpreter operand falls in that range |
| fills | all 21 Padding regions are $FF only; the small separators are $00 |
| doubled returns | `60 60` with the first byte in native code occurs six times: here, and before $C6A2, $C746, $C7FF, $C800 and $FD0A, which are all referenced empty routines |
| data in the kernel | service table, `InitialTiles` and `RandomMultiplier`, each with a decoded reader |
| Genghis Khan | archived unit table: 24-byte controller routine ends where the 51-byte attribute routine starts; no extra byte |

## Reasoning

1. The opcode value alone proves nothing, and the missing caller is neutral, because a reader is missing too.
2. The bounds are fixed on both sides by decoded routines, so the item is exactly one byte. Read as code, a one-byte item that is complete in itself is almost necessarily a return. Read as stored data, it could hold any value. $60 is therefore expected under one claim and a coincidence under the other. The redirect did not use this point; it is specific to this address.
3. The known one-byte data roles fail: fill and alignment use $FF and $00 here, a table field needs a neighbour with a reader, and Genghis Khan shows that neither neighbour needs the byte.
4. The remaining explanations, an empty routine and a doubled return, are both an assembled `RTS`. They need not be told apart for the classification.

Points 2 and 3 together make Code the only role with a concrete account. The policy bars a return opcode "on its own"; this decision depends on the interval, the readers and the surrounding block as well.

## Strongest objection

An unread `.byte $60`, such as an abandoned constant, would look identical, and nothing in the ROM can exclude it. The ROM does hold one unread byte elsewhere ($0C in the block before the vectors). The empty routines used for comparison are known because something refers to them, so they do not show how often an unreferenced one occurs. The archived Bandit Kings map left similar isolated returns unknown. A reviewer who requires a feature that strictly excludes stored data would reject. This objection lowers the confidence; it offers no reader, format or purpose for the byte, so I do not consider the decision materially ambiguous.

Reopen if another build, source text or a computed reference shows the byte being read as data.
