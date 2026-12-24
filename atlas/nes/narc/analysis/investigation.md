# Investigation ledger

Initial workspace record — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001 — incomplete

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

Bank | Code | Data including text/images | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
0 | 7327 | 864 | 1
1 | 1472 | 6720 | 0
2 | 3637 | 4555 | 0
3 | 1136 | 7056 | 0
4 | 502 | 7690 | 0
5 | 0 | 8192 | 0
6 | 173 | 8019 | 0
7 | 9 | 8183 | 0
8 | 4436 | 3756 | 0
9 | 0 | 8192 | 0
10 | 0 | 8192 | 0
11 | 4056 | 4136 | 0
12 | 7138 | 1053 | 1
13 | 6064 | 2125 | 3
14 | 6112 | 2079 | 1
15 | 2598 | 5594 | 0

19819 instructions / 44660 code bytes, 86422 noncode. 1065 map annotations with evidence, 40 labels. Full commentary and editorial review pending. Sampled execution only, 1802 ordinary ROM opcode locations (3943 bytes), 3648 further artificial only (8179 bytes). No incoming leads. See [scenarios](scenarios.json) for individual gains.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical, [checkpoint map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). map.validate, save, export and checkpoint validation passed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

### Round 1 evidence and handoff

Physical hex offsets include header. All four 32 KiB pages have vectors $8177/$FFED/$8668 and replicated reset tail ($FFED loads zero, indexes the matching latch, then page zero jumps $8001). Page number p fixes [4p,4p+1,4p+2,4p+3]. NMI/IRQ roots on page zero only. [Static RPC checks](discover1.json) stop conservatively, including at calls. [Additional traversal](structure1.py) uses toolkit opcode modes, same-page direct calls, aligned branches and ordinary continuations. Stores into ROM stop traversal. $CCB8-$CD0C is copied to $0700 by $8035 onward. The RAM stubs restore the caller page or jump via the matching $8001/$843F path. $070C returns via page zero, $074A writes to $FFF6,Y. Page 3 to 2 uses $072A for $F37D, page 2 to 3 uses $0712 for $A847. RAM opcode observations excluded. No upload execution view asserted.

$81A1 NMI pairs follow $04 mode 0/2. Page zero $A300 HUD pairs are consumed via doubled index and JMP ($11), including Y initialization alternatives into PPU stores. Page three $82EF actor pairs, adjacent half-index costs and zero-terminated even selector lists converge on handlers using $BF and per-actor indexed fields. $E977 audio dispatch handlers use Y as stream cursor, X as channel index and converge on channel update/advance paths. Static roots and tail fragments in structure1.py were checked for exact joins, shared RAM operands, and compatible preconditions. For example $19B85/$1AA99/$1BBD5 set the same indexed $AA state before related actor handlers. $1BAA1 follows the two $07F5 form offsets ($00/$01 set at actor entry), calls the shared clear routine then joins slot iteration. Small JMP fragments between exits and known continuations transfer to established handlers in the same subsystem, e.g. $10466/$10DE9 to $8F80. These are structural inferences, actual selection unresolved.

[Candidate inspection](check1.py) screened remaining gaps for instruction runs, references and adjacent consumers. Cross-check of JSR/JMP-like bytes in large gaps found repeated tile diagonals and record patterns. Large repeated pointer and layout blocks at $2D68 and $5147, CHR transfers on pages one and two, sprite records on page three, and sound streams retain generic Data when exact substructure not proven. [Map construction](map1.py) records exact bounds, individual references and exceptions. Pass scripts are historical, do not apply to edited state.

[Scenarios](scenarios.json) link aggregate evidence and frames. Zero detail capacity discards detail deliberately, aggregate drops zero. Initial 150-frame all-traced probe timed out, superseded by shorter windows. NES input uses buttons lists. Early exploratory singular button fields sent neutral, including through frame 648. Clean snapshots at 694 and 1319. $21 indexes tile lists, $06E6 indexes spawn pointers, $06CA=40 takes the $81E9 transition. $85A5 clears transition state and starts the loaders, usable on page zero with copied stubs and active game state. PC $8541 setup intercepted by NMI in these tests. $06CB acceleration exploits the $8994 threshold and $10 to $11 stage change. See ../traces/{routes1,later1,trans1,boss1,encounter1}.log for assisted budgets and endpoints. Stage-only shortcuts can render inconsistent scenes. u14/v14 reached the distinct $F37D update and gold card door, v11 the blue card door, t16 the congratulations screen. No coherent boss defeat or subsequent credits verified. Continued ordinary Right movement has no obvious bearing on the remaining isolated gaps.

### Redirect questions

Exact unknown file offsets $0077E, $19847, $1B477, $1D455 each contain $60 after a JMP. Check repeated exit patterns and stack conventions around each, especially the alternate actor paths, to distinguish a structural RTS from padding. $1B94F-$1B950 is 30 34 immediately after an RTS. BMI would land at a real CMP at $1B985 but no incoming negative-flag contract found. Compare related sprite routines and any embedded constants. These are open hypotheses, neither legal decoding nor unobserved status decides them. No incoming leads or terminal rejections. Full-source commentary should check static tail contracts and refine generic data subroles when useful.

## Round 2 disassembly — pass-002 complete under explicit user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Restored [pass-001](../maps/pass-001.json). The physical complement including header matched exactly [[1918,1],[104519,1],[111735,1],[112975,2],[119893,1]] in decimal offset,length pairs. The user explicitly authorized only these six bytes as generic Data of unknown meaning despite structural ambiguity. Applied map.annotate with Manual provenance and zero confidence in the structural inference, IDs 1066–1070. All 1065 existing annotations remain unchanged.

At $0077E (bank 0), $19847 (12), $1B477 (13) and $1D455 (14), $60 following JMP could be a return or separator. At $1B94F–$1B950 (13), a possible BMI lacks an established entry contract. See [prior review](redirect/r1-tail/handoff.md). No new evidence establishes code versus data, reachability, padding or use. No leads, redirect research or execution changes this pass.

Header 16/0 classified/unknown. Each physical PRG bank 0–15 has 8192/0. Totals are 44660 code and 86428 noncode including the six Manual bytes. map.validate passed before and after annotation. Saved state and current export match [pass-002](../maps/pass-002.json). Checkpoint validation and [byte-identical verification](pass-002-verification.json) passed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off to commentary for the five changed regions, preserving previous editorial work.
