# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no baseline or leads. Pending first verified checkpoint.
## Round 1 evidence

No incoming leads. Verified the raw baseline (analysis/baseline-verification.json). Worked locally with configured MMC5 binary, SHA in workspace.json. See analysis/scenarios.json for fresh-start routes, analysis/gameplay.md for controls and research. Unknowns are physical, half-open.

* Inspected vectors at file 4000A. Reset F500 with slots [31,31,31,31], NMI F641, IRQ FF34. Static discovery from these roots with observed edges off yielded 23 candidates and no diagnostics. Boot contextual discovery reached its default 1000 budget by frame 40 (analysis/r1boot.json retained as partial hypotheses, not coverage). Used physical instruction hits separately. Capacity zero intentionally drops details. Aggregate drops zero. Unknown slots in views are not assumptions about RAM. F53D sets $5116 then $5113–15. Gameplay has [variable,variable,30,31], $6000 RAM 5 in sampled states and no RAM in high slots. Music call at FE44 temporarily selects [28,29] and enters 8000/8450. Native views encode only relevant slots and fixed runtime contract, not a promise across arbitrary mapper writes.
* analysis/regions1.py and scan2.py identify 866 E414 JSR veneers. The interpreter pulls the caller return into 08:09 and the prior link into 00:01, adds inline signed word to frame and advances past two parameters, then reads opcodes via 06:07. Split low/high 256-byte lookup at EC29/ED29. Veneers consistently follow entry jumps, CF returns or D6 plus destination, including jumps to earlier script blocks. Slot inference uses clustering of absolute local words naming those exact veneers, entry jump destinations, native control targets and observed windows. Banks 1,2,9,12,14,16 use 8000. Banks 0,3–8,10,11,15 use A000. Bank 14 continues into 15. This is a supported link view, not evidence every entry was selected. Data classification of interpreted bodies means non-6502. Numeric operands, messages and lookup tables can share a region without claiming exact script extent.
* Scanned for native islands beyond veneers using legal instruction runs, branch/JSR/JMP targets, characteristic stack access, nearby strings, RTS and inline idioms. Explicit ranges in regions1.py. D84E and D8AB pull return links, consume three inline bytes in banks 8 and 11. Checked relative and same-window or runtime direct targets against boundaries, no disagreements. FC2C–31 initially decoded plausibly but indexed read in multiplication and misaligned branch expose six constants. EE76/77 indexed base aliases JMP operand, actual following words EE78:EED6 land on routine entries as do F911:F94F. Routines have structural calling contracts only where unobserved. Check gaps against future traces, especially short helper or data islands that resemble script.
* analysis/build1.py records exact mapping recipe from empty state. Data inspection included script-transfer and native reference survey, regularity and string scans (survey.py), exact repeated FF suffixes and explicit bank-tail checks. Roster banks 24 and 25 each fit 255 records with 22 ASCII/NUL bytes and eight parameters each. Paired state arrays in 26/27 have matching boundaries and aligned zero fields. Bank 28 channel initialization walks relative offsets from $8500. Note patterns continue into 29. CHR is a separate 128 KiB PPU pattern address space per header, no claim of use for every tile.

All 17 program-bank first JMPs land at E414 veneers. Shared target $E10C is file 3E11C, a JSR followed by zero frame adjustment. No globally stable $6000 mapping asserted. Execution coverage means 2043 unique instruction starts in three aggregate files, independent of static role and untraced gameplay. Other exploratory sessions included a 10-frame timeout followed by a fresh run and menu discovery with disconnected roots (r1menu.json, only 23 candidates). The older r1trace.py used budget instead of max_instructions and repeated pages after the end. Its output is historical only. Use r1cov.py for physical aggregates.

Incomplete. Residuals at [16+8192*b,19+8192*b) for b=18..27 and [0x3EBA5,0x3EBA7). Eight headers begin JMP $0000 (possibly placeholder descriptors or genuine trampolines), two 21/22 have JMP $E10C matching program banks but no slot proof here. Redirect should trace the $F96B slot writer, infer data-bank access convention from script and common service callers, test whether the same loader requests execution. Default $EB95/96 zeros are selected by reserved opcode table entries, potentially intentional BRK paired with RTI IRQ and $EB97 dispatch restart versus sentinel padding. Test the stacked PC behavior and whether these defaults structurally form traps without requiring natural selection. No ready leads were provided or rejected.

