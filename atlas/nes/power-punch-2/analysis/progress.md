# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly active

Input is the initialized workspace. No prior checkpoint or leads. Baseline pending.

Baseline and inspection verified via run.py, SHA-256 as workspace.json. [Boot sample](boot.json) records the first 14 frames, no input, 840 unique instruction roots, aggregate drops zero. MMC3 starts [0,1,14,15], reset sets [12,14,14,15], then $E0FA writes R7 in mode 1, making bank 14 resident at $8000 and selecting $A000. Vector discovery static-only returned 18 candidates, indirect handlers via $5A/$5C and bank propagation require further context. Structural map pending candidate review.

Structural review in progress via [graph.py](graph.py) with toolkit opcode lengths, static call/branch walk, mapper wrappers, dispatch tables and IRQ installs. $F76C uses $02D1 indexed from 1 for gameplay, table entries $F831/$F84D. $0387/8 loaded at $F7FA-$F800 feeds $FF43. Reviewed actor callbacks across all 14 entries including transient intro #14, distinct from $E822 completion threshold 14. Idle title/menu trace roots and first artificial fight via [first.json](first.json) matched the graph. [NES-01](toolkit-issues.md) explains initially idle buttons.

### Pass 001 · verified, incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

22,375 code bytes and 370,853 data bytes including header and images. All 256 internal regions have structural evidence, Static. No prior leads. File $006B4–006B6 and $1E0AD unresolved despite rounded percentage. See [investigation](investigation.md) for evidence and tests. Full commentary review pending. [Scenarios](scenarios.json) cover ordinary menu, password, training, sparring and live first bout, artificial later leagues, boss and belt victory. [Counts](pass1-counts.txt) list sampled instruction starts and incremental gains by trace, 3,362 unique starts spanning 6,976 instruction bytes across both route classes. Natural replay by itself accounts for the first seven count rows. No conflicts or aggregate drops, detailed events intentionally discarded. [Toolkit report](toolkit-issues.md) has one confirmed controller API/documentation mismatch, no blockers.

map.validate succeeded. Internal state, current export and [checkpoint map](../maps/pass-001.json) agree. [Rebuild](pass-001-verification.json) byte-identical with workspace SHA-256. Header 16/16 data, CHR slices 0–31 each 8192/8192 image, zero unknown.

|PRG 8 KiB|Code|Data|Classified|Unknown|
|---|---|---|---|---|
| 0 | 2825 | 5364 | 8189 | 3 |
| 1 | 225 | 7967 | 8192 | 0 |
| 2 | 1760 | 6432 | 8192 | 0 |
| 3 | 246 | 7946 | 8192 | 0 |
| 4 | 79 | 8113 | 8192 | 0 |
| 5 | 58 | 8134 | 8192 | 0 |
| 6 | 34 | 8158 | 8192 | 0 |
| 7 | 54 | 8138 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1078 | 7114 | 8192 | 0 |
| 10 | 29 | 8163 | 8192 | 0 |
| 11 | 96 | 8096 | 8192 | 0 |
| 12 | 192 | 8000 | 8192 | 0 |
| 13 | 1450 | 6742 | 8192 | 0 |
| 14 | 6534 | 1658 | 8192 | 0 |
| 15 | 7715 | 476 | 8191 | 1 |

## Round 1 · Commentary active

Input pass-001, verified identical. Four unknown bytes deferred to redirect.

### Round 1 · Commentary handoff

[Readability completed](../commentary/progress.md) for pass-001, 258 scaffold entries and 623 units. [Verification](../commentary/verification.json) byte-identical to input and [reading copy](../commentary/reading-after.asm) refreshed. [Redirect questions](../commentary/uncertainties.md) cover $006B4–006B6 and $1E0AD. No classification changes, no deferred classified source and no final editorial audit. [Toolkit report](toolkit-issues.md) retains NES-01, one confirmed nonblocking API mismatch. No new findings.

## Round 1 · Redirect active

Input pass-001 and verified commentary. Investigate both residuals and review competing claims.

### Round 1 · Redirect handoff

