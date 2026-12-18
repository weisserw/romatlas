# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Round 1 · redirect handoff

Input and output pass-001 unchanged. [Review](redirect/r1-control/review.md) and [exact ledger](redirect/r1-control/results.txt) extend direct-edge checks with all inline selector values, stacked words, indexed bounds and local sibling contracts. [New ready IDs](leads.json) R1-audio ($08483–85) and R1-recovery ($02083) propose four static bytes for independent review. Zero accepted in redirect. Seven gaps, ten bytes still unknown, counts and verification above unchanged. Other six bytes lack discriminating structural support. No new gameplay replay or toolkit changes. No toolkit issues found.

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

## Redirect 2 · pass-002

[Full results and residual review](redirect/r2-tails/review.md) and [lead records](leads.json) add two Static return proposals for independent review. Recovered all five original singletons before late manual CFG seeds and identified matches on both sides for $A5E5 and $E3DF. Shared population evidence alone does not settle $9D40 or $D570. No discriminating control or data layout found for $92C2–3. Six unknown bytes unchanged.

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

## Redirect 3 · pass-003 · incomplete

[Independent controls and rejection review](redirect/r3-boundaries/review.md) with [ledger](redirect/r3-boundaries/results.txt). Partitioned directly entered returns by preceding exit and next entry. No comparable result role at $9D40 or null phase at $D570. Matched both patrol copies and compared shared-target branches, without an alternate flag path or matching data field for $92C2–3. No proposals, no changes to prior verified leads. Reopen only on new discriminating evidence.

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
