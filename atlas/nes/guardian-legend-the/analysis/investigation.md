# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly result · pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The internal map has 1,234 evidence-bearing regions. 41,979 bytes decode as 18,946 instructions and 89,109 bytes have non-code roles including the header. Across 58 sampled trace windows, 4,147 distinct opcode starts cover 8,698 instruction bytes. Controller-only samples account for 3,071 starts and 6,441 bytes. The rest of the observed union required edited samples in this pass. These are sampled execution counts, independent of structural completeness.

|Physical 8 KiB bank|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES|0|16|16|0|
|0|3111|5081|8192|0|
|1|0|8192|8192|0|
|2|1039|7153|8192|0|
|3|0|8192|8192|0|
|4|2381|5811|8192|0|
|5|0|8192|8192|0|
|6|4948|3244|8192|0|
|7|0|8192|8192|0|
|8|19|8173|8192|0|
|9|0|8192|8192|0|
|10|2580|5612|8192|0|
|11|1491|6701|8192|0|
|12|7081|1111|8192|0|
|13|7384|808|8192|0|
|14|4629|3563|8192|0|
|15|7316|876|8192|0|

No incoming lead IDs. Local findings, dispatch checks and ambiguity review are recorded in [investigation](investigation.md). See [routes](scenarios.json), [gameplay](gameplay.md), [fetch aggregates](r1/fetches.json.gz), [predecessors](r1/graph.json.gz), [baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json). Internal map validated, saved and exported. The [checkpoint map](../maps/pass-001.json) generated [assembly](../generated/pass-001/game.asm) and rebuilt byte-identically against SHA-256 5dd3fc3140066c3574b69557d3ebfe08fb0d110eaf8e309634ab1398eb0857b7. The structural pass is complete pending independent review. Full commentary and editorial audit remain. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Structural basis

Throughout these notes b0 through b6 mean 16 KiB windows at CPU $8000, mapped as [2b, 2b+1, 14, 15]. Fixed b7 is at $C000. Physical offset is $10 + $4000*b + (PC & $3FFF). Fixed views leave the unrelated lower slots unspecified. Effective slots for all observed starts are in the gzip fetch ledger. Each JSON sample has trace summary then physical offset keys with lists of [PC, bank array, hits]. Capacity zero deliberately drops all detail events. All 58 sample summaries report zero aggregate loss. No unfinished window was used. The predecessor gzip uses physical offsets mapping to [instruction length, predecessors]. Strings identify entry contracts. Integer predecessors include dispatch records as well as control instructions.

