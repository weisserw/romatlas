# Investigation ledger

Initial workspace note — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001

No incoming lead IDs. This was initial classification. Physical offsets below include the header, ranges half-open. [Flow review](flow1.py), [decoder](decode1.py), [structural assignments](build1.py), [trace routes](scenarios.json) and [map](../maps/pass-001.json) retain the primary checks. The builder was a one-pass script against an empty map. Do not reapply to current state.

* Reset $FF00, IRQ RTI $FF9E, RAM NMI JMP $07FD patched via $FE8C/$FE8E/$FEA8 words. Static discover_context with [0,1,6,7] and budget 160 each accepted 15/1/16 candidates at reset, IRQ and game NMI $D994. No budget stops. MMC1 stores and calls limit general propagation. $FFDB writes five PRG bits with mirror $FF. $D078 removes the return address, advances by one inline selector, uses three-byte entries at $FE00, and restores that mirror after a biased RTS call. Thus low pages [0,1], [2,3], [4,5] are resolved per dispatch with fixed [6,7]. A fixed-page null low pair is intentionally unspecified. Per-fetch contexts in traces. $8D31 reads a different inline stream, with $80/$81/$82/$84 command widths 1/3/2/33 and $83 terminating. Each continuation lands at valid code. The 6502 walker also follows ordinary branch and call edges and both entry contracts of [19 overlapping BIT skips](bit-skips1.json). The assembly prints BIT with the skipped instruction encoded in its operand. The alternate PC is documented individually.
* $87C2 masked title pages, audio high-bit commands, $951A object streams, $D14A sprite dispatch and $DCA5 flight states exhibit the same low/high or interleaved RTS bias. Table starts, parallel indexing, adjacent first handlers, register/cursor use and return into corresponding interpreters establish routines independently of selected cells. Null and non-callable slots are data. No decoding through inline operands. $5D18 pointer hypotheses checked with analysis.pointers count 99 stride 2 [2,3,6,7]. They progress by six to an independent contiguous object-frame run consumed at $9534. $61F2 and $6E10 position arrays contain 30 and 1062 nonincreasing 4-byte records respectively then zero coordinates. Cursor strides and comparisons at $9CD1/$9CEC separate them from scripts. The latter pointers all fall in $C000..$CD38. File $CDA3..$D010 exactly duplicates CHR at $2DDA3. PRG $30B2..$3BB2 equals the first 176 tiles at $2F010. Long repeated developer text in tile alphabet, monotone pitch and signed trajectory patterns, music commands and uniform bank fill are non-code. Remaining short gaps checked against indexed references, nearby dispatch, masks, palette and sprite patterns. Region evidence records each boundary. No full stream schema or use of each cell claimed.
* Static-only entries warrant editorial attention. The $83A1 PPU increment prefix connects directly to the $83A6 draw loop restoring PPUCTRL. $E08E uses both nametable bases and falls through into its own fill helper. $E0DD disables NMI and displays a terminated receiver message before external JMP $5000. That target remains unresolved. Physical $4413..$4416 is a weaker static inference. It is exactly one absolute JMP between the bomb setup RTS and the bomb update, bypassing tick preparation to $8483, the start of a self-contained hit test reading the same $53/$55/$56. A data word interpretation would also need to explain the opcode, exact internal boundary and surrounding shared bomb state. No actual caller asserted. The three matching alternate reset tails are decoded under the switchable upper-pair source view [0,1,2b,2b+1]. Their local vectors, repeated reset/copy/IRQ contract and immediate zero boundary justify structure, without asserting the upper pair persists after a mapper reset. $FF39 sources and $8526 are relocatable static PRG code. RAM fetches were counted separately.
* Gameplay outcomes and frame budgets are in [scenarios](scenarios.json). Natural air snapshot at 659. $067E=0C/$0379=01 triggers $DE94 next-stage timer and modulo-five $61 update, but terrain stayed at the runway. $44=2 instead invokes the life-loss flow. Restore air, set checkpoint $47/$49, terrain $5F, counter $61, palette $57. $9E39 loads coordinate and initializes spawns. Initial 182 frames showed only transition, so extend by 182 to see the encounter. These deliberate approximations do not guarantee correct palette/terrain combinations. Later ships, coastal targets, ground installation and end-of-course loop seen. $A02A decrements coordinates and $A037 resets them to $D0DF after underflow. loop2 $8002 to loopAfter $D050 with exact $AFF0/$A1F2 cursor reset supports a course loop. No distinct win or confirmed heavy bomber encounter. Last-life $21 and credits $07F0 edits separated game over from continue and new Get Ready. Repetition stopped after full structural coverage. Initial default-timeout probe stopped before completing 15 frames and was excluded. Saved windows used explicit budgets. No aggregate loss. No claim of hardware compatibility.

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

