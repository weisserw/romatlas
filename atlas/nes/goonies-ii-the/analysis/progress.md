# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is initialized mapper 2 workspace b0111c5c, no checkpoint or incoming leads. Baseline pending.

## Pass 001 · disassembly · incomplete

ROM classification: 99.99% (131078 / 131088 bytes classified; 10 bytes unknown).

| Physical 8 KiB bank | Code | Data including header and images | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 4947 | 3243 | 8190 | 2 | 390 |
| 1 | 5549 | 2641 | 8190 | 2 | 73 |
| 2 | 4097 | 4094 | 8191 | 1 | 62 |
| 3 | 1172 | 7020 | 8192 | 0 | 0 |
| 4 | 1587 | 6602 | 8189 | 3 | 1040 |
| 5 | 300 | 7892 | 8192 | 0 | 251 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 279 | 7913 | 8192 | 0 | 0 |
| 12 | 5140 | 3052 | 8192 | 0 | 642 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 4839 | 3352 | 8191 | 1 | 606 |
| 15 | 4805 | 3386 | 8191 | 1 | 630 |
| Total | 32715 | 98363 | 131078 | 10 | 3694 |

- File $012D2..$012D3 in 16 KiB bank 0, CPU $92C2, 2 byte(s).
- File $02083..$02083 in 16 KiB bank 0, CPU $A073, 1 byte(s).
- File $025F5..$025F5 in 16 KiB bank 0, CPU $A5E5, 1 byte(s).
- File $05D50..$05D50 in 16 KiB bank 1, CPU $9D40, 1 byte(s).
- File $08483..$08485 in 16 KiB bank 2, CPU $8473, 3 byte(s).
- File $1D580..$1D580 in 16 KiB bank 7, CPU $D570, 1 byte(s).
- File $1E3EF..$1E3EF in 16 KiB bank 7, CPU $E3DF, 1 byte(s).

Evidence on all 695 regions, 148 labels. 15316 instruction starts classified, 1819 directly observed. Natural sample covers 1473 starts and 2968 bytes, artificial tests add 346 starts and 726 bytes. Remaining code is static. Full commentary review pending.

