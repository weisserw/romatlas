# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no prior checkpoint or leads. Baseline pending. Disk 22 GiB available, scratch absent.

Inspect verified mapper 4, 16×8 KiB PRG + 128 KiB CHR. Raw baseline byte-identical, map SHA256 33472b4103d6bd89d9a170a551a32773d5549b4e78b7d82a93a8a074b5ac9c88. Tecmo Ninja Gaiden III confirmed English title. Early traces and vector discovery in r1/, controller workaround NES-01 in [issues](toolkit-issues.md).

### Pass 001 • disassembly handoff
No incoming leads. [Internal store](state.json), [portable export](../maps/current.json), [checkpoint](../maps/pass-001.json), [verification](pass-001-verification.json), [source](../generated/pass-001/game.asm). RPC validation, save and export succeeded [log](r1/validation.log). pass-001 verifies byte-identical, input SHA256 49846b57fee22ae0e3ad86db5b9220f5f78b94317316135cbd71f12de4fb6458, map SHA256 7b75420f717051050bf3838a7558cfafc3ea002cb2dbe442bc65896a8b3beaeb. 25,330 code, 236,828 data incl. header and CHR. Confidence 1 for fetch and .97 for static classification, meanings less certain. All 760 regions have evidence, 33 initial labels. Commentary and full source review pending.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) record inputs and gains. NES-01 confirmed API documentation mismatch, full buttons arrays work, no blocker or other findings [report](toolkit-issues.md). Bounded instruction windows, capacity zero by design, detail discarded but aggregate drops zero, each restore clears trace. First 180-frame startup attempt timed out at cycle 2071588, pre-reset contextual pages probe/probe2 retained. Reproduce that prefix via cycle budget rather than wall clock. Then idle 230 frames from reset and replay recipes. Raw calls in r1/routes.json through test used ignored button/pressed form. From real onwards use buttons. r1/cin.snapshot is a clean same-build local snapshot. JSON per scenario contains RAM, summary, state and fetched contexts, cumulative until next clear.

Normal inputs reached 1-1A and combat. From cin at [7,8,14,15], patch stage $5F before Start exits cinema via $81AB and returns through $C281 to $C587. $CB55 dispatch and $CC05 initialization, bank 4 indexes bank 6 with $5F. Ten separate loads confirmed by distinct HUD, playfields and sampled execution, including later stages and boss rooms. See r1/stage*.ppm and r1/boss.ppm. From title [4,5,14,15] set $E2=$12 before $AA5C increments it. $E52F/$E539 pair last victory $2F with scene $13. r1/credits.json confirms $0402=$13, cinema [7,8,14,15] and r1/credits.ppm shows opening of ending. No natural victory, full credits or manual late-stage clears claimed. Diminishing new roots (stage5 zero, stage29 36), additional ordinary play unlikely to separate remaining one-byte cases.
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
Incomplete. 760 regions with evidence. 4843 unique physical instruction starts cover 10317 bytes in bounded traces, including RAM-edited branches. 10315 bytes represented as Observed in the map (overlapping BIT alternative at $9FB7 retained separately in paths).

|8 KiB bank|Code|Data incl. Image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|7669|523|8192|0|
|PRG 5|2989|5203|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|4170|4022|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1737|6455|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|7339|852|8191|1|
|PRG 15|1426|6765|8191|1|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

Exact unknown complement is physical $1D30E and $1E3CB, one byte each. See [investigation](investigation.md) for the matching tail-call comparison and next test. Commentary next. Disk at handoff 22 GiB free, scratch 284 KiB.

## Round 1 — commentary active
Input pass-001 verified, 262158 classified, 2 unknown confirmed by independent interval union. No lead IDs consumed. Review entire current source.

### Round 1 commentary handoff

