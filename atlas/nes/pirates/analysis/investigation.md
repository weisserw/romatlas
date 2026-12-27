# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

All 634 internal regions carry evidence. 44698 code and 217462 non-code bytes. Breakdown by kind {'Data': 69560, 'Code': 44698, 'Padding': 15231, 'Text': 1599, 'Image': 131072}.

Bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 0 | 818 | 7374 | 8192 | 0
PRG 1 | 132 | 8060 | 8192 | 0
PRG 2 | 307 | 7885 | 8192 | 0
PRG 3 | 1596 | 6596 | 8192 | 0
PRG 4 | 3321 | 4871 | 8192 | 0
PRG 5 | 9 | 8183 | 8192 | 0
PRG 6 | 0 | 8192 | 8192 | 0
PRG 7 | 69 | 8123 | 8192 | 0
PRG 8 | 1250 | 6942 | 8192 | 0
PRG 9 | 1402 | 6790 | 8192 | 0
PRG 10 | 6539 | 1653 | 8192 | 0
PRG 11 | 1129 | 7063 | 8192 | 0
PRG 12 | 7938 | 254 | 8192 | 0
PRG 13 | 7737 | 455 | 8192 | 0
PRG 14 | 5558 | 2634 | 8192 | 0
PRG 15 | 6893 | 1299 | 8192 | 0
CHR 0–15 each | 0 | 8192 | 8192 | 0

duel.json adds 570 distinct PRG starts (570 in window).

duelout.json adds 952 distinct PRG starts (1428 in window).

retire.json adds 103 distinct PRG starts (457 in window).

sea.json adds 925 distinct PRG starts (1007 in window).

2550 distinct PRG instruction starts, 5067 observed instruction bytes. Other code is Static.