|Physical group|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|5595|2597|0|
|PRG 1|79|8113|0|
|PRG 2|3960|4232|0|
|PRG 3|79|8113|0|
|PRG 4|424|7768|0|
|PRG 5|354|7838|0|
|PRG 6|3325|4867|0|
|PRG 7|611|7581|0|
|CHR 0 through 15, each 8 KiB|0|8192|0|
|Total|14427|182197|0|

[Internal map](state.json) and [checkpoint](../maps/pass-001.json) counted via [report1.py](report1.py). No unknown intervals. All 733 regions have structural evidence, 101 have explicit labels and comments. Structural pass complete subject to independent review. Readability and editorial audit remain open. [Scenarios](scenarios.json) recorded 2947 unique physical PRG instruction starts spanning 6329 bytes, including 3658 natural and 2671 additional bytes after RAM edits. Twelve distinct RAM PCs excluded. Detail capacity zero intentionally dropped filtered bank switch detail, no contextual aggregate drops. No incoming leads. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte identical, map.validate and checkpoint validate succeeded. [Assembly](../generated/pass-001/game.asm). ROM SHA-256 9c8cf95217d723b062204cad49940c05ab6ece604d941c46682b6e161cf51987. Map SHA-256 29f0ceb6f88386478e50e519ef56f93d7d8085d2438e32bf0846cefed5019729. [Toolkit report](toolkit-issues.md) has one documented missing feature for RAM views, no confirmed or suspected bugs, no blocker. Free disk 20 GiB, scratch 96 KiB. No deletions.

### Round 2 · pass-002 disassembly handoff

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

|Physical group|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|5595|2597|0|
|PRG 1|79|8113|0|
|PRG 2|3956|4236|0|
|PRG 3|79|8113|0|
|PRG 4|424|7768|0|
|PRG 5|354|7838|0|
|PRG 6|3319|4873|0|
|PRG 7|611|7581|0|
|CHR 0 through 15, each 8 KiB|0|8192|0|
|Total|14417|182207|0|

[Four verified leads](leads.json) against pass-001, half-open physical file ranges, Static provenance. [Independent checks and edits](pass2.py) and [redirect evidence](redirect/r1-flow/results.md). PRG [2,3,6,7] for object page and [*,*,6,7] for pause. No unknown ranges.

* r1-spread verified. $58FD..$5901 four delays read at $98DD with Y masked to 3. LDY #$18 forces BNE. $9752+$10 independently selects $98F1.
* r1-pause verified. $DC3F..$DC45 six reversed PAUSED tiles. Matched six-cell paint and erase loops, LDA #0 forces BEQ, $DC08 jumps to $DC35.
* r1-cues verified. $6030..$603A five little-endian coordinates. X=8,6,4,2,0 compares both bytes. First reward pointer at $93AC selects the following $A02A. Updated group and primary stream evidence and $8403 caveat.
* r1-bomber verified. $C01C..$C02E script at spawn $82DF selects frame $62 and loops to $C019. Frame descriptor $A01A ends in type $1E. Its $8085 pointer selects $60E2..$61F2 including 34 child requests and final $94 $82. Heavy bomber identity likely.

Removing each false fallthrough independently from the pass-001 graph eliminates exactly its apparent instructions. No other starts lost. All retained ROM instruction spans from traces and [spawn](redirect/r1-flow/spawn.json) and [hit](redirect/r1-flow/hit.json) remain code. The latter samples show artificial $9603 and $833D/$836A, consistent with the [combat watches](redirect/r1-flow/finish.txt). Script boundaries use successful $90 allocation. Failure can leave operands unread. $CA4F's isolated frame-like triple remains data without asserting entry. Four 1x1 types list $8403, whose script interpretation would jump to $53A5. Preserve the alternate bomb JMP under its static state precondition. No live caller inferred.

Reused [scenarios](scenarios.json) including natural takeoff, edited checkpoints, combat, wrap, game over and continue. No unchanged replay or open structural test. No natural late encounter or victory claim. [Internal map](state.json) matches [checkpoint](../maps/pass-002.json) by region, 741 with evidence and 112 with names and comments. map.validate and checkpoint validation passed. [Assembly](../generated/pass-002/game.asm) [verified byte identical](pass-002-verification.json) to ROM SHA-256 9c8cf95217d723b062204cad49940c05ab6ece604d941c46682b6e161cf51987. Map SHA-256 4dc079021fca1fd6b39bcb016f05729368ed9d30fa1ac4daff80397017034af1. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no confirmed or suspected bugs or blockers. Disk free 20 GiB, scratch 96 KiB. Structural classification complete. Full current-source commentary and editorial verification pending. Refresh both provisional table notes, cue references, split script names and bomb caveat.
