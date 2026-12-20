# Investigation ledger

See the [independent boundary review and progression results](redirect/r1-iron/notes.md) following pass 001.

## Structural pass 001 • evidence and limits

No input leads. [Static seeds, dispatcher extraction and traversal](class1.py), [window scan](scan1.py), [gap survey](gaps1.py), [decoder cross-check](check1.py), [annotation rules](map1.py) document this pass. Scripts are historical, especially map1.py which expects the original empty state. Use map.load on current state for subsequent work. Offsets include the header. For switchable pair n in these scripts, $8000..BFFF uses effective [2n,2n+1,14,15]. $C000..FFFF uses [unknown,unknown,14,15] absent observation. Fixed-bank code never assumes a switchable successor from stale context. $C307 resets MMC1 and $C30D serializes control $1E, $C373 writes the PRG latch. Reset $C000, NMI $C21D (register save and PPU access) and IRQ $C306 (RTI) agree with vectors at file $2000A. Initial [0,1,14,15]. Static discovery from vectors first returned 46 candidates. Expanded bounded discovery (25000 instruction cap, use_observed false) returned 1412 candidates with zero diagnostics and no budget exhaustion. First page reviewed against local traversal. All accepted opcode boundaries independently checked through analysis.decode. Local traversal follows ordinary branches, direct calls and jumps, treating RAM transfers separately. No instruction overlap or unofficial code needed.

Verified structural dispatches by combining consumers with contiguous table boundaries and compatible routines. $C085 indexes $C09F by twice the masked mode, builds JMP at RAM $10, then calls it. Null cells and the end at $C0CF constrain this table despite the wider mask. $CA44 dispatches updates via $CCA0..CD9F (128 words including repeated $D0C6 default), or $CAE8 for scripted actions. $CB0E consumes the high nibble for the $CAFA subset. Index domains alone do not define extents. The handlers consistently consume indexed object fields or advance commands and return, branch or transfer to shared helpers. $F90B decodes landing commands using $F976 and $0384. Pair 2 $BB80 dispatches two-byte film cues via $BB9B and RAM $18. Pair 5 audio uses the $8000 handler directory via $819C, while $BF50 consumes $BF67 for pickups. Pair 3 $BE00 names six successive movement setters. No RAM opcode counted as ROM. Supporting fixed-to-banked paths include $F0A2 to pair 1 $BE00, $F78D to pair 2 $9F00, $FD9F to pair 3 $AC00, $EB8C to pair 4 $BF12, $EE8F to pair 5 $802B and $EC02 to pair 6 $B200.

Separated non-code using operand references, screen row and attribute repetition, packed nibble fields, pointer and tile arrays, uniform tails and instruction-stream inspection. Checked candidate islands for varied legal streams, memory operations, return patterns and fixed-window calls. Pair 0 repeated map pages, pair 1 similar pages except the transition routine, pair 2 palette and screen assets plus cinematic code, pair 3 display records and movement helpers, pair 4 stream and direction data, pair 5 music and object templates, pair 6 sprite records and rendering. Generic spans group heterogeneous data. Specific layouts and consumers for every record remain open. Header and declared CHR size independently bound pattern backing. No switchable code inferred from a reference without checking instructions.

Short boundary review for commentary:
- Pair 5 $8024 composes both audio calls also paired at $C2DF. $8039..3A is an inert EA pair after the $802B wrapper returns. The wrapper and $81F0 both transfer to $803B past both bytes. Their repeated NOP value, independent flanks and absence of a control edge into them support inter-routine fill without claiming original purpose.
- Pair 4 $BF00..02 self-address bytes after the packed rows are generic. The apparent ORA would lose both result and flags at the independent $BF03 default taken from $BF17. No instruction claim from the apparent decode.
- Fixed $D6A7 calls the established object removal helper then returns. $E0ED saves and restores direction around $E18B and $F18C. $E10D/$E121/$E134 are matching signed direction transforms into $0302,X. $E155 sets Y and calls $EB87 before falling into the shared consumer of $20. $EC06 hides remaining four-byte OAM entries using cursor $13. $F186 clears the $0304,X field used on either side. $E956 PLA/TAX/RTS consumes one saved X above the return address, matching the $E8BF save and exact $E970 restoration pattern, bracketed by related stack paths. This is a supported static epilogue contract only. No actual caller inferred. Independent review should retain these distinctions.

The scenario ledger supersedes exploratory runs. Traces sampled specific windows with zero detail retention, aggregate drops zero, per-scenario contextual roots and counts in ctx*.json. Natural and artificial claims are separate. Landing, inventory and gear are cumulative milestones. Use fresh boot and explicit releases, then save snapshots at listed frames. An early 140-frame traced probe timed out after 61 frames. Only frame inspection used that partial run, later coverage windows were cleared. Long background probes interrupted before evidence collection were superseded by bounded interactive runs. No further lead depends on forcing the failed boss shortcut or retrying 4953481.
## Pass 001 structural results

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal map union checked without duplicates. All 599 regions have evidence, 50 labels. Code 20270 bytes, other data including header and CHR 241890. Execution separate at 3987 ROM instruction starts (8271 bytes) of 9732 starts, including artificial scenarios. No unknown intervals. Structural pass complete pending independent review. Commentary and editorial work remain.

|Physical bank|Code|Data/image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|67|8125|8192|0|
|PRG 4|233|7959|8192|0|
|PRG 5|742|7450|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|698|7494|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|200|7992|8192|0|
|PRG 10|1642|6550|8192|0|
|PRG 11|314|7878|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|776|7416|8192|0|
|PRG 14|7624|568|8192|0|
|PRG 15|7974|218|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical to input SHA-256 80765b085166240a2635a120ae6fc641011b44d49f2d3d96624ed3f507193f8c. map.validate succeeded, [internal store](state.json) saved, [current](../maps/current.json) exported and [checkpoint](../maps/pass-001.json) validated. [Generated assembly](../generated/pass-001/game.asm). No initial leads or lead IDs. [Scenarios](scenarios.json) include normal and patched execution, gains and adverse results. [Toolkit issues](toolkit-issues.md) — no toolkit issues found. Scratch 4 KiB and 23 GiB free at handoff.