Structural classification complete in this pass. Independent review, full-source commentary and editorial completion remain pending. No incoming redirect lead IDs. Local D1-Dispatch, D1-Duel and D1-Data verified for structure or route as detailed in [investigation](investigation.md). No residual interval or pending classification lead. See [gameplay](gameplay.md) and [scenarios](scenarios.json). Trace windows use zero detail capacity with expected detail drops, zero aggregate drops, retained summary and contextual roots. Startup timeout detail was excluded. Only duel.json is natural among retained captures. RAM execution excluded. No unsupported general reachability claim.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, map.validate OK, saved [state](state.json), exported [map](../maps/current.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Input SHA-256 8a2247ff33435c9b8c697ed3f1253e24cda2421425639a4567d81a259321a9f9 unchanged. Map SHA-256 266a67336db0b407f7bb03371738db0ef1879c144be93f54182fc3a8079454c9. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### D1-Dispatch · verified static

Windows W0 through W3 each map four consecutive effective 8 KiB banks starting 0, 4, 8, 12. File address = 16 + window*32768 + CPU - $8000. All four occur in duelout.json. At power-on [0,1,14,15] vectors $F0F3/$FFF1/$FBFF decode NMI indirect after stack reset, MMC1 reset, RTI. Eight 16 KiB tails have same reset pattern, SEI / MMC1 serial reset / JMP $FFF1 or final JMP $E966. Only fixed last bank normally supplies the continuation after reset. For even banks CPU $FFF1 views use mode 2 upper selection with fixed lower [0,1]. Control $10 via $FC00 after PRG value 6 at $E985 establishes W3. Serial helper triplets store five shifted bits to $9FFF/$BFFF/$DFFF then RTS. Matching clones W0:E856, W1:FD7A, W2:F7E4 and W3:FC00. No assumed invariance through arbitrary mapper writes.

W3:E9CF copies $FF80..FFFF to $0750. $0757 saves current selector from $8000 and pulls JSR return to $07D0/E0,X. $076F selects W(A&3) by serial writes, then reads $8001/2 indexed by (A>>1)&FE and jumps via $0C. $079A restores stacked PC and selector. This explains local post-call context, paired table loads, tail returns, and banks observed. Source contract independently identifies uploaded code, no view mapping RAM directly to ROM. Distinct service tables end at first code for 8/19/22/16 entries. Inspected starts and routines include parameter capture, converging calls, $079A transfers and return contracts. $F0FB writes NMI vector low Y high X. Immediate pairs at W3:EA42,EA92,EB0B,ED41,EEFC,F0E4,B347,B4E7,DA17,FB01 lead to matching video/control handlers. [Roots](batch1.py) and [extensions](extend1.py) also enumerate six indirect dispatch tables bounded by adjacent routines and consistent targets.

Initial analysis.discover_context from hardware vectors stopped at mapper/indirect barriers (8 candidates). Further static discovery from verified roots yielded 172/297/830/196 candidates, no overlaps. [Control traversal](flow1.py) uses bounded analysis.decode blocks with reviewed direct successors, mapper and call contracts above, visited-address and conflict checks. Final 1524/1640/5080/13194 instruction starts before eight reset stubs, no conflicts or invalid breaks. [Map builder](map1.py) checks trace bank identity and alignment against these starts, preserving natural-first provenance. Scripts for first pass only, do not replay over later state.

### D1-Duel · verified artificial shortcut

W3:F7D1 checks $7D sign, counts down $7E then branches on X loaded from $7D. 1 takes the RAM return path and won the initial duel. See exact [inputs](scenarios.json) and [transition](duelout.json). No need to repeat the less effective coordinate-only trial. Data supporting route research came from manual and local screen checks. No natural victory claimed.

### D1-Data · verified structure

[Gap checks](check1.py) compared absolute/indexed operands and high opcode-density clusters to raw layouts. W0:8363..B185 pointer families resolve to nested offsets and repeated short sprite-like records, e.g. 8CB5 vicinity. B201..B744 has B2/B3/B4/B5/B6 pointers and repeated records. C133..E25E indexed by C000 routine uses small values and tile sequences, including apparently dense E210 actually consecutive ascending indices. E892 addresses stride $28 to $FFC0, packed fields extracted by E63B..E654, then aligned runs and tile-like values. E67A exact six-byte duplicate of E616 fills the same boundary value with the same X update before count check E680, supporting static code despite unknown predecessor. W1:9397 onward includes parallel fields and address pairs at 9415,9469,9EC1 leading to prose and substitutions. C000..FD79 second text pool includes pointer arrays C000 and EF2B. W2:853F..A8E1 descending pitch-like words, address pairs and event/duration patterns (858D,8704). E434..F7E3 contains address pairs, repeated tile and attribute runs (E947), title credits immediately before MMC1 writes. W3 short gaps contain repeated lists, status labels, masks, numeric lookup curves and sprite records. FA94,Y for Y >= $5B resolves FA EF punctuation bytes through FAF2. Generic Data in mixed pools makes no exact internal layout claim. FF slack split at aligned payload/stub boundaries, with W0:E8C3 explicitly retained as final high pointer byte. CHR section bounds from header, PPU pattern backing with tile repetitions. Review special static sites, mixed pools and remaining semantic names in commentary. No residual structural blocker.

### D1b · additional progression in round 1

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

D1b-Period and D1b-Ship verified. Prior per-bank counts, 44698 code and 217462 non-code unchanged. [Checkpoint pass-001b](pass-001b-verification.json) byte-identical from unchanged [map](../maps/pass-001b.json), same SHA-256 as pass-001. No new toolkit issues found ([report](toolkit-issues.md)). [Scenarios](scenarios.json) supersede earlier deferral. No incoming lead IDs.

Alternate period index 6 verified by $5A, Nassau and 1680 date after initial five-press trial still gave 1660. W3:F378 jumps to $A5A8 on contact (X=2 at W2:C856 restored through RAM dispatcher), also reached via F3CF. $A5A8 disables rendering and initializes from sailing RAM including $40/$46 and $63. Re-entered at stack-empty W3 sailing wait after 21000 cycles plus instruction alignment to avoid immediate NMI. Initial PC edit alone did not enter the routine. Retry, investigate twice and close for battle gave a moving combat display with gun reload. No retry needed. All four supplementary captures artificial, including sunset.json because reset retained artificial provenance.

[Validator](validate1b.py) with sunset contact contact2 battle arguments checked all eight captures against internal Code, decoded starts and physical views. Additional PRG starts in order 301, 92, 140, 970. Aggregate drops zero, zero detail capacity. Total 4053 distinct PRG starts covering 8083 bytes including earlier windows, no generic Data conflicts. Original structural provenance retained, supplemental observations recorded independently. Full-source commentary still pending.
