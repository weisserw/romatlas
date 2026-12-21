# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no prior checkpoint or leads. Baseline pending. Disk 23 GiB free, no scratch yet.

## Round 1 disassembly, pass-001

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

| Physical section | Code | Data incl. image and text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 1925 | 6266 | 1 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 1153 | 7039 | 0 |
| PRG 04 | 293 | 7899 | 0 |
| PRG 05 | 3947 | 4245 | 0 |
| PRG 06 | 3055 | 5137 | 0 |
| PRG 07 | 2899 | 5293 | 0 |
| PRG 08 | 1363 | 6829 | 0 |
| PRG 09 | 0 | 8192 | 0 |
| PRG 10 | 6087 | 2105 | 0 |
| PRG 11 | 1338 | 6853 | 1 |
| PRG 12 | 7374 | 814 | 4 |
| PRG 13 | 7218 | 974 | 0 |
| PRG 14 | 6154 | 2038 | 0 |
| PRG 15 | 7376 | 816 | 0 |
| CHR 00–15 each (8 KiB) | 0 | 8192 | 0 |
| Total | 50182 | 211972 | 6 |

All 1,428 regions carry structural evidence. Of 22,726 code instruction starts, 7,309 have contextual fetches covering 15,703 bytes (12,386 natural, 3,317 additional artificial). Other code is static. Scenario gains are unique in ledger order. No incoming leads. Internal validation, exported map validation and byte-identical assembly verification passed. [Baseline](baseline-verification.json), [checkpoint](pass-001-verification.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [routes](scenarios.json). Incomplete. No editorial audit in this phase. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Investigation and exact residuals](investigation.md) · [gameplay](gameplay.md) · [state](state.json) · [export](../maps/current.json). Title, forest, pause and balloon action reached normally. Patched stage settings 1–6, first completion and mirror, boss arena, victory dialogue and staff roll sampled separately. Trace summary/context pairs in d1 retain bank aliases and hits. Marker-based inline graphics and handler lists fenced from code. Unknown physical starts $035EB, $18007, $18CE9 (one byte each) and $19A62 (three). Redirect should inspect indirect dispatch and the $9AEA trampoline contract. No incoming lead IDs. No terminal exhaustion claim. Current and frozen map SHA-256 de945c1e1c44b57fa4175304d51f30e0d07102ee6cf5d40f662449ec90a2809f. 23 GiB free, local d1 evidence 35 MiB. No cleanup performed.

## Round 1 — commentary active
Input pass-001, 1428 regions independently counted, 6 unknown bytes. No lead IDs.

Round 1 commentary complete on pass-001, no lead IDs consumed. [Handoff](../commentary/progress.md) and [bank evidence question](../commentary/uncertainties.md). Coordinator checked 1432 reviewed entries, 2090 units, source hashes, reading copy, frozen state and map, exact rebuilt ROM. No new toolkit findings.

## Round 1 — redirect active
Input pass-001 and its reviewed commentary, no previous redirect. Check bank attribution, six residual bytes and practical bonus shortcut.

Round 1 redirect complete on pass-001. [Review and ledger](redirect/r1a/review.md), [leads](leads.json) and [scenarios](scenarios.json). Added push-transfer (3 Static Code bytes proposed via repeated transfer plus stack/slot contract) and finish-pose-evidence (bank attribution correction). Zero accepted by redirect. Still 262154/262160. Reviewed all four gaps including isolated RTS alternatives, appended artificial bonus, map and final encounter routes. No new trace conflict. Disk free 23 GiB, durable attempt 2 MiB. Next independent disassembly review.

## Round 2 — disassembly active
Input pass-001, push-transfer and finish-pose-evidence. Reuse round 1 routes and redirect extension.

## Round 2 disassembly, pass-002

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

| Physical section | Code | Data incl. image and text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 1925 | 6266 | 1 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 1153 | 7039 | 0 |
| PRG 04 | 293 | 7899 | 0 |
| PRG 05 | 3947 | 4245 | 0 |
| PRG 06 | 3055 | 5137 | 0 |
| PRG 07 | 2899 | 5293 | 0 |
| PRG 08 | 1363 | 6829 | 0 |
| PRG 09 | 0 | 8192 | 0 |
| PRG 10 | 6087 | 2105 | 0 |
| PRG 11 | 1338 | 6853 | 1 |
| PRG 12 | 7377 | 814 | 1 |
| PRG 13 | 7218 | 974 | 0 |
| PRG 14 | 6154 | 2038 | 0 |
| PRG 15 | 7376 | 816 | 0 |
| CHR 00–15 each (8 KiB) | 0 | 8192 | 0 |
| Total | 50185 | 211972 | 3 |

