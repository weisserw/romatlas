# Investigation ledger

At initialization no regions had been reviewed. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (163855 / 163856 bytes classified; 1 bytes unknown).

Physical offset $1884D remains unknown despite rounding. 52,446 code, 111,409 non-code (56,474 Data, 475 Text, 21,692 Padding, 32,768 Image). The 608 annotated regions all have evidence, 129 have initial labels. Full source commentary and editorial review pending. [Internal store](state.json), [current export](../maps/current.json), [checkpoint map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm) and [verification](pass-001-verification.json). Internal map.validate and stock validation passed. The fresh ca65 rebuild matched all 163,856 bytes, SHA-256 f62529ff98015d8feb6b7288200a4d8a3acfd2fbcbb90ce0b4a6379be342f38a. Baseline also [matched](baseline-verification.json).

[Execution counts](r1/counts.txt) are independent of Static annotations. 719 unique naturally fetched ROM starts covering 1,480 instruction bytes. Union including artificial sessions 8,118 starts covering 16,795 bytes. All agree with independently traced structural boundaries. [Scenarios](scenarios.json) include normal title/attract, all four active phases, partial final encounter, thanks text and game over. [Toolkit report](toolkit-issues.md) has one missing feature, NES-01 Zapper support, no bugs recorded or classification blocker. No incoming leads. The one remaining question concerns an isolated $60 after the demo request array. See [investigation](investigation.md) and [gap inspection](r1/gaps.txt).

| Storage | Code | Data incl. text, padding and image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 6970 | 1222 | 8192 | 0 |
| PRG 1 | 1323 | 6869 | 8192 | 0 |
| PRG 2 | 2806 | 5386 | 8192 | 0 |
| PRG 3 | 2731 | 5461 | 8192 | 0 |
| PRG 4 | 6979 | 1213 | 8192 | 0 |
| PRG 5 | 2357 | 5835 | 8192 | 0 |
| PRG 6 | 2035 | 6157 | 8192 | 0 |
| PRG 7 | 2731 | 5461 | 8192 | 0 |
| PRG 8 | 6647 | 1545 | 8192 | 0 |
| PRG 9 | 3705 | 4487 | 8192 | 0 |
| PRG 10 | 2995 | 5197 | 8192 | 0 |
| PRG 11 | 2731 | 5461 | 8192 | 0 |
| PRG 12 | 3209 | 4982 | 8191 | 1 |
| PRG 13 | 2050 | 6142 | 8192 | 0 |
| PRG 14 | 361 | 7831 | 8192 | 0 |
| PRG 15 | 2816 | 5376 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

### Evidence and handoff

- Gg denotes a full GxROM 32 KiB page with slot indices [4g through 4g+3]. File offset = 16 + g*32768 + CPU−$8000. [Discovery](r1/discovery.log) used all hardware vectors, frame and switch stubs, dispatchers and G3 startup. The four sets of 93/93/93/98 candidates all match [graph.py](r1/graph.py). Initial indirect diagnostics are resolved structurally by the dispatcher, not by assuming pointer execution. Reset writes an equal latch byte at $E72A. Only that PRG store occurs in the aligned control graph. Stub $E72D jumps via $14 in the destination page. No ROM upload inference.
- G0/1/2/3 JSR helpers $D476/$C768/$D6AD/$A89D pull the saved PC, index from PC+1 by A*2, restore X/Y and jump via $14. Inline word arrays stop at independently aligned handler bodies or following routines. Frame state, actor handlers and final sequence share the idiom. Sound $EE0B copies descriptors and selects a handler by bit position, with companion tables and current-channel updates. The static extensions in [extra.py](r1/extra.py) also cover repeated shifted helpers, self-contained screen/OAM loops, controller polling and the G3 $D000 initialization suite with reset stack, APU setup, idle loop and adjacent register-preserving RTI. Calling these routines naturally remains unproved. The static graph does not use coverage as roots. [Report](r1/report.py) separately checks every captured start for alignment.
- Reviewed indexed references and literal pointers, repeating layouts, termination, branches and separate internal code islands ([gap ledger](r1/gaps.txt), [checks](r1/check.py), [linear scan](r1/islands.py)). The ledger lists gaps in the *code graph*, including classified data. Short signed pairs and arrays are generic where record purpose is unresolved. At $942D/$945B/$97F9 a countdown exits with Z set. G2 $89E4 branches after a nonzero selected value. $EF3D precedes indexed sound bytes at $EF3F and $F439 follows nonzero LDY. These are data boundaries, not new fallthrough roots. CHR image follows physical iNES sections and the latch matrix. Uniform $FF runs bounded by section transitions lack conflicting code. No reliance on raw fallback.
- R1-883D deferred for redirect. G3 $8828 masks $5E to 0..3, transfers to Y, reads $8839,Y then jumps $AB10. This supports exactly $8839–3C. $883E starts a separately called run initializer. No G3 raw little-endian $883D or $883C word, immediate X/Y construction or direct edge found. The apparently isolated $60 cannot yet be called a routine by decoding alone. Equally, mask bounds do not establish a fifth data byte. Seek analogous table tails, alternate entry contracts or split addresses before deciding. Further repeated phase replay cannot distinguish these roles. No ready lead came in or was rejected.

## Round 2 disassembly — pass-002, user-authorized exception

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

The map includes 163,855 evidence-backed bytes and one Manual byte. Evidence alone leaves one role unresolved. The restored pass-001 state and current map matched the checkpoint. The exact physical complement was `[[100429,1]]`, file [$1884D,$1884E), PRG 12, G3 $883D with banks [12,13,14,15]. By explicit user authorization, map.annotate added only region 609 as unlabeled generic Data of unknown meaning. The [R1-883D review](redirect/r1-883d/review.md) still leaves $60 ambiguous between an orphan RTS and noncode. No new research, execution or ready leads.

All 608 Static regions are unchanged. Totals are 52,446 code and 111,410 non-code including 56,475 Data. Only PRG 12 changes in the Round 1 table above, now 3,209 code, 4,983 non-code, 8,192 mapped and zero gaps. [Execution](redirect/r1-883d/coverage.txt) remains 719 natural starts and 8,482 combined starts covering 17,577 bytes including artificial routes.

Internal and stock validation passed. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) match. [Fresh assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). Commentary handoff pending. [NES-01](toolkit-issues.md) remains one missing feature, no reported bugs or blockers. Free space 24 GiB, scratch 52 KiB.