Ending research found text at 1F04B referenced at 1C39F via 8E 3B B0 before E9 1D C8 08. Script uses $7ABD/$7AB2 and surrounding software arguments. Need the controlling branch and valid winner state before invoking that script. Emulator writes support internal RAM only. No supported PRG RAM ownership patch found. Avoid arbitrary internal edits. Late scenario substitutes advanced state but does not establish victory.

Validated map.annotate store, saved analysis/state.json and exported maps/current.json. pass-001 verified, then corrected bank 28 initial LDX evidence (analysis/fix1.py). Authoritative [pass-001a verification](pass-001a-verification.json), [map](../maps/pass-001a.json) and [source](../generated/pass-001a/game.asm) verify byte-identical to workspace ROM. Commentary pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
ROM classification: 99.99% (393200 / 393232 bytes classified; 32 bytes unknown).
Code 19174 non-code 374026 Observed bytes 4164 regions 2985 with evidence 2985 labels 38

| Physical bank | Code | Data incl. graphics and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 204 | 7988 | 8192 | 0 |
| PRG 01 | 87 | 8105 | 8192 | 0 |
| PRG 02 | 195 | 7997 | 8192 | 0 |
| PRG 03 | 135 | 8057 | 8192 | 0 |
| PRG 04 | 207 | 7985 | 8192 | 0 |
| PRG 05 | 63 | 8129 | 8192 | 0 |
| PRG 06 | 132 | 8060 | 8192 | 0 |
| PRG 07 | 120 | 8072 | 8192 | 0 |
| PRG 08 | 4272 | 3920 | 8192 | 0 |
| PRG 09 | 1079 | 7113 | 8192 | 0 |
| PRG 10 | 165 | 8027 | 8192 | 0 |
| PRG 11 | 2067 | 6125 | 8192 | 0 |
| PRG 12 | 373 | 7819 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 126 | 8066 | 8192 | 0 |
| PRG 15 | 60 | 8132 | 8192 | 0 |
| PRG 16 | 123 | 8069 | 8192 | 0 |
| PRG 17 | 0 | 8192 | 8192 | 0 |
| PRG 18 | 0 | 8189 | 8189 | 3 |
| PRG 19 | 0 | 8189 | 8189 | 3 |
| PRG 20 | 0 | 8189 | 8189 | 3 |
| PRG 21 | 0 | 8189 | 8189 | 3 |
| PRG 22 | 0 | 8189 | 8189 | 3 |
| PRG 23 | 0 | 8189 | 8189 | 3 |
| PRG 24 | 0 | 8189 | 8189 | 3 |
| PRG 25 | 0 | 8189 | 8189 | 3 |
| PRG 26 | 0 | 8189 | 8189 | 3 |
| PRG 27 | 0 | 8189 | 8189 | 3 |
| PRG 28 | 1003 | 7189 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 2151 | 6041 | 8192 | 0 |
| PRG 31 | 6612 | 1578 | 8190 | 2 |
| CHR 00–15, each | 0 | 8192 | 8192 | 0 |

## Round 1 — commentary active

Input pass-001a, verified identical. No lead IDs consumed or produced. Classification reported to user. Redirect to revisit prefixes, traps and campaign transitions after readability gate.

## Round 1 — commentary handoff

[Progress and verification](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md). All classified source addressed, 32 unknown bytes retained, byte-identical rebuild and refreshed reading copy. Check bank 1 at file $2EE1 first. The script invocation at $261E directly targets this possible native island. No incoming lead IDs or map changes. Editorial acceptance pending.

Round 1 commentary completed on pass-001a without map changes, including second review of VM conditions, RAM fields and loops. All current classified source covered, identical rebuild and refreshed reading copy ([handoff](../commentary/progress.md), [verification](../commentary/verification.json)). No lead IDs. [Structural questions](../commentary/uncertainties.md) add bank 1 native code and a victory transition contract.

## Round 1 — redirect active

Input pass-001a and revised commentary. No incoming lead IDs.

### Round 1 redirect handoff

