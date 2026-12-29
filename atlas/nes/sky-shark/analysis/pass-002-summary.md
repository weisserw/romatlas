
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