Incomplete. Both [leads](leads.json) verified against pass-001. [Static checks](d2/pass.py) and [results](d2/check) verify the previous regions except the evidence change below. All 1,429 regions have evidence.

- **push-transfer** adds Static Code region 1429 at $19A62..$19A65 exclusive, [12,13,14,15] $9A52. $92A7 loads X=$60, stepping by −$30 through zero. $ED72 removes the nested return while retaining the slot dispatch return. $9AEA needs only that return and a slot to clear the speed fraction, complement sign and set the column offset to 1 or 15. It preserves X and returns at $9AFE in both cases. Both $9AB5 and $9ABF match the entire transfer and its destination within this phase. Branches to $9A51 and phase word 5 at file 103124 selecting $9A55 independently bracket the gap. No competing data access or local table format, and accidental padding would reproduce the exact local operation. The phase selector actually skips this transfer. No execution claim.
- **finish-pose-evidence** corrects only region 158, file 47481..47506 exclusive [4,5,14,15]. $B90D starts Y at zero, $B915 indexes $B969, $AEF9 stacks and restores Y and $EC70 leaves it alone. $B925 stops at 24. The trailing $0C matches $B934 before the next routine begins at $B982. No 25th read inferred. [6,7,14,15] $B95A builds a payload pointer to the other $B969, file 63865. Region 6 remains valid. See [c2](c2), [c3](c3), [c6](c6), [c7](c7). Neither finding needs replay absent conflicting evidence.

Reused [scenarios](scenarios.json) from normal opening through edited stages, arena, ending and credits plus [r1a](redirect/r1a/review.md) bonus shot, map and final encounter including incomplete graphics. No fresh play or debugger edits. Each redirect capture checked against mapped instruction starts, with zero aggregate drops. Combined physical fetch coverage 8,144 of 22,727 starts, 17,511 bytes (12,386 natural and 5,125 additional artificial). Map Observed annotations retain d1's 15,703 bytes. Added trace coverage lies within established code.

Three isolated $60 bytes remain unresolved per [r1a comparisons](redirect/r1a/checked). $035EB [0,1,14,15] $B5DB precedes the indexed title directory after an unconditional loop. $18007 [10,11,14,15] $BFF7 lies after the motion loop jump and outside the zero run. $18CE9 [12,13,14,15] $8CD9 follows a complete reward return before cleanup. In each case a spare return and boundary residue remain plausible. No distinctive operation, data pattern or selector separates them. Ordinary gameplay, forced returns and repeat pointer scans offer no discriminating test. Next review current source including transfer and pose evidence, then redirect if a separate entry or layout constraint emerges.

Internal and export validation passed. [Checkpoint](pass-002-verification.json) confirms byte-identical [assembly](../generated/pass-002/game.asm). [State](state.json), [current](../maps/current.json) and [frozen](../maps/pass-002.json) SHA256 993fa69f1716ef8883b7114ac38ae5c9dbc70ec2f83ab8e23f8add519fd18b07. 23 GiB free before and after, no scratch. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active
Input pass-002 after both proposals accepted. Carry valid review from pass-001.

## Round 2 commentary complete on pass-002

[Scope and verification](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md). Prior [commentary](round-1/commentary) preserved in full. 1,432 entries and 2,090 units reviewed with no readability ranges deferred. Rebuild byte-identical and reading copy refreshed. No new structural proposal. Classification remains 262157/262160 with three isolated bytes unknown. Editorial audit pending.

## Round 2 — redirect active
Pass-002 verified including current reading and frozen inputs. Both round 1 leads accepted. Compare the isolated bytes with classified returns following loop jumps.

## Round 2 redirect on pass-002

[Comparison and rejection review](redirect/r2a/review.md) · [ledger](redirect/r2a/ledger) · [leads](leads.json). Checked loop endings, duplicate returns, alignment and indexed overlap. No new proposals. 50,185 code, 211,972 data and three isolated unknown bytes. Reused broad [progression](scenarios.json) and [verified source](../commentary/progress.md). No state changes. Incomplete pending coordinator review. 23 GiB free, no scratch, [no toolkit issues found](toolkit-issues.md).

