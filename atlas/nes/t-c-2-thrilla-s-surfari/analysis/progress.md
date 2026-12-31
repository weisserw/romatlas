# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input initialized state a9880bb4…8cb5, 262160 bytes, no regions, no leads or verified checkpoints. Inspect and establish baseline once. Output and verification pending.

### Round 1 disassembly checkpoint pass-001 · incomplete

ROM classification: 97.80% (256400 / 262160 bytes classified; 5760 bytes unknown).

975 annotated regions, all with structural evidence. Code 23587, non-code 232813. Of the code, 14961 bytes belong to 7,228 distinct observed ROM instructions (7946 bytes in natural runs, 7015 additional in artificial runs), 8626 static only. Context and operand bytes checked separately from opcode counts. [Exact unknown complement](r1-unknown.json) contains 59 gaps.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|1079|7112|1|
|PRG 1|1537|6655|0|
|PRG 2|352|7835|5|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|5062|1705|1425|
|PRG 7|322|5056|2814|
|PRG 8|1566|6626|0|
|PRG 9|0|8192|0|
|PRG 10|1225|6967|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|7175|859|158|
|PRG 15|5269|1566|1357|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

No incoming [leads](leads.json). [Routes and gains](scenarios.json) cover natural jungle, artificial stage and boss selection, shell game and ending. [Evidence index](r1-predecessors.json) and [investigation](investigation.md) preserve static scope and unresolved scripts. Both [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical against input SHA-256 a9880bb4dc249b0d191c2e6deea0c61cfb8b52f5e4c86db21f26af354d328cb5. map.validate passed, state saved, [current map](../maps/current.json) exported, [checkpoint map](../maps/pass-001.json) validated and [assembly](../generated/pass-001/game.asm) rebuilt. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Handoff to commentary and redirect — see [Round 1 review](investigation.md#round-1-evidence-and-review), [gameplay](gameplay.md), and [unknown intervals](r1-unknown.json). Next examine pair 3 mixed actor scripts, fixed-bank partial duplicates and helper contracts. No incoming lead IDs, no terminal review yet.

## Round 1 — commentary in progress

Input pass-001, map d4701b2e…f465d2 matches current, byte-identical. Coordinator verified physical union and reported 97.80%. No leads consumed or produced. See [disassembly handoff](investigation.md). Current-source review and verification pending.

### Round 1 commentary handoff · pass-001

Current-source readability complete for 975 classified regions including 23,587 code bytes. All 59 gaps have uncertainty notes covering 5,760 unknown bytes. Structural coverage remains 97.80%. No lead IDs consumed or issued. Map and state unchanged. [Verification](../commentary/verification.json) passed byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Scope and checks](../commentary/progress.md) include [boss scripts](../commentary/source/game.asm#L4021), [row assembly](../commentary/source/game.asm#L12443) and [packed image commands](../commentary/source/game.asm#L16499). [Redirect questions](../commentary/uncertainties.md) cover the row-writer return table, paired camera thresholds, mixed scripts and effective-bank checks. No deferred classified ranges. Editorial audit reserved for final acceptance.

## Round 1 — redirect in progress

Input pass-001, reviewed commentary and byte-identical source 67a19a56…f43f plus c524dadf…1724. Coordinator checked reading copy DecodeImage (tag order, count and ROM backreferences), UploadRectangle (clipping versus source advancement), terrain quadrants, phrase returns and script retries. Reviewed long unrolled writes and checked names for address suffixes. No current gaps found in these checks. No incoming IDs. See [questions](../commentary/uncertainties.md).

### Round 1 redirect handoff · pass-001

Unchanged 256400 / 262160 (97.80%), 5760 unknown bytes. [Five ready leads](leads.json) propose 5745 Static bytes, zero accepted during redirect. R1-SCRIPT 3201, R1-ACTOR 1034, R1-SYSTEM 302, R1-COPY 1154, R1-ROW 54. [Review by gap](redirect/round1/review.md), [partition](redirect/round1/ledger.json), [token and edge checks](redirect/round1/verified.log). Independent disassembly review pending. If accepted, eight open intervals totaling 15 bytes remain, comprising isolated returns and copies, a possible timing prefix and CLI/RTI. [Gameplay](scenarios.json) retained, ending rows and alternate dispatch questions assessed in review. [Toolkit report](toolkit-issues.md) — no toolkit issues found, no blockers.

## Round 2 — disassembly in progress

Input pass-001 and round 1 commentary, R1-SCRIPT, R1-ACTOR, R1-SYSTEM, R1-COPY and R1-ROW pending independent verification. Round 1 redirect investigated connected alternatives including the ending progression and alternate steering. No outstanding redirect prerequisite before testing the batch.

### Round 2 disassembly checkpoint pass-002 · incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

1086 annotated regions with evidence. Code 26891, non-code 235254. Unchanged execution coverage of 14,961 bytes in 7,228 observed instructions (7,946 natural and 7,015 additional artificial). Static code 11930 bytes. Restored pass-001 and preserved all 975 annotations. Added 111 Static regions, including 1,618 instructions. No new reachability claims.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|1079|7112|1|
|PRG 1|1537|6655|0|
|PRG 2|357|7835|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|6377|1811|4|
|PRG 7|807|7385|0|
|PRG 8|1566|6626|0|
|PRG 9|0|8192|0|
|PRG 10|1225|6967|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|7326|859|7|
|PRG 15|6617|1572|3|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

[Lead ledger](leads.json) and [review by gap](redirect/round1/review.md). Each verified under the recorded static contract. Reopen only for contrary boundary, bank or consumer evidence.

* R1-SCRIPT verified +3201. Action triples and contact records walked for 24 types. 791 aligned tokens. Type 20 aliases a list. Five trailing zeros classified as data. Callback contracts and signed arithmetic checked.
* R1-ACTOR verified +1034. Paired fields, branch exits, input and display siblings checked. Floor index zero continues the +2 slope.
* R1-SYSTEM verified +302. Mode and PPU entry contracts, mapper and coordinate effects agree. Mode zero inherits the dispatch return.
* R1-COPY verified +1154. Camera pairs, blank loop and duplicate instructions agree including absolute lower calls. Truncated branch operand retained as generic data.
* R1-ROW verified +54. All 32 stored returns land at the predicted suffix lengths through the common RTS. Nine additional cells.

[Independent checks](r2check.py) reconstruct directories and streams from ROM, test callback and direct edge alignment across the union, compare duplicates at delta $12544 and verify the 32 return suffixes. [Annotations](r2map.py) split contact damage at the $A000 instruction boundary in [6,7,14,15]. Fixed windows use 14/15. Lower calls in duplicate code assume pair three, row writer assumes pair four. No transfer to the copies established. $ECC2 matches only the displacement of $877D BPL, separated from executable code by the missing opcode. No standalone use identified. Type 20 action zero at $A494 remains a list alias with no script claim. [Saved gameplay](scenarios.json) already covers natural jungle, patched bosses, shell game, reunion and epilogue. The [ending row review](redirect/round1/review.md#residual-review-and-progression) found no separate roll selector. No replay or forced entries would distinguish the remaining short fragments.

[Eight remaining gaps](r2-unknown.json), physical hex. $1EE2, $D705, $D93A, $D95A–5B and copies $1FE7E, $1FE9E–9F are isolated return candidates or surplus. The spin at $96F2 has no exit to $96F5. The type zero width byte lacks the profile's numeric continuation. Unlike $A405 and $C105 these have no established dispatch slot. $1C0B9–BD could introduce timing before $C0AE but LDY is overwritten and known calls skip it. $1C1E4–E5 resembles CLI/RTI without the interrupt stack contract. Redirect can review timing and possible alternate return contracts against these exact bounds. No ordinary successors or mismatched script destinations remain to follow. Commentary should review all new code and data, especially duplicate lower calls, the contact bank transition and mixed actor records.

map.validate passed. Saved [state](state.json), exported [current map](../maps/current.json), validated [pass-002 map](../maps/pass-002.json) and [rebuilt assembly](../generated/pass-002/game.asm) [byte-identically](pass-002-verification.json) against unchanged input a9880bb4…8cb5. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

## Round 2 — commentary in progress

Input pass-002, current map 64f72b96…04bd matches verified checkpoint. Coordinator confirmed physical union, reported 99.99%. All five leads verified. No new IDs. Preserve prior commentary under analysis/round-1 and review changes and dependencies.

### Round 2 commentary handoff · pass-002

[Scope](../commentary/progress.md) covers all 1086 classified regions. [Prior commentary](round-1/commentary/progress.md) retained. [Verification](../commentary/verification.json) byte-identical and source hashes current, frozen inputs match. Coordinator checked [reading copy](../commentary/reading-after.asm) at ResolveContactDamage (carry crossing banks, half rounded up and health sentinel), ActionLists6 and ActorCommands10 (packed fields and origin updates), CopyAbsoluteBossX (local branches and switched calls), and checked address suffixes. No new IDs. [Eight gaps](../commentary/uncertainties.md).

## Round 2 — redirect in progress

Input pass-002, 15 bytes unknown, no ready IDs. Review remaining competing interpretations against primary evidence.

### Round 2 redirect · pass-002 incomplete

[Rejection review](redirect/round2/review.md), [primary tests](redirect/round2/check.log), [ledger](redirect/round2/ledger.json) and [pass history](leads.json). Existing five verified leads unchanged, no additions. Compared timing suffixes, synchronization sites, page-one writes and interrupt frame exits, return runs and guarded trait callers including bank restoration. No independent discriminator for eight return-shaped bytes, five possible delay bytes or two possible interrupt bytes. No separate ending selector identified. No new execution. Proposed and accepted 0. Residual 15 bytes in eight gaps unchanged. Coordinator review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Coordinator rejection review · pass-002

Accepted terminal incomplete after [review](redirect/round2/review.md). I compared the [matched controls](redirect/round2/check.log), [test scope](redirect/round2/check.py), [physical intervals](redirect/round2/ledger.json), ROM neighborhoods and named routines in the [reading copy](../commentary/reading-after.asm). Supplemented the direct edge check by scanning aligned fixed instructions for the lower candidate addresses, with no additional matches. These are structural decisions. No universal caller or execution requirement applies.

* $1EE2, $D705, $D93A, $D95A–5B, $1FE7E, $1FE9E–9F. PaletteCycleDone already receives the branch on the preceding return. AwaitBossStackDiscard loops on itself. The pause branches also select the prior return. Repeated returns elsewhere have distinct entries, and IdleMode has its own mode slot. No such constraint picks out the extra returns here. The duplicates carry surplus equally well. I checked ReadBossTraits and the two nonzero guards. WidthByType starts one byte early like the later columns. Its apparent zero entry has neither a demonstrated use nor an independent value pattern to support extending the column. These eight bytes could be stubs or surplus, with an additional property interpretation at the table edge.
* $1C0B9–BD. ComposeScene calls DelayLong twice after variable work. DelayInY has a separate post-poll count. The nine added cycles leave no surviving register effect. No timing target selects this full prefix or one of the shorter suffixes. Three identical NOPs can supply useful delay here, so generic fill is equally unproven.
* $1C1E4–E5. Both interrupt vectors select FrameInterrupt. Its exits either restore the frame or discard it via nine pulls. ReturnUnchanged ends the preceding helper. CLI followed by RTI could be a detached interrupt exit, but the pair has no distinctive frame setup and RTI restores status itself. Neither an isolated RTI nor both bytes together resolve that ambiguity.

The [checklist](scenarios.json) and [ending analysis](redirect/round2/review.md#other-avenues-and-stopping-point) cover the remaining progression question. Unskipped credits remain unconfirmed. No improved route or competing structural test remains supported. No new lead ID. Final editorial acceptance in progress.

## Terminal handoff · pass-002 · ROM incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

26,891 code and 235,254 non-code bytes. Execution evidence covers 14,961 code bytes including artificial runs. [Current map](../maps/current.json) and [state](state.json) passed independent validation with the configured binary and equal [pass-002](../maps/pass-002.json). [Checkpoint rebuild](pass-002-verification.json) and [commentary verification](../commentary/verification.json) byte-identical. The [final editorial review](../commentary/editorial-audit.md) consolidated repeated action headers and clarified waits. [Audit](../commentary/audit.json) passed 1,094 entries including eight explained gaps and 1,447 units. [Reading copy](../commentary/reading-after.asm), [buildable assembly](../commentary/source/game.asm), [uncertainties](../commentary/uncertainties.md), [lead history](leads.json) and [rejection review](redirect/round2/review.md) are current. No unresolved ready leads or blockers. Reopen if a distinct structural contract or material new evidence emerges. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) select both redirect reviews, the second review plan and the previous commentary handoffs. Only superseded copies of generated phase instructions were marked for omission. All files remain local. No archive, cleanup or publication performed.
