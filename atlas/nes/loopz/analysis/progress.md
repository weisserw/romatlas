# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly underway

Input is the initialized workspace, no baseline or prior checkpoint. No incoming leads.

## Round 1 · pass-001 verified, incomplete

ROM classification: 99.99% (131080 / 131088 bytes classified; 8 bytes unknown).

The [raw baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. Internal [state](state.json) validated and exported to [current](../maps/current.json), frozen [checkpoint map](../maps/pass-001.json) SHA-256 8d2aedcf0b763109dbe019a1518f45c8b479cf0dc2c51ef2eb267d8224b8b645. [Source](../generated/pass-001/game.asm). Physical counts include the 16-byte iNES header, no trainer or CHR ROM. Data below includes Image and Text.

| Physical 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 3409 | 4780 | 8189 | 3 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 4731 | 3460 | 8191 | 1 |
| 15 | 6443 | 1745 | 8188 | 4 |
| Total | 14583 | 116497 | 131080 | 8 |

All 277 classified regions have structural evidence, 80 labels. Full current-source commentary and editorial review pending. Execution evidence covers 2,181 of 6,835 classified starts, 4,549 instruction bytes. Ordinary inputs account for 2,009 starts and 4,188 bytes. Artificial-only adds 172 starts and 361 bytes. All other code is Static. [Scenarios](scenarios.json) describe selected trace windows, title, Game A simultaneous play, Game B pause/resume, Game C password, artificial screen 50, bonus and congratulations. No incoming leads. [Investigation and next questions](investigation.md) cover bank-aware control flow, graphic and puzzle records, four single-byte RTS candidates, a JMP and one possible sound boundary byte. Unknown offsets 101BD, 10A42, 11951, 1DF73, 1ED09–1ED0B, 1FF3A in hex. No further obvious gameplay route discriminates these residuals. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · Commentary underway

Input pass-001, verified identical. Coordinator confirmed 131080 unique classified bytes, 8 unknown. See [disassembly handoff](handoff-disassembly-001.md).

## Round 1 · Commentary complete

[Handoff](handoff-commentary-001.md). All current source reviewed, [fresh identical rebuild](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). ROM classification unchanged at 131080 / 131088 bytes, 8 unknown. [Redirect questions](../commentary/uncertainties.md). Editorial audit pending. No toolkit issues found.

## Round 1 · Redirect underway

Input pass-001 and [reviewed commentary](handoff-commentary-001.md). Verified source hashes, rebuilt image and 283 reviewed inventory entries. No incoming lead IDs.

## Round 1 · Redirect complete

Pass-001 and internal state SHA-256 8d2aedcf0b763109dbe019a1518f45c8b479cf0dc2c51ef2eb267d8224b8b645 unchanged. ROM classification: 99.99% (131080 / 131088 bytes classified; 8 bytes unknown). [Attempt r001-contracts](redirect/r001-contracts/results.md) compared tail exits and complete channel-list bounds beyond earlier direct discovery. Five ready leads including 7 proposed Static bytes and data refinements. R1-EA blocked. Zero accepted in redirect. [Credits](scenarios.json) visited artificially with 53 additional physical starts, distinct from pass-001 map provenance. [Handoff](handoff-redirect-001.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Disassembly underway

Input pass-001 and [redirect handoff](handoff-redirect-001.md). Review R1-JOIN, R1-RET, R1-SOUND, R1-ART, R1-NAMES. R1-EA remains unresolved.

## Round 2 · pass-002 verified, incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

[Internal state](state.json), [current export](../maps/current.json) and [pass-002](../maps/pass-002.json) hash to 15635f8ee970ce6cdb59d92e9b561a26f87a7b90b965c8594f6a8e81e9f43a9f. Internal and exported maps validated. [Generated assembly](../generated/pass-002/game.asm) [rebuilt identically](pass-002-verification.json). [Comparison](check2.log) and [investigation](investigation.md) confirm R1-RET and R1-JOIN add seven Static bytes with no observed entry. R1-SOUND, R1-ART and R1-NAMES refined existing data. R1-EA remains blocked at 11951 hex. All 299 regions have evidence, 94 labels. Commentary refresh pending.

| Physical 8 KiB PRG | Code | Data including Image/Text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0–7, 9–13 each | 0 | 8192 | 8192 | 0 |
| 8 | 3411 | 4780 | 8191 | 1 |
| 14 | 4732 | 3460 | 8192 | 0 |
| 15 | 6447 | 1745 | 8192 | 0 |
| Total | 14590 | 116497 | 131087 | 1 |

[Prior routes](scenarios.json) reused without new gameplay. The credit trace adds 53 starts and 117 bytes beyond pass-001 observations. Combined 2234/6840 starts and 4666 instruction bytes, of which 2009 starts and 4188 bytes are ordinary, 225 starts and 478 bytes artificial only. Original Observed annotations retained, supplemental credits evidence tracked separately. No gameplay shortcut discriminates the remaining boundary. [Handoff](handoff-disassembly-002.md). [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Commentary underway

Input [pass-002](handoff-disassembly-002.md). Coordinator verified singleton 11951, map digest and checkpoint report. Preserve round 1 before refreshing.

## Round 2 · Commentary complete

[Pass-002 handoff](handoff-commentary-002.md). Preserved round 1, reviewed the refreshed 300-entry inventory, verified the local source byte-identically and updated the reading copy. R1-EA remains the sole unknown at physical $11951. No deferred readability work. Editorial acceptance pending.

## Round 2 · Redirect underway

Input pass-002, [commentary](handoff-commentary-002.md), R1-EA. Verified 300 reviewed entries and 410 unit records, frozen inputs and byte-identical image.

## Round 2 · Redirect complete, classification incomplete

[Pass-002 review](redirect/r002-boundary/results.md) compared current data-to-code boundaries, absolute indexed spans, indirect jumps and possible stack entries. [Output](redirect/r002-boundary/review.log) confirms 14590 code, 116497 data and one unknown at physical $11951, CPU $9941 in [8,9,14,15]. R1-EA remains blocked. Zero proposed or accepted this phase. Reused [progression](scenarios.json) and both byte-identical pass-002 rebuilds. No new runtime captures. [Terminal review handoff](handoff-redirect-002.md). [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 · Coordinator rejection review and final acceptance underway

Accepted [R1-EA review](redirect/r002-boundary/results.md) after checking the [stream walk](redirect/r001-contracts/check.py), [list endpoints](redirect/r001-contracts/check.log), [transition and access evidence](redirect/r002-boundary/review.log), original bytes and current TriangleCommand, NoiseCommand, ScorePlayers and UpdateScore instructions. Both FF handlers redirect the pointer before reading again. That excludes a known event operand, while C7D1 bypasses the byte and supplies no leading instruction contract. The independent tail-exit repetition behind R1-RET has no counterpart here. No other mapped transition shares this EA separator, and both entry parities occur. The exact singleton is equally compatible with separate padding or a NOP. No revised discriminating test identified. R1-EA records a local uncertainty, with no ready leads or pending research. Terminal classification incomplete, pass-002. Final editorial checks follow.

## Terminal handoff · Loopz · round 2

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 byte unknown).

**Incomplete after rejection review.** The rounded percentage includes 14590 code bytes and 116497 non-code bytes. Physical $11951 remains unknown. [R1-EA and lead history](leads.json), [review](redirect/r002-boundary/results.md) and coordinator decision above. No ready proposals remain. Reopen for independent evidence of entry, a data access or a comparable separator. Gameplay included artificial late-game and credits visits. See [routes](scenarios.json) and round 2 coverage above.

[Pass-002](pass-002-verification.json), [current map](../maps/current.json) and [internal state](state.json) agree on the checkpoint digest. Configured store and map validations passed. [Editorial findings](../commentary/progress.md), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) cover 300 entries and 410 unit records, with a fresh byte-identical rebuild and [reading copy](../commentary/reading-after.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) retain the phase handoffs, investigation plans and results and prior review notes. Only duplicate round 1 instructions are excluded from additional documents. No archive, cleanup or publication performed.

## Round 3 · pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized generic data of unknown meaning for up to ten residual bytes in this batch. [Preflight and comparison](check3.log) found only physical $11951. R1-EA is superseded for classification by this exception. The padding versus NOP question remains open. [Investigation](investigation.md) and [lead history](leads.json) preserve the evidence. No new gameplay or reachability claims.

14590 code and 116498 non-code, including one Manual exception. Header 16 non-code. Each bank has zero unknown. Banks 0–7 and 9–13 each have 0 code and 8192 non-code. Code/non-code totals for bank 8 are 3411/4781, bank 14 4732/3460 and bank 15 6447/1745. Validated [state](state.json), exported [map](../maps/current.json) and [pass-003 rebuild](pass-003-verification.json) byte-identical to the input on reassembly. [Commentary handoff](handoff-disassembly-003.md). [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 3 · Commentary complete, redirect closure

[Pass-003 commentary](handoff-commentary-003.md) preserved round 2 and verified all 300 entries and 410 unit records against the new baseline. The [rebuild](../commentary/verification.json) matched the original. R1-EA remains unexplained in the source. No leads produced or additional classifications made. Redirect scope is limited to confirming closure against pass-003 and the prior review.

## Round 3 · Redirect complete

[Pass-003 closure](handoff-redirect-003.md) confirms 131088/131088 classified and zero unknown. The sole change from pass-002 is Manual Data at physical $11951 under the batch exception. [Prior boundary review](redirect/r002-boundary/results.md) still applies. Padding versus NOP remains unresolved. No new experiments, lead changes or ready leads. Final audit pending.

## Final handoff · Loopz · round 3 · pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

**131087 evidence-backed bytes and one user-directed fallback.** Pass-002 left exactly [72017, 72018), physical [$11951, $11952). The user explicitly authorized generic Data of unknown meaning for this batch when at most ten bytes remained. Manual region 307 covers that byte alone. Padding and a leading NOP remain plausible. See the [retained conclusions](final-conclusions.md), [prior review](redirect/r002-boundary/results.md) and [lead history](leads.json). No ready leads or deferred review ranges remain.

The configured store and portable map validators passed. The [checkpoint](pass-003-verification.json), [current map](../maps/current.json), internal state, frozen commentary inputs and source mapping agree. The [strict editorial audit](../commentary/audit.json) passed for 300 regions and 410 unit records. The [fresh commentary rebuild](../commentary/verification.json) matched every original byte. The [reading copy](../commentary/reading-after.asm) matches the expanded source. [Archive options](../archive-options.json) retain the final conclusions and all phase handoffs. Only six duplicate prior-round instruction files are marked for omission. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
