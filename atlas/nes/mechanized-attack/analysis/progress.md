# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Initialized state, no verified input checkpoint or incoming leads. Baseline pending.

## Round 1 · pass-001 verified, classification incomplete

ROM classification: 100.00% (196622 / 196624 bytes classified; 2 bytes unknown).

Rounded result only. Physical $15BF and $F394 remain unknown. Code 15778, non-code 180844 (Data 34985, Text 688, Padding 14099, Image 131072). Header 16/16. Each CHR bank 0–15 has 8192 classified and zero unknown.

| PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|0|4199|3992|8191|1|
|1|1231|6961|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|773|7419|8192|0|
|6|6386|1806|8192|0|
|7|3189|5002|8191|1|

[Investigation](investigation.md) documents the fixed-bank vectors, inline dispatch barriers, bank settings and remaining questions. No incoming leads. [Scenarios](scenarios.json) cover normal controller settings and coastal combat plus assisted train, boss, branching, death, continue and ending. Across natural and artificial windows 3179 distinct accepted ROM instruction starts cover 6980 instruction bytes. No aggregate losses. Structural classifications use independent Static evidence. No claim of full execution, editorial review or hardware compatibility.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) each rebuilt byte-identically. map.validate and CLI validation passed. State, current export and checkpoint map share SHA-256 8e98bbd300f872a60b11e9bb823529799336c64dbe59a61c8bf2dbfe2899af43. Source is in generated/pass-001. Input SHA-256 remains 83251e65ef3b01ccb5ce52cb85ca843957060fada1b49fb83e2d0ce695528734. [Toolkit issues](toolkit-issues.md) records one confirmed input validation bug, NES-001, with workaround and no blocker. Next phase is commentary. Redirect should investigate the two isolated bytes independently.

## Round 1 · commentary active
Input pass-001. No lead IDs consumed or produced in disassembly. Review all current classified regions.

## Round 1 · commentary verified on pass-001

All 264 classified regions and both ambiguous singletons reviewed, 617 units, no remaining current-source backlog. [Scope and handoff](../commentary/progress.md) · [source](../commentary/source/game.asm) · [reading copy](../commentary/reading-after.asm) · [byte-identical verification](../commentary/verification.json) · [redirect questions](../commentary/uncertainties.md). Current and frozen maps and states unchanged. Classification remains 196622/196624, with file $015BF and $0F394 unresolved. No structural changes, new runtime scenarios or lead IDs. No new toolkit findings. [NES-001](toolkit-issues.md) remains nonblocking. Editorial audit pending.

## Round 1 · redirect active
Input pass-001 and verified commentary. No incoming lead IDs. Compare both residuals independently and review related structural questions.

Round 1 redirect finished on unchanged verified pass-001. No incoming leads. [r1-tails](redirect/r1-tails/handoff.md) compared independent motion, background, script and intermission endpoints with long zero runs and adjacent return controls. Produced R1-01 and R1-02, two proposed bytes, none accepted in redirect. No pending connected investigations.

## Round 2 · disassembly active

Input pass-001. Independently review R1-01 and R1-02 in [leads](leads.json).

## Round 2 · pass-002 verified

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

All 266 Static regions have evidence. Sorted internal coverage is contiguous with no overlap. The 264 prior regions are unchanged. Code 15778, non-code 180846 (Data 34987, Text 688, Padding 14099, Image 131072). Header 16/16 non-code. CHR 0–15 each 8192 non-code, zero unknown.

| PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|0|4199|3993|8192|0|
|1|1231|6961|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|773|7419|8192|0|
|6|6386|1806|8192|0|
|7|3189|5003|8192|0|

[Leads](leads.json) R1-01 and R1-02 verified as one Static Data byte each at files $015BF and $0F394. [Independent check](dis2.py) and [redirect evidence](redirect/r1-tails/handoff.md) support the repeated boundary pattern outside the final motion body and intermission return. No new execution claim. [Reused routes](scenarios.json) include controller combat, settings, assisted train, boss, branching, continue and scrolling ending. Existing mixed natural and assisted traces cover 3179 starts and 6980 instruction bytes. Full credits duration untested and light gun unavailable. Neither discriminates these structural roles.

RPC and CLI validation passed. [Checkpoint](pass-002-verification.json) rebuilt [source](../generated/pass-002/game.asm) byte-identically. State, current and checkpoint map SHA-256 9f1fb4d4f972880778369f067ddccad98a46f3a26a1c2a10e0641e32d061c15f. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) retains one confirmed controller validation bug NES-001, no blocker or new finding. Structural classification complete. Commentary refresh and final editorial verification pending.

See [investigation](investigation.md) for competing return evidence and commentary handoff.

## Round 2 · commentary active
Input verified pass-002. Carry pass-001 review forward with changed dependencies checked.

## Round 2 · redirect active
Input verified pass-002 and updated commentary. Both R1 leads accepted. No unknown bytes. Check remaining structural questions and hand off for editorial acceptance.

[Round 2 commentary](../commentary/progress.md) carried forward the preserved [first review](round-1/commentary/progress.md) and verified all 266 regions and 624 units on pass-002. No new leads. [Round 2 redirect](redirect/r2-selectors/handoff.md) checked the full selector domain, queue contents, aliases and route F. Same pass-002 state and map, no lead IDs added or outstanding, no structural rejection. Both phases retained the verified checkpoint unchanged.

## Round 2 · final editorial acceptance active

Apply the new constraints to pass-002 commentary and perform final audit.

## Round 2 · terminal handoff, whole-ROM classification complete

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) is final. Both CLI validators passed again. All 266 evidenced regions partition the file. The frozen state, baseline, current state, current export and checkpoint map match. [Editorial acceptance](../commentary/editorial-audit.md) corrected the [selector and queue findings](redirect/r2-selectors/handoff.md). [Audit](../commentary/audit.json) passed with 625 units and a byte-identical rebuild. The coordinator checked review spans and locations, current source digests, [reading copy](../commentary/reading-after.asm) and unchanged ROM digest. No pending [leads](leads.json) or unreviewed ranges. [Runtime limits](scenarios.json), [uncertain intent](../commentary/uncertainties.md) and [NES-001](toolkit-issues.md) remain as documented. Execution coverage is unchanged.

[Archive options](../archive-options.json) retain both redirect plans and handoffs and the earlier commentary findings. Only three superseded copies of commentary instructions are omitted. All nine additional Markdown paths and the NES game profile passed selection checks. No archive, publication or workspace cleanup performed. Free disk 24 GiB, scratch 14 MiB.