The Goonies II. No incoming leads or prior classifications. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical with input SHA-256 b0111c5cdecde685c3589b43564f01eb378eda934648079a37a703195bec2ca5. map.validate passed, map.save [state](state.json) and map.export [current](../maps/current.json) match [checkpoint](../maps/pass-001.json), SHA-256 a8b497ebc830a605ce7d9ffb216b8d6fbfec0ba39d736a34d941cbcb1b120f32. [Generated assembly](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Verified structural batches and reachability

- Mapper 2. Physical file = 16 + 16384*pair + (CPU & $3FFF). Pair b maps slots [2b,2b+1,14,15]. Fixed code uses [null,null,14,15] when lower slots vary, actual fetched views retained in scenario evidence. $C1BC saves Y, $C1C0 selects the matching bank with the identity table. $C0B1 sets pair 2 for sprite assembly, $E257 selects 6, 0, 3, 0 in sequence for player, objects and rendering, $E313 sets 1 for adventures. $C1F7 temporarily selects audio pair 2 and restores $17.
- [Vector discovery](pass1/vector-discovery.json) confirmed 19 candidates from NMI, reset and IRQ at $C07C/$C008/$C0C9 until call barriers. [Discovery recipe](pass1/discover.py) tested pointer hypotheses separately. [Control-flow expansion](pass1/cfg.py) checked instruction starts, relative and absolute transfers, return paths, bank-selected entries and hand-inspected arithmetic, timer and display helper contracts. No final cross-boundary overlaps or unofficial candidates. $D4D7 pulls JSR return and selects a word at return+1+2*A. 58 inline blocks separated from handlers by adjacent targets, same-format handler paths, call-site contracts and synthetic return words. Special low/high pushes at pair 0 $8036 and pair 6 $80F7/$9346 resume at $80CC/$813B/$9366. $C19F, $C2AB, $DEA1, $DF91, pair 0 $9A27 and $A887 have known or complementary flags, no fallthrough to their constants.
- [Pattern parser](pass1/assets.py) followed $C219 lists and $C258 repeat/literal grammar through exact FF terminators. 38 unique transfers, 46,925 bytes. This corrects the preliminary hand count. [Annotation decisions](pass1/annotate.py) also distinguish dialogue, maps, room descriptors, exits, audio, sprite records, screen tile lists, bank tails and vectors. Paired indexes, series, small repeated fields, FF ends and non-instruction patterns were checked against control paths, operand references and [gap inspection](pass1/gapcheck.py). Generic regions preserve uncertainty about exact subdivisions. The annotation script is a first-pass recipe only and must not be re-applied over an existing map.
- [Gameplay](gameplay.md) and [scenario ledger](scenarios.json) link frames, snapshots and accepted context aggregates. Natural platform and password samples, then artificial area, room, rescue and finale tests. Detail ring intentionally zero. No aggregate loss in cited samples. [Count audit](pass1/report.py) compares observed boundaries and all classification bytes with internal regions. More early movement adds little structural information. Neither later encounters nor the ending were reached naturally.

Redirect questions after commentary

- Pair 0 $92C2 is D0 00 between an RTS and the $9293 branch destination $92C4. Either outcome enters the same state-setting path. No direct inbound edge identified. Check whether an alternative state entry, fallthrough convention or paired constants explain these two bytes.
- Pair 2 $8473 is a JMP $8318, just after RTS and before $8476 token parsing. $830E has the same jump. Inspect $BA/Y cursor and channel dispatch, indirect continuations and sibling trampolines for an independent entry contract. The encoded destination alone leaves code versus data unresolved.
- Five single $60 gaps after terminal paths, including two consecutive returns at $D56F/$D570. Direct scans found no necessary entry. Investigate synthetic return constants, split references or a supported recurring control idiom. Do not infer execution or code solely from an isolated RTS. No remaining unknown is a clear repeated non-code block. No incoming lead IDs to update. This is an easy-gain handoff, not a terminal rejection review.

## Round 1 · commentary in progress

Input pass-001, byte-identical. No incoming or produced lead IDs yet. Seven unresolved intervals carried to commentary.

## Round 1 · commentary handoff

Pass-001 in and out, unchanged map and state. ROM classification 99.99% (131,078 / 131,088), seven gaps totaling ten bytes. All 695 classified regions and the seven unknown boundaries reviewed with no deferred readability ranges. No lead IDs consumed or issued. [Scope and findings](../commentary/progress.md), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json), [byte-identical verification](../commentary/verification.json). Review includes explicit handler and transfer lists, symbolic operands, state and field aliases, and explanations of stacked continuations. [Redirect questions](../commentary/uncertainties.md) distinguish the four jump-adjacent 60 bytes from the return after the decimal helper, and describe the branch and audio jump ambiguities. Final editorial audit pending for acceptance.

## Round 1 · redirect in progress

Input pass-001 and completed commentary, no ready IDs. Investigate seven intervals and assess alternative interpretations.

## Round 1 · redirect handoff

Input and output pass-001 unchanged. [Review](redirect/r1-control/review.md) and [exact ledger](redirect/r1-control/results.txt) extend direct-edge checks with all inline selector values, stacked words, indexed bounds and local sibling contracts. [New ready IDs](leads.json) R1-audio ($08483–85) and R1-recovery ($02083) propose four static bytes for independent review. Zero accepted in redirect. Seven gaps, ten bytes still unknown, counts and verification above unchanged. Other six bytes lack discriminating structural support. No new gameplay replay or toolkit changes. No toolkit issues found.

## Round 2 · disassembly in progress

Input pass-001. Review R1-audio and R1-recovery from r1-control. Reuse existing gameplay and preserve the prior commentary.

## Round 2 · pass-002 disassembly handoff · incomplete

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