1. Verified reset, NMI and IRQ words at file $2000A, matching cold start, register save and APU service bodies. Static analysis.discover_context with 5,000 instruction budget, observed disabled and slots [0,1,14,15] yielded 77 candidates, 45 references and zero diagnostics. Startup selects with $D705 and checks all seven $BFFF IDs at $FF29. The high pair stays fixed. Refined the graph in [r1graph.py](r1graph.py) using the configured toolkit's opcode modes and RPC execution coverage. Full code views were decoded by map validation. Fixed-to-window calls without a resolved lower pair were never projected across every bank. Independent contiguous JMP interfaces start the seven windows and fixed bank. Counts 9, 5, 12, 10, 1, 20, 7 and 124 end at different structures. Entries are aligned, targeted by the repeated bank-call convention or ordinary calls, and lead to coherent routines.
2. At $D76F / $C006 the stack continuation skips three bytes. $D790 pushes the high and low encoded word so RTS adds one after selecting the first byte's bank. $D576, $D53F and $D5CC (including their JMP aliases) consume PPU data based on the count mode or fixed four-byte descriptor. The $D591 length calculation includes a three-byte header, nine-byte special mode and the externally addressed variant omits two bytes. Excluded all payloads. b2:$8AFF enters b0:$8915, whose final page loop does not return into the tile grid. The apparent fallthroughs into b1:$8169, b5:$82D9 and $85DA, b6:$87DE and $8905 were rejected because of bounded stride addition, complementary branches, constant flags or the active nonzero sprite field. Indexed reads corroborate these arrays.
3. b6:$8210 skips zero, masks to seven bits and pushes split table bytes after a return to $8227. The 127-entry pair occupies $80DF–815D and $815E–81DC. The next 24 bytes permute 24 slots. Every target plus one resolves to a slot routine, common clear handler or compatible trampoline. The $D6AE, b6:$85F4 and b5:$9F10 stack dispatchers likewise consume inline words rather than falling through. Checked the tables at fixed $E6F3 and $F7C9, b6:$8653 and $86E7, b5:$9F32 and $A1C4 and the separate music dispatch at b0:$932C against handler starts, shared exits, selector constraints and adjacent structures. The supported spans contain 10, 3, 12, 13, 9, 10 and 21 words respectively. In particular $930E's broader theoretical opcode bound does not justify extending a table through the first handler. These classifications do not assert all indices are produced.
4. b0:$97E4 doubles a sound ID. The directory $9B04–9B93 meets the first adjacent score at $9B94. IDs $1F/$44, $45, $46 and $47 point to zero bytes at $993E, $9ADF, $9932 and $9939. The zero test and stack transfer at $97F5–97FF select code immediately after each zero. This independently explains the $9AE0–9B03 five-channel reset between two sound data sections. The other channel paths share $0301 or jump to $97A8. The separate envelope variation $95F9 uses the same $9627 reader and channel arrays as its neighbor. No live caller is claimed for every variation.
5. Local static contracts include the b3:$8B6B row-fill setup, b6:$A30F shorter sprite setter and $AF57/$AF6D paired signed-velocity boundary checks. Fixed $CF2B writes a full OAM entry and rejoins $CE5B. $D69B clears pages through an indexed zero-page pointer. $D721 and $D72E are shadow-preserving bank 1 and 2 counterparts of the neighboring selectors. The map records these independently of execution.
6. Examined all remaining gap edges against code, direct/indexed references, recognizable sequences and nearby consumers. Long blocks were also screened for official instruction chains with repeated RAM or immediate accesses and coherent exits. The b0:$9AE0 hit was recovered as code. b0:$A3FA lies in a repeated score stream, b1:$A60A in mirrored bit rows, and b2:$8DEA within consecutive glyphs. Their apparent exits lack compatible flow. The $8495 count/row parser walks exactly through title, menu and ten ending pages. b5:$960F points into the contiguous English text starting $9639. b4:$8003 supplies scroll data pointers, with $E6C9 and $E8D6 consuming scripts and tile rows. Repeated pattern runs, small indexed arrays, directory words, artwork and control records were classified as generic data where finer bounds or meaning were uncertain. Uniform suffixes before bank IDs are distinct. No execution conflict, instruction overlap or remaining unknown interval. Exact per-region evidence and ranges are in [the checkpoint](../maps/pass-001.json).

### Progression outcomes and handoff

The $A0 bit-zero request is tested at $E65F. A first maze-entry simulation using $A0=$05 followed the wrong path at $EB8C. Setting bit 1 as well selects $EBD4 and $EC54, with direction 4 and the staged record at ($E4),2. $EC92 sets $51 before $EC94 initializes the scene. The early boss approach did not give a clear captured boss. In Area 22 the $B0/$B2 comparison supplied a more direct shortcut, resulting in [the final boss](r1/finale3.png). Separately $ECBD and $F667 recognize stage $16 at exit. Ending text reached the normal congratulations page. A shorter page-delay experiment preserved the $8961 continuation and reached [staff credits](r1/staff1.png). Full state-dependent inputs and failed routes are in [scenarios](scenarios.json). These edited samples establish execution only in their stated contexts.

The sampled snapshots under r1 are gzip-compressed same-build JSON. Decompress locally to a fresh path and use emulator.snapshot.import, then reassert the full button mask. The saved shoot snapshot is a clean pre-edit branch point. Retain compressed evidence independently of scratch. The initial graph and map scripts are historical analysis helpers, not commands to overwrite a populated map. Downstream commentary can use graph predecessors, fetch samples and [gameplay notes](gameplay.md). Prioritize named routines, dispatch tables, RAM roles and readable assembly across all banks. No outstanding structural lead. Reopen if editorial inspection exposes contradictory code or data.

## Redirect 1 • pass-001

[Independent checks and editorial findings](redirect/r01/handoff.md) cover exact partition, sampled instruction reconciliation, dispatch and fallthrough, graphics decoding including mixed pointers, shape records and anomalous selectors. No structural changes or ready leads. All progression milestones needed for broad review have supporting routes or documented alternatives.