R01-native completed against pass-001a revised commentary. [Results, recipes, exact residuals](redirect/r01-native/results.md). Added R01-column (182 data to code plus 41 table), R01-entry (6), R01-null (24), R01-reserved (2) in leads.json. Zero accepted here, still 32 unknown. Independent disassembly review needed. All decoded direct script calls checked. Hex deployment by normal controls and artificial Oda victory plus terminal screen captured. No evidence of normal reserved opcode selection, asset bank entry or natural victory. No other concrete actionable avenues identified in this review.

## Round 2 — disassembly active

Input pass-001a, R01-column, R01-entry, R01-null and R01-reserved pending independent review. Preserve revised round 1 commentary for migration.

## Round 2 disassembly handoff from pass-001a to pass-002

All four leads verified as structural claims, Static. [Prior research and routes](redirect/r01-native/results.md), [annotation recipe](r2map.py), [reserved dispatch test](r2trap.py), [stack results](r2dispatch.log). Physical hex offsets half-open. High windows use ROM where specified, fixed 30/31 and sample RAM5 at $6000. Unspecified slots are unconstrained. No natural use inferred.

* R01-column. Rechecked file 261E E9 D1 8E 04 following argument pushes, CF immediately before 2EE1, and the complete 6502 path. Slot 1 bank 1 stays while service 3 swaps slot 2 for F3 then restores from 070E. Four bytes from software stack +2, two source bases A3C4/B2C4, wait on $5204 bit 6 then 30 stores into ExRAM with Y increment 32 and page carry. Service $12 scroll, $7AA5 equal $30 special case else subtract $10 then shift left three. All three JSRs to 8F79 push ordinary return before synthetic RTI frame to 8F85 and RTS. This rules out script continuation at 2EE1..2F97. At 2F97..2FC0 permutation 0..37 bracketed by FF after leading zero. Opposed prompt scans and the 1-based lookup at revised source L8279 doubling into bank 20 B720 pairs distinguish fief order from more instructions. Split adjacent year, error and repeated format strings plus palette-like groups through 3124. No exact palette usage assumed.
* R01-entry and R01-null. Compared all 32 bank prefixes. Ten four-byte asset headers at 10+2000*b for b=18..27. First three of 21/22 match 0/3/8/30/31, shared JMP E10C to fixed E414 veneer. CallMappedBank pushes FA5D before indirect window entry, restoring at FA5E. Independent of incoming slot for these JMPs. Both conditional aliases retained. Asset access alone would also fit data, but target and return protocol exactly match working program convention. Eight other prefixes share 4C0000 before aligned, dissimilar arrays. Dispatch rewrites $0000 as Link on every selection, so stable RAM routine incompatible with ordinary invocation. Scenario copy also transfers that prefix as data. Classify null placeholders. Reopen only with distinct upload contract or contradictory execution evidence.
* R01-reserved. Recombined EC29/ED29. 80,91..9F,CE,EB..FE all select EB95. FF alone selects EB96. File 3EBA5..3EBA7 isolated between indirect transfer and jump back to E458. Paired BRK and skipped signature explain exact alignment, unlike arbitrary sentinel data. Artificial cmd.snap test first hit NMI after one operation (r2trap.log), so restored and advanced 2200 operations per case, no buttons, [2,13,30,31], RAM5. Set ScriptPC at 06 to 0400, opcode there to 80 or FF, PC E458. Up to 26 operations. Stack 01DB..DD B4 97 EB with 80, FF34 RTI and EB97 JMP back with SP DD. FF stacked B4 98 EB, CLI then CPX, repeated interrupt returns to EB9B with A1 9B EB (break flag clear). The predicted later BRK/RTS path was not reached in this trial. FF does force execution of the signature under artificial input but lacks supported alternate handler semantics. Revisit if independent FF control contract appears. No unchanged retries warranted.