pass-001 unchanged. [Review](redirect/r1/review.md) and [exact complement](redirect/r1/check.txt) cover four bytes. [R1-WORK-JUMP](leads.json) proposes three Static Code bytes $006B4–006B6 after comparison of independently bounded indirect helpers, no entry claim. Zero bytes accepted here. $1E0AD remains ambiguous despite vector installation and interrupt stack audit. [Artificial milestones](redirect/r1/milestones.md) include closing art, credit roll, title return and TKO. No residual fetch in those samples. No additional actionable continuation identified. [Toolkit report](toolkit-issues.md) retains one confirmed nonblocking issue NES-01, no new findings. Return to disassembly for independent review.

## Round 2 · Disassembly active

Input pass-001. Review R1-WORK-JUMP, preserve r1 evidence and existing commentary.

### Pass 002 · verified, incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

22,378 code and 370,853 data bytes across 257 Static regions with evidence. All prior regions unchanged. Internal state matches current export and [pass-002](../maps/pass-002.json). map.validate succeeded and [rebuild](pass-002-verification.json) was byte-identical to workspace SHA-256.

[R1-WORK-JUMP](leads.json) verified, +3 Code at file $006B4–006B6, bank 0 $A6A4 [14,0,?,15]. Reproduced [scan](redirect/r1/check.txt) against pass-001 before annotation. OfferWorkout selects TitleBank 0 via $E0FA (R7, mode 1). Workout's JSR at $A653 fixes menu start $A6A7 independently of RTS at $A6A3. analysis.decode finds exactly one terminal indirect jump, no resolved successor. Both other PRG copies immediately follow RTS and have split pointer writers and JSRs ($8BC0, $F514). This shared placement and stack contract favor a helper over an isolated record with no matching table or indexing. No entry, callback or execution inferred. Commentary should refresh region 257 JumpViaWorkPointer.

Only $1E0AD remains, bank 15 $E09D [?,?,?,15]. [Interrupt review](redirect/r1/review.md) leaves an unused RTI hypothesis and a literal or separator equally unanchored. No smaller slice. Revisit with evidence of a stack-compatible installer or layout rule. No useful forced execution or gameplay retry. Reused [scenarios](scenarios.json) through ordinary workout and first bout, artificial league changes, championship, [credits and TKO](redirect/r1/milestones.md). No new fetch observations. [Pass 001 sample](pass1-counts.txt) separately covers 6,976 instruction bytes. [Toolkit report](toolkit-issues.md) retains NES-01 controller input mismatch, no new findings.

Header 16/16 data. CHR banks 0–31 each 8192/8192 image. Zero unknown in both.

|PRG|Code|Data|Classified|Unknown|
|---|---|---|---|---|
|0|2828|5364|8192|0|
|1|225|7967|8192|0|
|2|1760|6432|8192|0|
|3|246|7946|8192|0|
|4|79|8113|8192|0|
|5|58|8134|8192|0|
|6|34|8158|8192|0|
|7|54|8138|8192|0|
|8|0|8192|8192|0|
|9|1078|7114|8192|0|
|10|29|8163|8192|0|
|11|96|8096|8192|0|
|12|192|8000|8192|0|
|13|1450|6742|8192|0|
|14|6534|1658|8192|0|
|15|7715|476|8191|1|

## Round 2 · Commentary active

Input pass-002 after accepting R1-WORK-JUMP. Refresh source and verify.

### Round 2 · Commentary complete

[Pass 002 source review](../commentary/progress.md) covers all 258 entries, 624 units, no classified backlog. Preserved [prior commentary](round-2/commentary/progress.md). Verified byte-identical and refreshed reading copy. Only physical $1E0AD unresolved, see [limitations](../commentary/uncertainties.md). No new structural lead.

## Round 2 · Redirect active

Input pass-002, verified updated commentary. Reassess sole residual against r1 rejection.

[Redirect r2 review](redirect/r2/review.md) completed. No new leads, 0 proposed/accepted. Pass-002 sole unknown $1E0AD, bank 15 $E09D. Split address and frame review found no supported installation or independent convention discriminating RTI from literal/spacer. Reused completed late progression. Incomplete pending coordinator review.

### Coordinator rejection review · pass-002

