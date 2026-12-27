# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (393218 / 393232 bytes classified; 14 bytes unknown).

Rounding masks 14 single-byte gaps. Internal map has 1374 evidenced regions. Code 48121 (37551 Static and 10570 Observed), noncode 345097 (62905 Data, 20048 Padding and 262144 Image). Header 16 data. Each of CHR 8 KiB groups 0–31 has 0 code, 8192 image, 8192 classified, 0 unknown. PRG counts use physical 8 KiB indices.

|Bank|Code|Noncode|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|600|7592|8192|0|
|2|351|7841|8192|0|
|3|5021|3170|8191|1|
|4|1248|6944|8192|0|
|5|5184|3007|8191|1|
|6|2986|5203|8189|3|
|7|1686|6506|8192|0|
|8|3807|4381|8188|4|
|9|5755|2437|8192|0|
|10|2743|5449|8192|0|
|11|143|8049|8192|0|
|12|1290|6902|8192|0|
|13|2307|5885|8192|0|
|14|7507|684|8191|1|
|15|7493|695|8188|4|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical to workspace SHA-256. map.validate succeeded, [state](state.json) saved, [current](../maps/current.json) exported and checkpoint map hash 1a1fe98f61b626f27441b113d1b10de2a8541aa928807dda68cda9d3cbe796c4 verified. [Generated source](../generated/pass-001/game.asm) diagnostics empty. No incoming leads or prior classifications. No editorial review yet. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Routes](scenarios.json) and [manual research](gameplay.md) document gameplay. 3871 naturally fetched instruction starts (7939 bytes) and 1227 further starts (2631 bytes) on patched branches, aggregate union 5098. Startup full-trace trial timed out under 30 seconds, discarded. Short traced windows completed with no aggregate losses. Detail intentionally discarded at capacity zero. [R1 graph](r1graph.py) and [annotation plan](r1map.py) preserve candidate decisions. See [investigation](investigation.md) for basis and remaining questions.

Unresolved physical hex offsets 6895 A499 CD1D CF3C D65B 11674 117CB 11847 1187D 1C0D9 1E7FA 1F6C2 1F6FC 1F81F. All $60. No ordinary direct edge or sampled fetch established these as entry points. Compare banked return stubs, inline dispatch tails, adjacent record boundaries and alternate entries in redirect. Further ordinary pitching or replaying title sequences offers little discrimination here. Later credits, fielding, unvisited modes and natural tournament progression remain unverified. Proceed to commentary then redirect.
### R1 evidence review

Offsets in hex include the 16-byte header. Static discovery with max_instructions 1000, use_observed false, entrypoints E100, E002 and E005 in power-up slots [0,1,14,15] gave 55 candidates without diagnostics. Reset SEI/CLD, PPU disable and vblank loops, and two vector JMPs to save/restore interrupt handlers confirm entries. For the two interrupt stubs only the final slot is required. Actual MMC3 layout after mode $47 selects bank 14 at $8000, R7 at $A000, R6 at $C000 and 15 at $E000. Bank 11 JMPs address $Dxxx in slot C and banks 1–10,12,13 interface JMPs use $Axxx or $Bxxx in A. Static views retain necessary slots and leave other selections unknown. Observed views use representative full fetch contexts. All sampled contexts and hit counts retained in r1-natural.json, r1-artFly.json and r1-artField.json with intermediate cumulative captures linked in scenarios.json. No RAM-origin attribution.

Local traversal r1graph.py starts from fetch aggregates, aligned bank JMP interfaces and the explicit root list. Regular entry JMPs after ordinal bytes (offset +30 hex in 1/2, split in 6) target same-window routines with coherent branches, memory accesses and returns. It follows same-bank and fixed-slot targets, relative branches and ordinary call continuations assuming the caller window on return. No propagation of another switchable slot. The bank trampolines E731/E77F and related aliases consume a LE word following JSR and advance the stacked address before indirect dispatch. E6C6, E6BA and bank 14 $8824 consume the return to index adjacent LE targets. Cases converge on valid handler starts and the first adjacent handler bounds most lists. Main initializer 1E1D3 ends at the shared E1DB frame loop, frame list 1E339 ends at IRQ register save, 1F9CB precedes mode checks, 1DB46 has two groups of four mirrored handlers, CF36 and D657 stop before isolated $60 followed by the first handler. Code and inline operands checked for collisions and illegal paths, none remained. 22541 instruction starts and 216 inline regions. No assertion of live use for static paths.

Additional local roots in graph order include the intro nibble state machine at 1006C, directional 16-bit updates at 1E217, page clear at 1E278 and nine-object copy loop at 1DECD. Bank 14 witnesses include arithmetic scratch conventions ($25–34), 16-byte runner and 22-byte fielder strides, paired word negations, base-coordinate selection and branch joins to the same object-step epilogues. 1E4E2 redirects SP for palette writes then rejoins PPU cleanup, 1ECAB computes scroll tile coordinates and 1FCD6 tests direction bits for paired coordinate changes. D1C3 masks palette bytes except transparent color. A462/A46C compare adjacent word pairs by subtraction, A70A branches back into the prior routine, ABDD updates flags and B2E5 uses the same object state as neighbors. 1211E bounds a roster insertion to nine, 1457C counts occupied runner slots. IRQ pointer E36D names the RTS at 1E37D. Alternate PPU and mapper setup entries reuse matching register sequences, 1E806 onward repeats JMP E832, 1F0A9 adjusts scroll in 8-pixel increments, 1FABC sets a state byte and returns. These contracts are static inferences, especially short detached routines. Recheck them against counterevidence during source review.

Data review combined branch and dispatch boundaries with direct/indexed operands, visual hex inspection and r1scan.py, r1check.py and r1runs.py checks for embedded transfers, clustered 6502 RAM operands or return paths. This exposed additional bank 6 dispatches and detached bank 14 routines. Generic intervals in state.json retain exact offsets. Banks 0–2 feature strided map pointers and repetitive tile grids, 3–10 and 13 contain repeated pointer/coordinate/attribute records with $80 ends, bank 11 packed C-window streams, 12 period-like words and repeated duration sequences. Bank 14 $8AF3 is indexed at file 1CAC9 and contains symmetric magnitudes. $862F has repeated indexed loads. Fixed bank F840 is copied with X=$13 down to zero, IRQ table E365 is read in pairs, and F5D1 values are read in triples. FF runs at bank or interface boundaries are static padding. CHR backing starts at 20010 with tile planes and no direct CPU slot. Generic data makes no assertion about full schemas, unused content or precise semantic ownership.

### Progression and open leads

The scoreboard route uses $03AE bit 7 to trigger setup at E1BB and low nibble 1 to select F350. F4E2 tests $0649 half inning and compares $0656/$0657, selecting $0672=4 on game set. Bank 8 BD54 advances $7C and BDBE requests mode 9 on unequal scores. Bank 6 at D7B3 advances $0667 in tournament mode and selects mode 8 at four. The threshold probe showed formation flight and advancing presentation state, without proving a natural championship. Replay the clean frame-2114 snapshot recipe to investigate variants. A distinct lead for redirect is whether CF3C and D65B are deliberate post-dispatch RTS delimiters. Compare all stack consumers and the analogous repeated JMP/RTS tails at 117CB and 1187D. The $60 byte alone cannot distinguish a sentinel from a callable stub. Inspect indexed reads and pointer contexts for 11847 and CD1D separately. No lead in leads.json was attempted because the list was empty.