Reused scenario evidence including ordinary battle deployment, artificial victory and terminal screen. More gameplay would not discriminate the remaining semantic alternatives. 2043 prior aggregate instruction starts, no new natural trace coverage. Verified contiguous physical partition with no Unknown, map.validate, saved state and current export, [checkpoint map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Disk 22G free, scratch 316K. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Classification complete. Overall incomplete pending revised source migration, full commentary and editorial verification. Replace PossibleBankCall and old prefix and trap uncertainties, keep FF qualification.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
Code 19363 non-code 373869 Observed bytes 4164 regions 3008 with evidence 3008 labels 53

| Physical bank | Code | Data incl. graphics and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 204 | 7988 | 8192 | 0 |
| PRG 01 | 269 | 7923 | 8192 | 0 |
| PRG 02 | 195 | 7997 | 8192 | 0 |
| PRG 03 | 135 | 8057 | 8192 | 0 |
| PRG 04 | 207 | 7985 | 8192 | 0 |
| PRG 05 | 63 | 8129 | 8192 | 0 |
| PRG 06 | 132 | 8060 | 8192 | 0 |
| PRG 07 | 120 | 8072 | 8192 | 0 |
| PRG 08 | 4272 | 3920 | 8192 | 0 |
| PRG 09 | 1079 | 7113 | 8192 | 0 |
| PRG 10 | 165 | 8027 | 8192 | 0 |
| PRG 11 | 2067 | 6125 | 8192 | 0 |
| PRG 12 | 373 | 7819 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 126 | 8066 | 8192 | 0 |
| PRG 15 | 60 | 8132 | 8192 | 0 |
| PRG 16 | 123 | 8069 | 8192 | 0 |
| PRG 17 | 0 | 8192 | 8192 | 0 |
| PRG 18 | 0 | 8192 | 8192 | 0 |
| PRG 19 | 0 | 8192 | 8192 | 0 |
| PRG 20 | 0 | 8192 | 8192 | 0 |
| PRG 21 | 3 | 8189 | 8192 | 0 |
| PRG 22 | 3 | 8189 | 8192 | 0 |
| PRG 23 | 0 | 8192 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 0 | 8192 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 0 | 8192 | 8192 | 0 |
| PRG 28 | 1003 | 7189 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 2151 | 6041 | 8192 | 0 |
| PRG 31 | 6613 | 1579 | 8192 | 0 |
| CHR 00–15, each | 0 | 8192 | 8192 | 0 |

## Round 2 — commentary active

Input pass-002. All R01 leads verified. Classification reported to user. Preserve revised round 1 tree before migration.

Round 2 commentary completed with no lead changes on pass-002. [Handoff](../commentary/progress.md) covers the preserved prior tree, complete migration, 3008 entries, 1552 unit records, refreshed reading copy and [byte-identical result](../commentary/verification.json). Final audit pending.

## Round 2 — redirect active

Input pass-002 and current commentary. Four R01 leads verified, zero unknown bytes. Review remaining concrete issues before final acceptance.

Round 2 redirect R02-domain completed on unchanged pass-002. [Banked callback and display evidence](redirect/r02-domain/results.md) resolves 93 vector entries and hands source labels to editorial review. Zero map changes, no leads added or updated, four R01 verified. 393232 classified, 0 unknown. Commentary verification unchanged. Final audit remains pending.

## Round 2 — final editorial acceptance active

Input pass-002 after R02-domain. Integrate the mapped callbacks and sprite evidence before final audit. No ready leads.

## Round 2 terminal handoff — whole-ROM classification and editorial acceptance complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) remains current. Verified a contiguous partition with evidence on all 3,008 regions, 19,363 native code bytes and 373,869 other bytes including VM instructions. Configured store and map validation both returned ok. The state, exported map, checkpoint map and frozen commentary inputs match SHA-256 d8a204f2398ed6b2a7a86f5b808a274d0b066e341bcd181ec9e759f8b52f2c75. See [per-bank evidence](r2notes.md) and [lead history](leads.json). All four R01 leads verified, no pending leads or new IDs in editorial review.

The [final review](../commentary/editorial-audit.md) incorporated R02-domain and the training choices. [Audit](../commentary/audit.json) passed 3,008 regions and 1,570 unit records. The [fresh build](../commentary/verification.json) matches original SHA-256 148c5a3c33f075410496ed7e838e4def64592cbc01da7614876af9173450ff68. Checked current source hashes and [expanded reading copy](../commentary/reading-after.asm) against the audited files.

[Scenarios](scenarios.json) distinguish ordinary deployment from artificial victory and the separate final-screen shortcut. Recorded coverage of 2,043 instruction starts is partial. The [uncertainties](../commentary/uncertainties.md) include alternate FF behavior, RAM aliases and visual semantics. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain both investigations, the disassembly handoff and prior commentary findings. All 20 Markdown files accounted for under the archive selection contract. Only superseded copies of commentary instructions marked for omission. Disk 22G free, scratch 316K. No archive, publication or cleanup performed.
