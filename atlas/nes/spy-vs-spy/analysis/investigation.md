# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 • Structural results

No inherited IDs or rejected leads. All five local investigations below verified structurally. No outstanding structural ranges or rationale for replay.

* Vectors. Physical $800A..$800F names NMI $8066 (save registers, service PPU/APU, return), reset $8000 (VBlank waits, RAM/stack setup) and IRQ $FFC7 (RTI). NROM [0,1,2,3] maps CPU minus $7FF0 into the image. [Static discovery](static1.py) with use_observed=false and max_instructions=16000 produced [7914 instruction boundaries](roots1.json) covering 16263 bytes. Seven indirect diagnostics, no final budget stop. Default 1000-instruction sample was truncated.
* Computed calls. [Supplement](sup1.py) follows saved-register, doubled-index word loads into $5E/$5F, JSR to JMP ($005E), then skips the trampoline after RTS. Caller/table/count in hex addresses and decimal sizes: $8DAA/$8DAE/4, $8F59/$8F65/17, $91F4/$91F8/29, $C9EF/$C9F3/4, $CCAE/$CCB5/4, $D196/$D1B1/8, $F277/$F27B/14, $F2C2/$F2C6/10. Nested $91F4 emerged within display handlers. Each directory abuts its first routine. The four-way cases use $8990 cardinal conversion and symmetric coordinate arithmetic. Display handlers share command arguments and PPU state, nested entries step backward by JSR widths into repeated pattern drawing. Audio handlers share the channel loop and write matching APU register groups. AI handlers read/write $041B or $041C and reuse targeting helpers. Shared RTS slots, alternate entry points and actual handlers agree with each table edge. No assumption all indices occur naturally.
* Isolated wrapper $856F..$857D saves X, selects both actual player offsets in succession, calls $85AE (independently called at $EE93 and $F019), restores X and returns between two separately entered routines. No caller claimed. Combined direct closure with the dispatch handlers adds 1406 instructions / 2952 bytes. All paths agree on lengths and successors, no overlapping starts or unofficial opcodes. The $DFFF operand crosses into bank 3.
* [Data review](map1.py) examined every intervening range for references, immediate addresses, patterns and conflicts. Examples include split pointers $88FC/$8900, level start pairs $9944, sprite layouts $A865, room/palette blocks $C013, audio commands $D234 and title records $D68F. Embedded apparent calls at $A953, $B05D and $EB44 are inside consecutive address words, sprite tuples or animation columns. The $FFC8..$FFF9 tail follows RTI with three eight-byte bit patterns then zeros up to vectors, no conflicting code or direct references, generic Data without a claimed graphics or padding purpose. CHR extent follows header geometry and fixed pattern mapping. See per-region rationale and [structural comments](roles1.py).
* [Progression](scenarios.json) verified training, VS COM level 8, airport and timeout. $E76B requires no encounter, room $CBA7[level] = x + 7*y + 35*floor at $C9AE, position x=96..127 and y=56..71, action and inventory. The level 8 shortcut fetched $E7EE and $E7F1. [Natural](natural1.json), [late](late1.json), [escape](win1.json) and [timeout](timeout1.json) trace aggregates add 1869/20/605/585 unique ROM opcode addresses respectively, all consistent. No aggregate drops. Capacity zero intentionally discarded event detail. The 3079 unique PCs span 6302 decoded bytes including operands. This is partial sampled execution, not general reachability.

Verified [pass-001](pass-001-verification.json) and [pass-001-roles](pass-001-roles-verification.json), identical ROM output. All 163 annotations retain Static evidence. By bank (code, data including text/image, unknown): header 0/16/0, PRG0 5750/2442/0, PRG1 1812/6380/0, PRG2 4627/3565/0, PRG3 7026/1166/0, CHR0 0/8192/0. No outstanding disassembly questions. Full-source editorial work deferred to commentary.

## Redirect r1-rooms

[Review and evidence](redirect/r1-rooms/review.md) on pass-001-roles. No unknown intervals. Corrected dispatch adjacency premise, verified level 5 planner overreads under RAM edits and added a floor transition. No role changes or pending leads.

## Round 1 clarification

The [dispatch audit](redirect/r1-rooms/review.md) supersedes the early statement about first routines. Each directory ends against code. Three end before the lowest address selected by that directory. R1-route, R1-cursor and R1-edges produced behavioral findings with unchanged structural bounds.
