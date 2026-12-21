# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 disassembly · incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounding only. 37330 code, 224828 data including header, text and image. 747 classified regions with evidence, 67 labels, commentary pending. 4084 observed opcode starts covering 9197 instruction bytes (5592 natural first, 3605 additional artificial). Counts from state.json, physical bytes, including the $DFFF operand in next bank.

|PRG bank|Code|Data|Unknown|Observed bytes|
|---|---:|---:|---:|---:|
|0 through 6 each|0|8192|0|0|
|7|3984|4208|0|682|
|8|3728|4464|0|950|
|9|4494|3698|0|549|
|10|2728|5464|0|1173|
|11|2071|6121|0|999|
|12|7200|991|1|68|
|13|1339|6853|0|720|
|14|4162|4029|1|1165|
|15|7624|568|0|2891|
|Header|0|16|0|0|
|CHR 0 through 15 each (8 KiB)|0|8192|0|0|

No incoming leads. [Scenarios](scenarios.json) and [gameplay](gameplay.md) record routes. Default per segment 30M ticks, 150s timeout (lib.py), trace detail capacity zero by design. An exploratory 180-frame traced attempt timed out at 30s and a longer replay was stopped, neither contributed claims. Use the saved shorter windows. Each d1/*.json trace contains summary (detail discarded, no aggregate drops) and physical opcode, PC, effective bank tuples. Incremental unique opcode gains in graph.py processing order n35 912, s0 1591, end0..4 256/27/350/1/1, s1/2/4/5/7/8/9 676/85/86/0/81/17/1. End captures cumulative. Avoid overwriting captures during replay.

[Baseline](baseline-verification.json) verified. map.validate passed, map.save to state.json, map.export to ../maps/current.json and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Frozen [map](../maps/pass-001.json) SHA256 38837300593248d9471344c8876020582baf779e2d419d79b8cfbc4b8b8368b3. [Source](../generated/pass-001/game.asm). No blockers, [no toolkit issues found](toolkit-issues.md).

Redirect questions at file $199C5 (12:$B9B5) and $1CFCD (14:$CFBD), both $60. The former follows five stage heights indexed by $04B4 >> 1, just before separate setup at $B9B6. Check possible sixth constant vs subroutine return using related bank 12 patterns. The latter separates a DMC-like bitstream and SEI reset entry. Recover sound record $036B/$036C start and length constraints and compare endpoints. No direct JSR/JMP to either byte seen. Isolated RTS ambiguity remains, and no conclusion about liveness follows.

### Structural evidence pass 001

* d1/static.py and vectors use analysis.discover_context on validated $FFD6 SEI, $FD5D and $F649 saved-register prologues, 29 candidates before mapper barriers. d1/graph.py expands observations and independent contracts using toolkit decode-derived lengths (op), direct branches, jumps and ordinary calls. Static slots 14/15 in normal MMC3 mode, 7/11/13 at $8000, 8/9/10/12 at $A000. Treat unknown opposite bank locally, follow explicit constant $8001 other-slot wrappers, and local continuations under return with caller bank restored. Mode supported by $8000 selectors 0..7, save/restore templates and actual contexts. No conflicting starts or illegal instructions. Static graph spans exact instructions only. apply.py groups contiguous compatible views.
* Split dispatch tables in graph.py use paired load bases and identical index to proven indirect jumps. Widths 11, 7 (high first), 10, 29 respectively. The halves' displacement, following code boundary and handler contracts agree. Video handlers join $A3F0, sound handlers manipulate per-channel records, stage updates share setup and returns, raster handlers acknowledge or update video then restore Y/X/A and RTI. Static selection beyond observed traces unresolved.
* Isolated code roots in graph.py include bank 7 coordinate branch to $8488, frame waits via $03B4, score copy and register-preserving name entry. $9B93 prepares X for ten comparisons. Bank 8 stage-reset load rejoins store, sibling waits use same flags. Bank 9 $AE34 tests $03DE against $20 adjacent to the parallel $1F test. Bank 10 continuation after direct R6 writes processes scene/name PPU updates. Bank 11 veneers and short flag setters share channel tails. $9779 PLA/RTS matches $9713 exactly under identical saved-A compare-and-priority contract before the alternate acceptance path. Bank 12 isolated boss handlers check shared flags, use common mapper wrappers and exit with RTS. Four coordinate constant variants join $B631, $BAC7 mirrors neighboring indirect object copy preserving Y. Bank 13 $805D resets counters and rejoins $806A.
* d1/gaps.py and survey.py plus reference inspection support data evidence in apply.py. Banks 0..6 repeat map indices, packed attributes, pointer rows and coordinate records with bank-tail zeros. Apparent calls at $4428 and $8B6D occur across repeated records or attribute bytes without code continuity. No conflicting fetch or coherent control flow. Other gaps bounded by handlers show indexed tables, repeated graphic, sound or text patterns and uniform tails. Descriptive labels do not assert every record's layout. CHR separated by header.
* Select skip flag proved by 7:$9B95, 15:$F376 and 8:$A53F. Final victory JMPs $F230/$F242 enter $F3D3 from gameplay with balanced stack. Injection at frame wait in same top-level stack context enters X=0 normal completion, $049A=0 stage 9 selects $A666. end2.png confirms congratulations. No natural victory or password claim.

## R1 redirect · pass-001

[Plan](redirect/r1/plan.md), [rejection review and exact residuals](redirect/r1/review.md), [primary checks](redirect/r1/check.txt). R1-height and R1-sample blocked. Ten phases, five heights, last programmed DMC end $CFB0. No supported transfer or independent pattern settling either isolated byte. No proposals. See scenarios for completed phase and ending visits.

## Round 2 · pass-002 disassembly conclusions

The pass-001 internal complement was exactly [[104901,1],[118733,1]] in decimal physical offset and length, including the header. The user explicitly waived structural proof only for these two bytes. Both became unlabeled generic Data via map.annotate with Manual provenance and confidence 0. Meaning unknown. The [prior review](redirect/r1/review.md) still applies.

* R1-height at $199C5 (104901, length 1), PRG 12 $B9B5 [?,12,14,15]. Five selected heights leave a possible extra value or isolated RTS.
* R1-sample at $1CFCD (118733, length 1), PRG 14 $CFBD [?,?,14,15]. Playback through $CFB0 leaves possible unplayed data or isolated RTS.

Both leads remain unresolved as interpretations. No new research, gameplay, execution evidence or reachability claim. All 747 earlier regions unchanged. Of 262160 bytes, 37330 are code and 224830 are non-code including 2 manual fallback bytes. Evidence-backed count remains 262158. Header 16/0, each PRG bank 0–15 and each 8 KiB CHR block 0–15 has 8192/0 classified/unknown under this exception. Internal and portable maps validated. [Pass-002 verification](pass-002-verification.json) confirms byte identity.
