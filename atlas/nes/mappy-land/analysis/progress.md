# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no baseline or checkpoint and no ready leads. Run inspect and baseline once, then the first evidence-backed pass.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (163855 / 163856 bytes classified; 1 bytes unknown).

| Bank | Code | Other data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 1037 | 7155 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 7865 | 327 | 8192 | 0 |
| PRG 14 | 8081 | 110 | 8191 | 1 |
| PRG 15 | 7273 | 919 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| Total | 24256 | 139599 | 163855 | 1 |

Physical intervals include the header. Only $1CD71 (PRG 14, CPU $CD61) remains unknown. The rounded percentage is not completion. All 180 classified regions carry Static evidence. Actual execution covered 4572 ROM instruction starts (9555 instruction bytes including operands) across natural and edited scenarios, separate from 11807 structural instructions. No incoming leads. See [investigation](investigation.md), [scenarios and gains](scenarios.json), [verification](pass-001-verification.json) and [toolkit report](toolkit-issues.md). No toolkit issues found.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Map SHA-256 41d442ec16085f5a79055bef26912e2144d096515777b8d66c9f6c433816108d. Saved [internal state](state.json), [portable map](../maps/current.json), [checkpoint source](../generated/pass-001/game.asm). 65 initial labels, full commentary pending. Main and sound CFG, dispatch tables, stage banks, cast/text records and CHR are documented in the investigation. [Gameplay](gameplay.md) confirmed 1-1 naturally and 1-6, 2-7, 3-5, 4-8, birthday scene, Game Over and cast via shortcuts. Redirect question is the isolated $60 after the $CD5C stack discard. No toolkit issues found.

## Round 1 — commentary active

Input pass-001. No lead IDs consumed or produced in disassembly. Carry the isolated $1CD71 question into redirect after current-source review and verification.

## Round 1 — commentary complete · pass-001

Reviewed all 181 entries and 507 units, including 421 code units covering all 11,807 classified instructions. No deferred classified ranges. [Commentary handoff](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](../commentary/verification.json). Source SHA-256 6faea81c6a0c464a18493a89422b2ec86e10fcb3497e1686f42b1f704b11de95. Frozen map and state still match pass-001. No new runtime claims or map changes. No lead IDs consumed or produced. No toolkit issues found, see [report](toolkit-issues.md).

Redirect should compare RiseWalker and RisePursuer in PRG 14 against other stack-discard paths. [Uncertainties](../commentary/uncertainties.md) describes the companion path and remaining single unknown at file $1CD71. Structural status remains incomplete at 163,855 / 163,856. Final editorial audit remains pending.

## Round 1 — redirect active

Pass-001 unchanged, no incoming ready IDs. Follow the $1CD71 comparison in [commentary uncertainties](../commentary/uncertainties.md), review progression and the exact complement, and record supported leads or rejection review.

## Round 1 — redirect reviewed · pass-001 incomplete

[Plan](redirect/r1-cd61/plan.md), [results](redirect/r1-cd61/results.txt), [rejection review and ledger](redirect/r1-cd61/handoff.md), [leads](leads.json). No IDs consumed, added or updated. Compared stack exits, mirrored direction blocks, return conventions, computed entry and data alternatives. The adjacent contracts stop short of file $1CD71 (PRG 14 CPU $CD61). No proposal, no accepted changes. Still 24,256 code + 139,599 other classified = 163,855 of 163,856, one unknown. Map and verified commentary hashes unchanged. [Progression](scenarios.json) adds patched 4-2 through 4-4 with 175 new observed starts, all classified. No toolkit issues found, see [report](toolkit-issues.md). Coordinator review pending.

## Round 1 — coordinator rejection review accepted, final acceptance active

I checked the [primary results](redirect/r1-cd61/results.txt), test code, paired byte sequences, and RiseWalker, ForceLeftStep, FaceWalkerRight and InputHook in the [source](../commentary/source/game.asm). The preceding pulls discard the movement return before the drawing jump. The mirror's earlier RTS receives its own store and direction branch while the two obstruction branches target the jumps after each candidate. The other stack-discard jump with an adjacent RTS has two independent hook calls. These comparisons explain why the carry entry and hook qualify and why a caller is unnecessary in principle but the isolated byte lacks another discriminating contract. No consistent boundary pattern supports generic data either. The word and trace checks constrain ordinary references without excluding arbitrary computations. The [review](redirect/r1-cd61/handoff.md) is sound. No ready leads or credible revised method remain. Accept terminal incomplete at pass-001 pending editorial verification. No further disassembly cycle.

## Round 1 — final editorial acceptance passed · pass-001

