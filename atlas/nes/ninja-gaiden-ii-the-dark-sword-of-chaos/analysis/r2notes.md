
## Round 2 disassembly — pass-002b, incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rounded only. One unknown physical interval [$1DDB2,$1DDB3), PRG 14 CPU $DDA2. 22820 code, 239339 other classified. All 789 regions have evidence, 78 labels. Full current-source commentary and editorial review pending. Physical counts from [state](state.json) by byte, splitting the sound pointer words at the bank seam for accounting.

| Bank | Code | Data including text/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 00–03, 06–0A, 0C–0D each |0|8192|8192|0|
| PRG 04 |3355|4837|8192|0|
| PRG 05 |4404|3788|8192|0|
| PRG 0B |1593|6599|8192|0|
| PRG 0E |7489|702|8191|1|
| PRG 0F |5979|2213|8192|0|
| CHR 00–0F each |0|8192|8192|0|

[Independent checks and annotation](r2.py) against frozen pass-001, [redirect analysis](redirect/r1a/notes.md), [all intervals](redirect/r1a/ledger.json), [operands](redirect/r1a/data.json) and [edges](redirect/r1a/edges.json). Rechecked direct successors, handler entry alignment, separate dispatch consumers, known mapper changes, skips and stack exits. Accepted 4967 proposed instruction starts, 11283 code bytes and 3284 data bytes. Reused [routes](scenarios.json) including street action, combat, wall and pause, stage edits through all acts, boss, ending and artificial credits. Union of contextual captures has 4284 distinct opcode starts covering 8924 instruction bytes, 3690 natural starts and 594 additional artificial. 267 starts in newly classified code observed in artificial routes. No natural completion claim. No further progression shortcut would resolve this isolated structural ambiguity.

[Lead results](leads.json), verified except isolated byte below. No reason to repeat these tests absent contradictory evidence.

- R1-actor +8742. $C614 signed selector and paired loads, last selector $C3 at $F334, 196 words targeting 186 distinct handlers. $9807 dispatch through 13 words before $983B without assuming every nibble valid. $9276 reload mirrors $9293. Six indexed arrays at $F58D defeat an apparent RTS. $F8E9 accepted static only because the longer $F235 and $F8DF sequences match through both state endings and next state setup except animation ID. $F214 branches to the analogous RTS. No transfer inferred at $F8E9. Packet-like and DMC tail kept generic where exact sample boundaries unresolved.
- R1-system +3865. $C16F/$CD4B paired indexed loads, IRQ $D277 and four direction bits $D803. $CF17 negative constant and $D0FD four nonzero values exclude inline fields. $DC34 coherent controller loop with bank 4, no established caller. $DFFB covers all 31 aligned 16-byte titles, matching $DCCE copy and encoded text. $D613 BNE aligns to NMI restore after controller handling or vectors to reset via $FFFC with Z set. Static conditional fragment only. $D612 isolated $30 classified generic residue because BMI would overlap BNE and target an operand inside STA $8001. No original edit assumed.
- R1-audio +275. $D5BD selects MMC3 register 6 then maps 11 and partner $26 before $8000. Phase tables and 32 command words fit paired reads and voice paths. $85FF discards the $8389 return before returning outward.
- R1-scene +1685. $C82D maps 5, $B10B changes the other slot. $A10C retrieves selector for bank and script/caption words, $A449 counts down or reads delay. Saved credit fetches confirm selected paths only.

R1-system exception, blocked. $DD8B sets occupancy then calls $9E16 and jumps to $9E24 which already returns at $9E60. Callers $DE88 and $DEBC have normal continuations. $DDA3 is exactly anchored by $DC8E/$DC99 indexing both nibbles through $DDB2. $DDA2 fits neither that array nor a required fallthrough. No direct incoming edge, little-endian $DDA2 or $DDA1 word in PRG. JMP then RTS recurs, but many have incoming branches and $F58D is indexed data. Unlike $F8E9 no matching longer sequence with a return gate found. The repeated $9E16/$9E24 pair at $C901, $D061, $D12A and $E2F0 continues elsewhere. A trailing return remains plausible alongside an isolated residual byte. Reassess with independent evidence about local epilogue layout, alternate stack entry or data use. Forced PC would only demonstrate opcode semantics.

map.validate OK. [Current export](../maps/current.json), [frozen pass-002b](../maps/pass-002b.json), [generated source](../generated/pass-002b/game.asm), [verification](pass-002b-verification.json) byte-identical SHA-256 289cc703bdd1b26c4bb2d28e50f3e526427e90fea16344230942cf2595eaf9a6. Intermediate pass-002 retained, superseded solely to correct shell interpolation in title evidence. [Toolkit issues](toolkit-issues.md) NES-001 confirmed documentation mismatch, workaround available, no new findings or blockers. 22 GiB free, scratch 4 KiB. Continue commentary from pass-002b.