| Physical 8 KiB bank | Code | Data including header and images | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 4947 | 3243 | 8190 | 2 | 390 |
| 1 | 5550 | 2641 | 8191 | 1 | 73 |
| 2 | 4097 | 4094 | 8191 | 1 | 62 |
| 3 | 1172 | 7020 | 8192 | 0 | 0 |
| 4 | 1590 | 6602 | 8192 | 0 | 1040 |
| 5 | 300 | 7892 | 8192 | 0 | 251 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 279 | 7913 | 8192 | 0 | 0 |
| 12 | 5140 | 3052 | 8192 | 0 | 642 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 4839 | 3352 | 8191 | 1 | 606 |
| 15 | 4805 | 3386 | 8191 | 1 | 630 |
| Total | 32719 | 98363 | 131082 | 6 | 3694 |

- File $012D2..$012D3 in 16 KiB bank 0, CPU $92C2, 2 byte(s).
- File $025F5..$025F5 in 16 KiB bank 0, CPU $A5E5, 1 byte(s).
- File $05D50..$05D50 in 16 KiB bank 1, CPU $9D40, 1 byte(s).
- File $1D580..$1D580 in 16 KiB bank 7, CPU $D570, 1 byte(s).
- File $1E3EF..$1E3EF in 16 KiB bank 7, CPU $E3DF, 1 byte(s).

Evidence on all 697 regions, 150 labels. 15318 instruction starts classified, 1819 directly observed. Natural sample covers 1473 starts and 2968 bytes, artificial tests add 346 starts and 726 bytes. Remaining code is static. Full commentary review pending.

Rounded percentage only. [Audit](pass2/report.py) checked every prior region unchanged and compared internal code coverage with pass-001 plus two new starts. [Evidence](pass2/results.txt) from [bounded check](pass2/check.py) and the [redirect review](redirect/r1-control/review.md) supports both [leads](leads.json). No incoming edge established for either, no execution inferred. Both connected handlers and their continuations already classified. Reopen on a conflicting consumer or actual reachability evidence.

- R1-audio verified Static, file $08483–85, CPU $8473–75 [4,5,14,15], region 697. At $82E8 the tick initializes Y and copies the indexed stream to $BA/BB. $82FA/$830E and $84EF after INY transfer intact channel and cursor to $8318. The same jump here fits the repeated RTS / bridge / indexed token read layout at $8314 and $8472. $836A and $850A separately select $8476. A tag and address would lack a record consumer and duplicate the local tail in that exact position. No fade fallthrough.
- R1-recovery verified Static, file $02083, CPU $A073 [0,1,14,15], region 696. Dispatch $A038 fixes the three boundaries. All three handlers end in a phase setter jump and 60, followed by another such tail in shot setup. $9E0E increments the indexed phase, $9E36 clears it, and both return to the enclosing frame. The exact $9E0E jump followed by 60 clusters only at $A052/$A070/$A09C among nine known jumps to that setter. Early branches to $A055/$A087/$A09F establish local return slots. $A063 uses $A055. A single scalar at $A073 would break this repeated handler layout. Confidence lower than audio.

For redirect, compare the entire set of one-byte intervals between code blocks before pass-002. All five contain 60 after a JMP or RTS, with no known one-byte data island in that sample. Check for selection bias from CFG closure and the original gap decisions before assigning a common role. In particular $D13F precedes a 60 in longer data and the supply checks adjacent to $9D40 omit a return. The other four singletons lack the local series at $A073. Pair 0 $92C2–3 still lacks evidence for a conditional timing path after RTS or a two-byte record. See [negative edge and reference results](redirect/r1-control/results.txt). No new emulator runs. [Existing scenarios](scenarios.json) cover later areas and artificial rescue and ending. No separate boss contract or gameplay route discriminates the residuals. Prior commentary preserved, current review due.