## Round 2 — coordinator rejection decision and final editorial acceptance pending

I reproduced the [r2a ledger](redirect/r2a/ledger) from the current map and inspected its decoder checks, [r1a word scan](redirect/r1a/checked), title, sprite, reward and contrast paths in c0, c1, c5, c6, c7 and the commented scene vectors and aim coordinates. The proposal for a shared practice of leaving spare returns cannot discriminate these bytes. The two loop exits at $AC0B and $E255 have conditional entries. Pair 5 $919A instead runs straight up to a table. Neither pattern requires a particular ending elsewhere. The motion overlap would require an out-of-domain selector and the reward dispatch already has eight bounded destinations. The coordinate example defeats a duplicate-opcode inference only, without implying another coordinate. Unlike the accepted three-byte transfer these individual bytes have no specific target or distinguishing data relationship. Computed entry is still possible. Lack of execution alone was never decisive. I accept the [rejection review](redirect/r2a/review.md) on unchanged premises. No new lead IDs. Stop structural investigation incomplete on pass-002. Final editorial acceptance remains separate.

## Round 2 terminal handoff — classification incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Rounded value. 50,185 code and 211,972 non-code. Physical $035EB, $18007 and $18CE9 remain ambiguous after [rejection review](redirect/r2a/review.md). [Both leads](leads.json) verified, none ready. No blocker. Resume on discriminating evidence of a code entry, data use or layout convention. [Execution](scenarios.json) covers 17,511 code bytes including edited routes. Graphics incomplete on the final encounter bypass.

[Pass-002](pass-002-verification.json) and [current commentary](../commentary/progress.md) passed exact rebuilds. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed. Independently checked source digests, [reading copy](../commentary/reading-after.asm), original against rebuilt image, frozen inputs, all 1,432 records and 2,090 units partitioning the physical ROM. Configured binary returned ok for store and map validation. No toolkit issues found ([report](toolkit-issues.md)).

[Archive options](../archive-options.json) account for 19 Markdown documents under the archive selection contract. Preserve both redirect plans and reviews and prior commentary conclusions. Omit only duplicate round 1 instruction files. [Game identification](gameplay.md) checked against US cartridge and manual. 23 GiB free, no scratch directory. No archive, cleanup or publication performed.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Resumed the round 2 terminal handoff. Before writes, the physical complement of the identical state, current map and pass-002 was exactly `[[13803,1],[98311,1],[101609,1]]` in decimal. The user authorized only these three bytes as generic Data of unknown meaning despite unresolved code versus data ambiguity. Stop on mismatch, more than ten bytes or blocker and skip annotation if zero. All checks passed. Added Manual regions 1430–1432 through map.annotate with neutral confidence 0.5. [Round 2 review](redirect/r2a/review.md) still applies. Spare RTS and boundary residue remain plausible at each $60. Completion relies on this exception. No new structural or execution evidence.

| File | PRG bank | CPU | Effective banks | Prior boundary |
|---|---|---|---|---|
| $035EB | 1 | $B5DB | 0,1,14,15 | Before title directory |
| $18007 | 11 | $BFF7 | 10,11,14,15 | After motion loop jump |
| $18CE9 | 12 | $8CD9 | 12,13,14,15 | After reward return |

Header 16/0 classified/unknown. PRG 00–15 and CHR 00–15 each 8192/0. Total 50,185 code and 211,975 non-code. All 1,429 prior regions unchanged. Both [leads](leads.json) remain verified. No new research or gameplay. Prior [execution](scenarios.json) remains 17,511 bytes including edited routes.

Store and export validated. [Checkpoint](pass-003-verification.json) rebuilt [source](../generated/pass-003/game.asm) byte-identically. [State](state.json), [current](../maps/current.json) and [frozen](../maps/pass-003.json) SHA256 64cb37c58e18f476816ef939d1f0ac2d114d28aae4932584a6c4352e2c2e5c06. 23 GiB free before and after, no scratch. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off pass-003 for commentary and editorial verification.

## Round 3 commentary active

Input pass-003. Preserve pass-002 review and reconcile the three Manual entries. No lead changes.

