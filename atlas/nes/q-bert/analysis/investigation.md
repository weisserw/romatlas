# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001

ROM classification: 99.99% (65544 / 65552 bytes classified; 8 bytes unknown).

Header 16/0, PRG 0–3 8188/4, 8191/1, 8189/3, 8192/0 and CHR 0–3 each 8192/0 classified/unknown. No incoming leads. Baseline and pass-001 validated and rebuilt byte-identically (see respective verification JSON). Incomplete.

Static CNROM translation CPU minus $7FF0. See flow1.py, review1.py, sample1.py and map1.py for bounded analysis and exact decisions against initialized empty state. Do not apply insertions again. NMI $CAF5 saves registers, reset $CA85 waits on PPU and initializes stack, IRQ $CB52 RTI. Discovery visited 1000 (default cap reached), unresolved indirect jumps $821D/$CF7F. Replaced naive traversal with checked decoder successors. $8207 pulls the JSR PC and jumps via doubled selector indexed little-endian words. 28 sites, next independent routine or script directory as boundary. Initial nine-word guess at $9DD4 contradicted by $9DC2/C7 reading $9DDE as four script addresses and illegal handler starts. Corrected to five, backed by movement and countdown routines. $84FF always branches on zero, preventing false code at $8501. Sound command ranges normalize to 21 pointers. Final closure 6297 instructions, no collisions or illegal paths. Additional local contracts detailed in map evidence, including $A170 nibble conversion and $9BDB input simulator. Inspected references, pointer bases, phrase repetition and terminals across gaps. $9C10 simulator stream's exact termination unresolved, structural data only. Generic opposing step patterns and trailer fields carry no usage inference. No static claim of reachability. All saved coverage starts matched this CFG, hence zero further classification gain from sampled traces. Trace detail capacity 0 deliberately dropped details, aggregate_dropped 0. Replay via scenarios.json, use end1.py after ending export (check1.py originally ran ahead of export). NES uses buttons array. No toolkit issues found.

Remaining physical half-open intervals $01DE–01DF and $21CF–21D0 are isolated RTS after RTS or tail JMP, $1EFE–1F01 JMP $A0B3 and $5051–5054 JMP $D295 are plausible stubs in related code. No direct entry seen. Redirect should compare the actual register and stack preconditions with sibling tails ($CFFB, $A07F) and assess whether alignment, module placement and continuation semantics support standalone fragments. Isolated RTS still needs distinguishing evidence versus residual bytes. Avoid execution forcing as proof. No preexisting lead to retry.

Additional natural probes confirmed two-player selection and right disk ride. See alt1.log and disk1.log via scenarios.json. No new structural gaps.

## Round 2 disassembly · pass-002 incomplete

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

Input pass-001. [Independent decoding and byte counts](pass2.log) via [pass2.py](pass2.py) (omit save on replay), [original contracts](redirect/r1-tails/results.md) and [lead history](leads.json). Fixed CNROM PRG [0,1,2,3]. Verified two Static jumps at confidence 0.91. Their exact boundaries, local alternatives and complete return contracts favor code over embedded pointers. No caller or observation claimed. Targets and continuations already covered.

* round-tail verified. The exact three-byte gap $1EFE–1F00 targets the same entry as BEQ $A07F. Starting at round 0, 3 or 35 increments to 1, 4 or 36 and selects phase 3, 1 or 12. The first two exit via HideActors then ClearScreens and EnableDisplay, the last via RTS $A0CE. A single dispatch return suffices with no input register dependency.
* trigger-tail verified. The exact gap $5051–5053 duplicates $CFFB within the same tone/triangle/trigger split. Descriptor $5540 selects voice 5 at CPU $DB9A. D6 B1 schedules 12 ticks. B indexes sound 1 on voice 3, StartSound preserves Y, and $D2AA commits $DB9C to voice 5 before RTS.

All 168 internal regions have evidence. Code 13390, Data 19370, Text 22, Image 32768. PRG code/data including text/unknown and classified totals follow.

| Bank | Code | Data | Unknown | Classified |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 |
| PRG 0 | 2673 | 5518 | 1 | 8191 |
| PRG 1 | 4260 | 3931 | 1 | 8191 |
| PRG 2 | 3983 | 4209 | 0 | 8192 |
| PRG 3 | 2474 | 5718 | 0 | 8192 |
| CHR 0–3 each | 0 | 8192 | 0 | 8192 |

Reused [routes](scenarios.json) through disk, late stages, ending and loss. Boss unavailable. No new gameplay discriminator or debugger edits. Sampled instruction starts unchanged at 1074 natural, 1221 artificial, 1397 combined. Internal validation passed, state saved and current map exported. [Checkpoint](../maps/pass-002.json) validated and [rebuilt byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next refresh full commentary including BeforePlay and BeforeTriangle. For redirect, append-return file $01DE and pause-return file $21CF remain blocked. Neither new jump changes the two independent exits or branch destinations around these isolated $60 bytes. Reopen for evidence distinguishing a separate return from residue, such as a new control-flow origin or storage pattern. No unchanged retry advised.

## Round 3 · disassembly · pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized Manual generic Data of unknown meaning for the exact pass-002 complement `[[478,1],[8655,1]]` in physical offset and length. File $01DE (PRG 0, CPU $81CE) follows AppendRaw's return. File $21CF (PRG 1, CPU $A1BF) is bypassed by the pause paths. Both remain ambiguous between an independent RTS and residue. Structural evidence covers 65550 bytes, with 2 manual exceptions at confidence 0. Header 16 proven, PRG 0 and 1 each 8191 proven plus 1 manual, PRG 2 and 3 and CHR 0–3 each 8192 proven. Zero unmapped per bank. No new execution or lead changes. append-return and pause-return remain structurally blocked.

[Handoff and prior evidence](manual-fallback.md). All 168 prior regions preserved. Validated, saved, exported and [verified byte-identically](pass-003-verification.json). No toolkit issues found ([report](toolkit-issues.md)). Refresh commentary with both uncertainties intact.