Inspected the [r1 comparison](redirect/r1/check.txt), [r2 checks](redirect/r2/check.txt), [rejection review](redirect/r2/review.md) and current source at TitleLoop, InitializeRam, Nmi, Irq, IRQ installs, synthetic $83B9 stack setup and password loads. The surrounding jump and independently called RAM helper bound the byte exactly. NMI's four saves exclude a direct bare RTI on that path only. IRQ remains mechanically possible. The $9D immediates are display pointer high bytes, and the split dispatch tables target other routines. These observations limit identified entry paths without requiring live entry for static code. Unlike R1-WORK-JUMP, this single byte has neither a discriminating operand nor a repeated standalone contract. No independent separator pattern supports non-code either. No narrower claim or useful changed test remains. Accept terminal incomplete subject to final editorial and verification checks.

### Round 2 · Final acceptance active

Input pass-002 with verified commentary. No outstanding leads.

## Round 2 · Terminal handoff · classification incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 byte unknown).

[Final handoff](handoff.md) at pass-002. Sole residual file $1E0AD. R1-WORK-JUMP accepted, no pending proposals. [Editorial audit](../commentary/editorial-audit.md) passed with 258 regions and 624 units. [Verification](../commentary/verification.json) byte-identical. [Toolkit report](toolkit-issues.md) retains one confirmed nonblocking controller mismatch. Archive options preserve redirect decisions, milestones and earlier commentary conclusions. Only duplicate historical phase instructions are omitted. No archive or publication performed.

## Round 3 · Disassembly pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Complete under the user’s explicit exception. The pass-002 physical complement was exactly `[[123053,1]]` (offset, length). Region 258 alone adds generic Data with Manual provenance at file $1E0AD–$1E0AD, PRG 15 $E09D [?,?,?,15]. The reset jump and InitializeRam bound the byte. [Prior review](redirect/r2/review.md) found no handler installation or spacing rule to distinguish a detached RTI from a literal or separator. Meaning and reachability remain unknown. Confidence 0.5 records the ambiguity. No new gameplay or research. [Lead outcomes](leads.json) unchanged.

Every PRG bank 0–15 and CHR slice 0–31 has 8,192 classified and zero unknown bytes. The header has 16 classified and zero unknown. PRG 15 now has 7,715 code and 477 data bytes. All 257 Static regions remain unchanged. State and current export match the validated [checkpoint](../maps/pass-003.json). [Rebuild](pass-003-verification.json) was byte-identical. [NES-01](toolkit-issues.md) remains nonblocking. The [previous handoff](handoff.md) and its editorial acceptance cover pass-002.

[Pass-003 handoff](pass-003.md)

## Round 3 · Commentary complete

Input and output pass-003. [Current commentary](../commentary/progress.md) reconciled the Manual Data boundary, preserved pass-002 under analysis/round-3/commentary and reviewed all 258 regions and 624 units. No structural leads consumed or produced. [Verification](../commentary/verification.json) byte-identical with refreshed reading copy.

## Round 3 · Redirect closure

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Sorted all 258 [pass-003 regions](../maps/pass-003.json) and verified contiguous coverage without overlaps. Unknown complement `[]`. The map, source and ROM hashes match the byte-identical [disassembly](pass-003-verification.json) and [commentary](../commentary/verification.json) checks.

[Lead history](leads.json) retains R1-WORK-JUMP as verified. No added, updated or ready leads. Only the user-authorized Manual Data byte at [file $1E0AD, PRG 15 $E09D](../commentary/source/game.asm#L9214) changed. The [prior review](redirect/r2/review.md) still leaves a detached RTI, literal or spacer plausible. Meaning and reachability remain open. The [other uncertainties](../commentary/uncertainties.md) concern classified regions and supply no new structural evidence. Closure only, with no gameplay, further research or classification changes. Ready for editorial audit.

## Round 3 · Final acceptance and terminal handoff

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-003](pass-003.md) remains the input and output checkpoint. Static evidence covers 393,231 bytes. The user-authorized Manual Data exception covers exactly one additional byte, decimal [[123053,1]]. Its meaning and possible RTI role remain unresolved. No lead changes. Store and exported map revalidated. [Strict audit](../commentary/audit.json) passed for 258 regions and 624 units, with a fresh byte-identical rebuild and refreshed reading copy. [Archive options](../archive-options.json) retain the fallback, prior conclusions and final handoff. Only duplicate historical instructions are omitted from additional Markdown. NES-01 remains nonblocking. No archive, publication or cleanup performed.