Pass-001 → [commentary source and review](../commentary/progress.md), all 762 intervals reviewed, no deferred current-source ranges. [Fresh verify](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Map unchanged, 262158/262160 classified. No lead IDs consumed or created. [Redirect question](../commentary/uncertainties.md) concerns the two unentered $60 bytes after animation tail calls, physical $1D30E and $1E3CB. No other suspect structural boundary found. Final editorial audit pending. 22 GiB free.

## Round 1 — redirect active
Input pass-001, verified commentary, two one-byte residuals. No incoming lead IDs. Review animation suffix evidence and related handlers.

### Round 1 redirect handoff

Pass-001 verified commentary unchanged. [Review and exact residual ledger](redirect/r01-tails/review.md), [leads](leads.json) R1-D2FE and R1-E3BB ready. 42 branch-supported analogues among 44 matching tails, longer state contracts and independent boundaries favor redundant static RTS at $1D30E and $1E3CB. Neither entered by known paths. Proposed 2, accepted 0, still 262158/262160. Prior [scenarios](scenarios.json) reused through late boss and ending entry. No new runtime tests or map changes. [NES-01](toolkit-issues.md) confirmed controller documentation mismatch, workaround available, no blocker or new findings. 22 GiB free and scratch 284 KiB. Independent disassembly review next.

## Round 2 — disassembly active
Pass-001 → independent review of R1-D2FE and R1-E3BB. Preserve frozen round 1 commentary for migration.

### Pass 002 • structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Independent decode and comparison](r2/review.log) in MMC3 [4,5,14,15] plus [redirect conflicts and references](redirect/r01-tails/review.md) support both [leads](leads.json). JSR $CDFD leaves the return to $CDB6 across indirect dispatch. An RTS here requires no additional register setup. The jumps to $8016 bypass both bytes. Neither has known entry. Their exact positions between independently bounded blocks, longer matched handler structures and 42 analogous branch-targeted exits favor redundant code over isolated literals. No reader or alignment pattern supports data. An indirect reader remains theoretically possible.

- Verified R1-D2FE at physical $1D30E in PRG 14, Static RTS (.83). Unlike $D453, no conditional exit here. $D43C demonstrates that the jump alone predicts no particular suffix. Stronger evidence spans both sides of the gap. Like $D975, this follows aim, face, state and animation setup. The separately dispatched next state $2A consumes the timer. Its first 21 bytes agree with $D976 through JMP $8DF7 except the displacement to the local return.
- Verified R1-E3BB at physical $1E3CB in PRG 15, Static RTS (.89). $E39F matches $E2F6 through its conditional return across 29 bytes with four changed immediates and a branch displacement. The branch now goes to $E3D3. $E34A and $E380 establish the next block at $E3BC. Revisit either only on conflicting structural evidence.

[Validation and export](r2/validation.log), [state](state.json), [current map](../maps/current.json), [pass-002](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Map SHA256 e0f4df40f5d1f49abb452f2618019727e09b71e9f99116adc4fc84f8eb66b82c. All prior regions preserved. Interval union covers full input, 762/762 regions with evidence, 35 labels. Code 25,332 and data including header and Image 236,828. Each listed bank has 8,192 classified and 0 unknown. Header has 16 data, 0 code and 0 unknown.

|Bank|Code|Data|
|---|---:|---:|
|PRG 0–3, 6, 8–10, 12–13 and CHR 0–15 each|0|8192|
|PRG 4|7669|523|
|PRG 5|2989|5203|
|PRG 7|4170|4022|
|PRG 11|1737|6455|
|PRG 14|7340|852|
|PRG 15|1427|6765|

Reused [scenarios](scenarios.json) through boss and ending entry with RAM shortcuts. No new execution. Forcing entry cannot resolve these bypassed returns. 4,843 instruction starts, 10,317 traced bytes, 10,315 mapped Observed. [NES-01](toolkit-issues.md) remains one confirmed documentation mismatch with buttons workaround, no blocker or new findings. 22 GiB free, scratch 284 KiB. Commentary unchanged. Migrate the two raw singleton intervals and refresh full review before editorial completion.

## Round 2 — commentary active
Pass-002 verified. Coordinator independently confirmed complete physical partition. Migrate reviewed source and explain both accepted static returns.

### Round 2 commentary handoff

Pass-002 → [reviewed source](../commentary/progress.md), [round one preserved](round-1/commentary/). All 762 intervals and 605 units reviewed. R1-D2FE and R1-E3BB integrated as inferred redundant returns with no known entry. No new leads, gaps or deferrals. [Fresh verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Structural coverage unchanged at 262160/262160. [Semantic limits](../commentary/uncertainties.md) remain. No new toolkit findings, [NES-01](toolkit-issues.md) unblocked. 22 GiB free. Redirect next, final editorial audit pending.

## Round 2 — redirect active
Pass-002 and frozen commentary hashes agree. Both leads accepted, no residual. Check remaining structural contradictions before acceptance.

### Round 2 redirect handoff

Pass-002 and verified commentary unchanged. [Ledger and review](redirect/r02-check/review.md) confirms 262160/262160 classified, 0 unknown. R1-D2FE and R1-E3BB verified previously. No proposed or accepted bytes this phase and no [lead changes](leads.json). Checked possible overlapping cinema entry against parallel text addresses and surveyed object self-targets against handler contracts. No structural contradiction. Reused late boss and ending visits, full credits unconfirmed. No new toolkit findings. 22 GiB free, scratch 284 KiB. Ready for final editorial audit and verification.

## Round 2 — terminal handoff, whole ROM classified
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) is final. Store and portable map validate. [Editorial audit](../commentary/editorial-audit.md), [fresh byte-identical verification](../commentary/audit.json) and [reading copy](../commentary/reading-after.asm) complete. No new leads. [R1-D2FE and R1-E3BB](leads.json) remain static inferences without known entry. See [final redirect](redirect/r02-check/review.md), [limitations](../commentary/uncertainties.md) and [scenarios](scenarios.json). Execution coverage remains 10,317 traced bytes including edited routes. No claim of natural completion or full credits. [NES-01](toolkit-issues.md) is a confirmed documentation mismatch with a working input recipe.

[Archive options](../archive-options.json) preserve redirect records and earlier handoffs. Omitted Markdown consists of duplicate progress fragments and copies of procedural instructions. No archive, publication or cleanup performed. Disk 22 GiB free, scratch 284 KiB.
