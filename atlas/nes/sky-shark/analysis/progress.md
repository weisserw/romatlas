# Disassembly progress

Initial workspace note — Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace with no baseline, checkpoints or incoming leads. Disk available 20 GiB, scratch absent.

### pass-001 · disassembly handoff

Sky Shark, likely US. [Investigation](investigation.md) records bank service contracts, inline and RTS tables, pattern and terrain matches, and [gameplay](gameplay.md). Start, combat, artificial later checkpoints, end-of-map wrap, game over and continue exercised. No separately confirmed final boss or victory. Next phase should review the whole current source, including static alternate entries, the $4413 physical bomb jump, RAM templates and [BIT skips](bit-skips1.json). No natural reachability claims from shortcuts.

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

### Round 1 · commentary active

Input pass-001, no lead IDs. Percentage reported. Full readability review due. Scratch 96 KiB, 20 GiB free.

Round 1 commentary completed on unchanged pass-001. [Handoff](../commentary/progress.md) records 733 regions, 908 units, fresh byte-identical verification and refreshed reading copy. Two provisional table corrections, no lead IDs assigned yet.

### Round 1 · redirect active

Input pass-001 and [uncertainties](../commentary/uncertainties.md). Check timing and pause tables, similar false paths and static-only claims. Scratch 96 KiB, 20 GiB free.

### Round 1 · redirect handoff

Input pass-001 unchanged, empty unknown complement, 196624 classified. [r1-flow](redirect/r1-flow/results.md) compared flags and alternate roots, decoded object streams and advanced the late spawn test from an earlier checkpoint. [Leads](leads.json) r1-spread and r1-pause propose 10 code bytes as data. r1-cues and r1-bomber refine 300 data bytes plus supporting stream notes. No accepted map edits. [Scenarios](scenarios.json) adds artificial large aircraft combat and destruction, no confirmed victory. No new toolkit issue. Free 20 GiB, scratch 96 KiB, no cleanup. Next independent disassembly review of all four.

### Round 2 · disassembly active

Input pass-001, r1-spread, r1-pause, r1-cues and r1-bomber. Scratch 96 KiB, 20 GiB free.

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

### Round 2 · commentary active

Input pass-002, all four r1 leads accepted. Percentage reported. Preserve round 1 and update changed material and dependencies.

Round 2 [commentary](../commentary/progress.md) complete on pass-002 with 741 regions and 912 units reviewed. Byte-identical verification and reading copy refreshed. No new lead IDs.

### Round 2 · redirect active

Input pass-002 and [uncertainties](../commentary/uncertainties.md). Scratch 96 KiB, 20 GiB free.

### Round 2 · redirect handoff

Input pass-002 unchanged. [r2-contracts](redirect/r2-contracts/results.md) traced narrow-type health and failed child allocation. Type $0C has a conditional nonnegative path. No evidenced script replacing the bomb JMP. No new or updated IDs, zero proposed or accepted bytes. All 196624 bytes classified, exact complement empty. Reused late aircraft, exit and course wrap with no separate victory claim. No new toolkit issues. 20 GiB free, scratch 96 KiB. Next final editorial audit and verification.

### Round 2 · final acceptance active

Input pass-002. Internal store, current map, frozen commentary baseline and checkpoint share SHA-256 4dc079021fca1fd6b39bcb016f05729368ed9d30fa1ac4daff80397017034af1. Configured binary store and map validation both returned ok. Checkpoint image compared identical. Archive selection includes both pass summaries, both redirect plans and results, and prior commentary findings. Only duplicate historical phase instructions are marked for omission.

### Terminal handoff · round 2 · pass-002

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and final editorial acceptance passed. Sorted by physical offset, the internal regions tile the input exactly with 14417 Code, 79944 Data, 92928 Image and 9335 Text bytes. All 741 evidenced region IDs, boundaries and kinds match the reviewed inventory. [Editorial findings](../commentary/editorial-audit.md) record the selector repairs and qualifications. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the [source](../commentary/source/game.asm) and input hashes. Checked the [reading copy](../commentary/reading-after.asm) and compared both rebuilt images directly against the input.

[Pass summary](pass-002-summary.md) and [leads](leads.json) cover four verified corrections and no pending leads. [Final redirect](redirect/r2-contracts/results.md) preserves remaining reachability limits. Late aircraft destruction was assisted and no distinct victory screen was established. [NES-01](toolkit-issues.md) remains a nonblocking missing feature. [Archive options](../archive-options.json) account for all eleven additional Markdown files, eight retained and three superseded instruction copies excluded. No archive, publication or cleanup performed. Disk free 20 GiB, scratch 96 KiB.