## Round 3 commentary complete

[Pass-003 commentary](../commentary/progress.md) preserved [round 2](round-2/commentary/progress.md) before fresh preparation. [Editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed across 1,432 regions and 2,090 units, no deferred ranges. Rebuilt byte-identically and refreshed the [reading copy](../commentary/reading-after.asm). The three manual Data exceptions remain [unresolved in meaning](../commentary/uncertainties.md). No lead changes.

## Round 3 redirect active

Pass-003 after strict editorial acceptance. Refresh the complement and close the handoff using the existing rejection review. No renewed investigation.

## Round 3 redirect complete

[Pass-003](pass-003-verification.json) after [strict audit](../commentary/audit.json). Recomputed the physical ledger from [state](state.json), identical to [current](../maps/current.json) and [pass-003](../maps/pass-003.json). No overlaps, complement `[]`. All 262,160 bytes classified, 50,185 Code, 78,056 Data, 2,847 Text and 131,072 Image. Redirect proposes zero bytes.

All 1,429 earlier regions match pass-002. Only the user-authorized Manual Data additions `[[13803,1],[98311,1],[101609,1]]` close the [prior ledger](redirect/r2a/ledger). The [round 2 review](redirect/r2a/review.md) still applies. Loop exits and reward vectors do not require spare returns, and placement cannot distinguish them from boundary residue. No new claim of role or reachability. Both [leads](leads.json) verified, none ready, no new IDs. Reused [progression evidence](scenarios.json) including edited routes and the final encounter graphics limitation. No further investigation or gameplay. 23 GiB free, no scratch directory. No new [toolkit issues](toolkit-issues.md).

## Round 3 terminal handoff on pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Map coverage is complete under the user's explicit exception. Structural evidence covers 262,157 bytes. The three Manual Data entries at decimal [[13803,1],[98311,1],[101609,1]] retain unknown meaning. The [prior decision](redirect/r2a/review.md) still applies because a spare RTS and boundary residue both fit each byte. See [retained conclusions](investigation.md). No new leads consumed or produced. [Both prior leads](leads.json) remain verified. [Execution coverage](scenarios.json) stays at 17,511 code bytes including artificial routes. The final encounter bypass had incomplete graphics.

| Physical section | Code | Evidence-backed non-code | Manual Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 0 | 0 |
| PRG 01 | 1925 | 6266 | 1 | 0 |
| PRG 02 | 0 | 8192 | 0 | 0 |
| PRG 03 | 1153 | 7039 | 0 | 0 |
| PRG 04 | 293 | 7899 | 0 | 0 |
| PRG 05 | 3947 | 4245 | 0 | 0 |
| PRG 06 | 3055 | 5137 | 0 | 0 |
| PRG 07 | 2899 | 5293 | 0 | 0 |
| PRG 08 | 1363 | 6829 | 0 | 0 |
| PRG 09 | 0 | 8192 | 0 | 0 |
| PRG 10 | 6087 | 2105 | 0 | 0 |
| PRG 11 | 1338 | 6853 | 1 | 0 |
| PRG 12 | 7377 | 814 | 1 | 0 |
| PRG 13 | 7218 | 974 | 0 | 0 |
| PRG 14 | 6154 | 2038 | 0 | 0 |
| PRG 15 | 7376 | 816 | 0 | 0 |
| CHR 00–15 combined | 0 | 131072 | 0 | 0 |
| Total | 50185 | 211972 | 3 | 0 |

The configured release binary passed store and map validation and verified both [checkpoint](pass-003-verification.json) and [commented source](../commentary/source/game.asm) byte-identically. Independently checked the ROM digest, frozen and current maps, unchanged 1,429 regions, exact review inventory, 2,090 units partitioning the image, [strict audit](../commentary/audit.json), source digests and [reading copy](../commentary/reading-after.asm). [Editorial review](../commentary/editorial-audit.md) has no deferred ranges. Only six lines of comments changed from round 2.

[Archive options](../archive-options.json) retain the Manual exception and the [verified US game profile](gameplay.md). Checked all 25 Markdown paths against scripts/archive.py. Nine additional final documents preserve plans, reviews and prior commentary. Six duplicate instruction files are marked for omission. No archive, cleanup or publication performed. 23 GiB free, no scratch. [No toolkit issues found](toolkit-issues.md).