[Final commentary handoff](../commentary/progress.md), [audit](../commentary/audit.json), [fresh verification](../commentary/verification.json) and [refreshed reading copy](../commentary/reading-after.asm). All 181 entries and 509 units reviewed. Source SHA-256 75bc7f638724d9b0c626319965f0f5786d06e31cb3ecbd012af5a22f666a8c3a. The [source examined in redirect](c1/before-acceptance/game.asm) is preserved. No leads or map changes. Editorial acceptance and byte identity passed. Pass-001 remains structurally incomplete at file $1CD71. No toolkit issues found, see [report](toolkit-issues.md).

## Round 1 — terminal handoff · incomplete

ROM classification: 100.00% (163855 / 163856 bytes classified; 1 bytes unknown).

[Pass-001](pass-001-verification.json) is final. File $1CD71 remains unknown. The [rejection review](redirect/r1-cd61/handoff.md) and [lead history](leads.json) leave no actionable follow-up on current evidence. Combined observed coverage was 4,747 starts and 9,917 instruction bytes, including artificial scenarios. The [source review](../commentary/progress.md) is complete with unresolved meanings documented separately. Coordinator checks reproduced the redirect results, validated both store and portable map, matched the frozen inputs and ROM hashes, verified that reviewed code units cover all 24,256 code bytes and checked the reading copy against current assembly. [Archive options](../archive-options.json) preserve the redirect plan and handoff in addition to standard documents. All 11 Markdown paths accounted for, no disposable extras. Game metadata checked against [release and gameplay sources](gameplay.md). No archive, publication or cleanup performed. No toolkit issues found.

## Round 2 disassembly · pass-002 · complete under user exception

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data for at most ten remaining unknown bytes. Rechecking pass-001 found only file [$1CD71,$1CD72), decimal [118129,118130), PRG 14 + $0D61, CPU $CD61. A redundant return and boundary material remain plausible. [Manual fallback](fallback.md) records the sole exception, region 194, meaning unknown. Evidence-backed coverage remains 163,855 bytes.

PRG 14 now has 8,081 code and 111 other bytes. Each PRG bank 0–15 and CHR bank 0–3 has 8,192 classified and zero unknown, header 16 classified and zero unknown. All other bank breakdowns match round 1. Internal totals are 24,256 code and 139,600 other bytes. No leads consumed or produced. Prior observations remain 4,747 starts and 9,917 instruction bytes including artificial scenarios. No new execution.

Validated and saved [state](state.json), exported [current map](../maps/current.json) and [verified pass-002](pass-002-verification.json) byte-identically. Map SHA-256 2f2e5e0a9cb392f4fb3659964dbc283c093e736684ca27099cda3751b9883053. Hand off [generated source](../generated/pass-002/game.asm) for commentary review with the prior editorial work preserved. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary · pass-002 complete

[Prior commentary](round-1/commentary/) preserved before preparation. [Current handoff](../commentary/progress.md) covers all 181 entries and 509 reviewed units. Only the [note at file $1CD71](../commentary/source/game.asm#L8343) and its inventory entry changed. Manual Data by user authorization, meaning unknown. No deferred ranges, new leads, execution or toolkit issues. [Byte-identical verification](../commentary/verification.json) passed and the [reading copy](../commentary/reading-after.asm) matches the source body. Final editorial acceptance pending.

## Round 2 · final acceptance and terminal handoff · pass-002

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) has 163,855 Static bytes and one user-authorized [Manual Data exception](fallback.md) at offset 118129, length 1 ($1CD71). Its meaning and original code-versus-data role remain unresolved. The [prior rejection](redirect/r1-cd61/handoff.md) stands. No redirect reopened and no [lead IDs](leads.json) consumed or produced.

[Pass-002](pass-002-verification.json) and the [final commentary rebuild](../commentary/verification.json) both matched the unchanged ROM. The [final review](../commentary/progress.md) and [strict audit](../commentary/audit.json) passed with 181 regions and 509 units. Coordinator checks matched the frozen inputs, store, exported map and checkpoint, validated both maps, confirmed exact inventory coverage and all 24,256 code bytes within reviewed units, and matched the [reading copy](../commentary/reading-after.asm) to audited assembly. No pending ranges. See [remaining uncertainties](../commentary/uncertainties.md).

[Archive options](../archive-options.json) account for all 17 Markdown files under analysis and commentary using the toolkit selection rules. Five additional records retain the fallback, redirect and earlier commentary conclusions. Only three duplicate instruction files from the earlier commentary are explicitly omitted. The [game metadata sources](gameplay.md) were rechecked. No archiving, publication, deletion or toolkit edits. [No toolkit issues found](toolkit-issues.md).