map.validate passed. [State](state.json), [current map](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA-256 88405243ae770e60afca33ec6a942a1e03f72711243db78239a18e353a86073e. [Generated source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to b0111c5cdecde685c3589b43564f01eb378eda934648079a37a703195bec2ca5. [Toolkit report](toolkit-issues.md), no toolkit issues found. Disk 24 GiB free and scratch 404 KiB at start and handoff.

## Round 2 · commentary in progress

Input pass-002, byte-identical. Update prior review for two supported static code additions and preserve the five remaining uncertainties.

## Round 2 · commentary complete

[Pass-002 review](../commentary/progress.md) covers all 702 scaffold entries and 1,271 units. Prior commentary preserved in [round 1](round-1/commentary/). RecoveryPhaseReturn and JumpToAudioToken are static with entry paths unresolved. [Verified](../commentary/verification.json) byte-identically and refreshed [reading copy](../commentary/reading-after.asm). No deferred readability ranges. [Five uncertainties](../commentary/uncertainties.md) cover six bytes. Compare isolated 60 bytes against the original gap population and the fixed OAM counterexample. No new lead IDs. Editorial audit reserved for acceptance. Disk 24 GiB free, scratch 404 KiB.

## Round 2 · redirect in progress

Input pass-002, six residual bytes. Assess the proposed comparison of code-adjacent singletons, selection effects and the branch pair.

## Round 2 · redirect handoff

Input and output pass-002 unchanged, 131,082 classified and six unknown bytes. [Census and exact complement](redirect/r2-tails/results.txt) and [review](redirect/r2-tails/review.md) compare the original short gaps with earlier closure, independently entered controls and local alternative roles. [Ready leads](leads.json) R2-patrol at file $025F5 and R2-pause at $1E3EF propose one Static return each. Zero accepted here. Pair 0 $92C2–3, pair 1 $9D40 and fixed $D570 remain ambiguous for the reasons in the review. No incoming edges asserted. Existing gameplay and verification unchanged. No toolkit issues found. Disk 24 GiB free, scratch 404 KiB.

## Round 3 · disassembly in progress

Input pass-002. Review the two r2-tails proposals and related boundaries.

## Round 3 · pass-003 disassembly handoff · incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

| Physical 8 KiB bank | Code | Data including header and images | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 4947 | 3243 | 8190 | 2 | 390 |
| 1 | 5551 | 2641 | 8192 | 0 | 73 |
| 2 | 4097 | 4094 | 8191 | 1 | 62 |
| 3 | 1172 | 7020 | 8192 | 0 | 0 |
| 4 | 1590 | 6602 | 8192 | 0 | 1040 |
| 5 | 300 | 7892 | 8192 | 0 | 251 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 279 | 7913 | 8192 | 0 | 0 |
| 12 | 5140 | 3052 | 8192 | 0 | 642 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 4839 | 3352 | 8191 | 1 | 606 |
| 15 | 4806 | 3386 | 8192 | 0 | 630 |
| Total | 32721 | 98363 | 131084 | 4 | 3694 |

- File $012D2..$012D3 in 16 KiB bank 0, CPU $92C2, 2 byte(s).
- File $05D50..$05D50 in 16 KiB bank 1, CPU $9D40, 1 byte(s).
- File $1D580..$1D580 in 16 KiB bank 7, CPU $D570, 1 byte(s).

Evidence on all 699 regions, 152 labels. 15320 instruction starts classified, 1819 directly observed. Natural sample covers 1473 starts and 2968 bytes, artificial tests add 346 starts and 726 bytes. Remaining code is static. Full commentary review pending.

The percentage rounds up. [Audit](pass3/report.py) confirms 697 inherited regions unchanged. [Bounded independent checks](pass3/check.py) and [results](pass3/results.txt) verify two [leads](leads.json) as Static. No incoming edges or execution established. Neither jump falls through. The [earlier census](redirect/r2-tails/review.md) weighs against an isolated scalar in these positions but has selection bias. The local functional layouts supply the additional evidence.

- R2-patrol, region 698, file $025F5, CPU $A5E5 [0,1,14,15]. Dispatch $D4D7 consumes its own stacked return and restores X. Words $A5CA/$A5CC select initializer and walking state. $912D increments exactly the field saved by $A5E6 around $915A. Both $97E5 and $9CEB show this setter followed by a branch-entered return. $9CEF starts another dispatched indexed load and $9D2B shows the exact state load after another such return. This joint match supports a retained return. Only 3 of 40 setter jumps have the suffix.
- R2-pause, region 699, file $1E3EF, fixed $E3DF [null,null,14,15]. $E013 supplies the frame and both $C1CC paths balance PHA. $E3C4 selects the inverse 17-byte copy at $E3E0. $CFCE has a matching Select test and helper jump before a return and separate button gate. Pair 0 $AB3C matches the precise sound tail. Only 2 of 13 sound jumps have the suffix. Here both Select tests use the later $E404, leaving the earlier return without a known entry. No other forward conditional branch to RTS over a JMP/RTS pair in the checked code, so this bypass alone provides no precedent.

Connected tails, dispatch words and next handlers already classified. Reopen either for conflicting data evidence or supported entry. Reused [gameplay](scenarios.json) through later areas, room commands and artificial rescue and ending. No separate boss route or new distinguishing gameplay test. No new runs. [Residual review](redirect/r2-tails/review.md) still applies. $92C2 lacks an independent flag path or record analogue. At $9D40 the mask flags conflict with the expected result. At $D570 neither the completed decimal output nor equipment dispatch establishes a second return role. For redirect, consider whether the conjunction of the original singleton census and the newly accepted tails genuinely discriminates these last two 60 bytes without counting inferences as independent controls. Current commentary preserved pending refresh.

map.validate passed. [State](state.json), [current map](../maps/current.json) and [pass-003](../maps/pass-003.json) share SHA-256 276f1a61b4d37f08758376e2ccf0dc76e3510466772a45e2f3f6e6263149d7c5. [Source](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json), ROM SHA-256 b0111c5cdecde685c3589b43564f01eb378eda934648079a37a703195bec2ca5. [Toolkit report](toolkit-issues.md), no toolkit issues found. Disk 24 GiB free, scratch 404 KiB before and after.

## Round 3 · commentary in progress

Input pass-003, review the patrol and pause tails and carry valid review forward.

## Round 3 · commentary complete on pass-003

[Review](../commentary/progress.md) covers all 702 regions and 1,273 unit records. [Pass-002 commentary](round-2/commentary/) preserved. Explained PatrolSetupReturn and PauseSetupReturn without inferring entry, named pause constants and refreshed remaining boundary notes. No deferred readability. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Final audit pending. [Redirect question](../commentary/uncertainties.md) concerns independent singleton controls. File $012D2–3, $05D50 and $1D580 still unknown. Disk 24 GiB free, scratch 404 KiB.

## Round 3 · redirect in progress

Input pass-003, four unknown bytes. Check residual context and review rejections without using inferred placements as independent controls.

## Round 3 · redirect complete on pass-003 · incomplete

[Independent checks and rejection review](redirect/r3-boundaries/review.md) · [exact complement](redirect/r3-boundaries/results.txt) · [leads](leads.json). No proposals or accepted changes. The 18 post-JMP and three post-RTS controls exclude all three inferred tails. Neither ownership results nor equipment phases support the matching return role. Patrol copies fix both boundaries but leave branch versus data unresolved. File $012D2–3, $05D50, $1D580 remain unknown. No new discriminating gameplay route. [State](state.json) equals [pass-003](../maps/pass-003.json), SHA-256 276f1a61b4d37f08758376e2ccf0dc76e3510466772a45e2f3f6e6263149d7c5. Counts, commentary and byte verification unchanged. Coordinator review pending. [Toolkit report](toolkit-issues.md), no toolkit issues found. Disk 24 GiB free and scratch 404 KiB.

## Terminal handoff · round 3 · classification incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

The percentage rounds up. [Pass-003](../maps/pass-003.json) remains current with 32,721 code bytes, 98,363 data bytes and 3,694 observed code bytes. The [scenario record](scenarios.json) distinguishes the 2,968 naturally sampled bytes from the 726 additional bytes seen after RAM edits. The ending was reached artificially. All four [leads](leads.json) were verified as Static. No new lead IDs in the last redirect.

I checked the [rejection review](redirect/r3-boundaries/review.md) against its [decodes and independent entries](redirect/r3-boundaries/results.txt), the [prior operand and selector checks](redirect/r1-control/results.txt) and the current source. The 18 post-jump and three post-return controls favor a return interpretation, but the test selects one-byte terminators. The three inferred returns cannot independently validate this pattern. Longer blocks beginning with 60 refute adjacency alone and do not establish singleton data.

* File $012D2–3, pair 0 $92C2–3. Copied timer and fall blocks fix the boundaries. A zero-distance BNE is plausible even with the shared destination. The copies do not repeat the insertion or supply flags across the prior return. There is no corresponding motion field or other non-code pattern.
* File $05D50, pair 1 $9D40. A retained RTS could sit here. The mask would reverse the callers' result convention and skip the ownership update. The analogous supply checks place both jumps together. These facts limit the shortcut hypothesis and do not prove an isolated scalar.
* File $1D580, fixed $D570. Both digits have already been stored. The apparent stub analogue at pair 0 $8376 has a dispatch role. Equipment phase zero bypasses the dispatcher, whose twelve words point beyond it. No comparable role or independent data layout is supported here.

These alternatives remain genuinely ambiguous even without requiring an actual caller. No justified new test emerged. Reopen on a matching functional layout, new consumer or supported entry path. No workflow blocker. The [commentary audit](../commentary/audit.json) passed for 702 entries and 1,273 units. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [uncertainties](../commentary/uncertainties.md) are current. Both internal store and portable map validated again. [Archive options](../archive-options.json) preserve investigation handoffs and omit duplicate historical instructions only. No archive run or publication. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 4 · disassembly handoff · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes the user's explicit round 4 exception. The evidence-backed subtotal remains 131,084 bytes (32,721 code and 98,363 non-code). Four additional bytes are Manual generic Data of unknown meaning, bringing non-code in the map to 98,367. Their code-versus-data status remains unresolved. No new gameplay, research, entry or execution claim. Observed code remains 3,694 bytes (2,968 natural and 726 additional artificial).

[Retained fallback handoff](fallback.md) · [Prior rejection review](redirect/r3-boundaries/review.md)

Before editing, the internal state and current export matched [pass-003](../maps/pass-003.json) exactly. Subtracting its classified physical spans from the whole file, including the header, yielded exactly the authorized offset/length list `[[4818,2],[23888,1],[120192,1]]`, four bytes within the ten-byte limit. The user explicitly authorized overriding normal structural proof only here. [Previous review](redirect/r3-boundaries/review.md) and [decodes](redirect/r3-boundaries/results.txt) still apply.

| New ID | Inclusive file offsets | CPU and effective 8 KiB slots | Prior ambiguity |
|---|---|---|---|
| 700 | $012D2–$012D3 (4818–4819) | $92C2–$92C3 [0,1,14,15] | Patrol copies fix the endpoints. A redundant branch remains possible without a matching flag path or confirmed data field. |
| 701 | $05D50 (23888) | $9D40 [2,3,14,15] | Returning the mask would reverse the callers' test and skip the ownership update. A retained return and isolated data remain possible. |
| 702 | $1D580 (120192) | $D570 [?, ?,14,15] | Decimal output is complete and equipment phase zero bypasses dispatch. Neither an unrelated return nor a scalar is established. |

Used map.load, map.annotate (unlabeled Data, Manual, confidence 0, no execution views), map.validate, map.save and map.export. All 699 inherited regions compare unchanged. The 702 regions cover every file byte exactly once. Header 16/16 and each physical 8 KiB PRG bank 0–15 classified 8192/8192, zero unknown throughout. Banks 0, 2 and 14 include 2, 1 and 1 Manual bytes respectively. All [leads](leads.json) retain verified Static status (R1-audio, R1-recovery, R2-patrol, R2-pause). No new or retried leads.

[State](state.json), [current export](../maps/current.json) and [pass-004](../maps/pass-004.json) match SHA-256 43ccaed336667cff04419a0aef683ead1c55044df0edc47c5ab13034fd0169d4. Internal and portable validation passed. [Generated source](../generated/pass-004/game.asm) [rebuilt byte-identically](pass-004-verification.json) against unchanged ROM SHA-256 b0111c5cdecde685c3589b43564f01eb378eda934648079a37a703195bec2ca5. [Toolkit report](toolkit-issues.md), no toolkit issues found. Disk 24 GiB free and scratch 404 KiB before and after. Commentary refresh pending on pass-004.

## Round 4 · commentary in progress on pass-004

Preserved [pass-003 commentary](round-3/commentary/) before preparing pass-004. Reviewing Manual boundaries and reconciling prior review with the new scaffold.

## Round 4 · commentary and final editorial acceptance complete · pass-004 unchanged

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Commentary handoff](../commentary/progress.md) · [editorial findings](../commentary/editorial-audit.md) · [strict audit](../commentary/audit.json). All 702 regions and 1,273 units reviewed. [Fresh verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Four Manual bytes](fallback.md) at $012D2–3, $05D50 and $1D580 remain structurally ambiguous. [Source notes](../commentary/uncertainties.md) explain the possible branch and returns. No deferred readability or editorial work. No leads consumed, added or changed. No new discriminating test. Redirect pending. [Toolkit report](toolkit-issues.md), no toolkit issues found. Disk 24 GiB free, scratch 404 KiB before and after.

## Round 4 · terminal redirect complete · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-004](../maps/pass-004.json), [state](state.json) and [current export](../maps/current.json) match SHA-256 43ccaed336667cff04419a0aef683ead1c55044df0edc47c5ab13034fd0169d4. Confirmed contiguous coverage and 699 unchanged prior regions. Only the [Manual exception](fallback.md) closes the four-byte gap. The [commentary handoff](../commentary/progress.md) is complete. Source and ROM hashes match the [audit](../commentary/audit.json) and [verification](../commentary/verification.json).

The [round 3 review](redirect/r3-boundaries/review.md) still applies. [Decodes](redirect/r3-boundaries/results.txt) and [current notes](../commentary/uncertainties.md) agree. Patrol copies bound $012D2–3 without distinguishing a redundant branch from data. The pickup result convention at $05D50 and equipment selector bounds at $1D580 exclude specific return roles, leaving retained returns and scalar data plausible. No new matching layout, entry or consumer emerged. Structural support remains at 131,084 bytes. No new execution or reachability claim.

[Lead history](leads.json) records no added or updated IDs, four verified leads, none ready. Redirect proposed and accepted zero bytes. No new experiment or further disassembly cycle indicated. [Toolkit report](toolkit-issues.md) unchanged. Disk 24 GiB free, scratch 404 KiB.

## Round 4 · coordinator terminal handoff · pass-004

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Coverage is complete under the [user exception](fallback.md). Structural evidence covers 131,084 bytes. The four Manual bytes at physical offset/length pairs `[[4818,2],[23888,1],[120192,1]]` remain ambiguous. I checked the prior rejection review against the branch and return comparisons, operand checks and changed source notes. The controls favor short terminators by selection and the neighboring routines constrain only particular uses. No new inference or [ready lead](leads.json) follows.

The configured binary validated the internal store and portable map. Both match the [verified checkpoint](pass-004-verification.json) and frozen commentary baseline. The final [strict audit](../commentary/audit.json) passed again after redirect, with 702 reviewed regions and 1,273 units. [Source](../commentary/source/game.asm) rebuilt byte-identically against the unchanged input. [Reading copy](../commentary/reading-after.asm) refreshed. [Editorial review](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) are current.

[Archive options](../archive-options.json) retain the exception, investigation records and historical reviews. Checked all 33 Markdown paths against the document contract, with 14 additional selections and nine duplicate instruction files omitted. The [game identification](gameplay.md) and US release year were rechecked. Ready for archive. No archive, publication, toolkit change or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
