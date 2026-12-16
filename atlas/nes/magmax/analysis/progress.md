# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized mapper 0 workspace, no baseline or prior checkpoint. No incoming leads.

## Round 1 — disassembly result, pass-001

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

| File range, half-open hex | Area | Code | Data including Image | Unknown |
|---|---|---:|---:|---:|
| 0000–0010 | Header | 0 | 16 | 0 |
| 0010–2010 | PRG 0 | 0 | 8192 | 0 |
| 2010–4010 | PRG 1 | 943 | 7249 | 0 |
| 4010–6010 | PRG 2 | 7177 | 1015 | 0 |
| 6010–8010 | PRG 3 | 6649 | 1543 | 0 |
| 8010–A010 | CHR | 0 | 8192 | 0 |
| Total | | 14769 | 26207 | 0 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. [Internal state](state.json) validated before [export](../maps/current.json). [Frozen map](../maps/pass-001.json) SHA-256 4ba609329088701ae54594c6ffad95c9a7069fc8be06955d040086e206fdb39c, [generated assembly](../generated/pass-001/game.asm). NROM PRG slots [0,1,2,3]. All 210 regions have static evidence (130 Code, 79 Data, 1 Image), 96 preliminary labels. Confidence 0.99 refers to structural role. No pending classification leads or incoming IDs. Full current-source commentary and editorial review remain separate.

[Investigation](investigation.md) documents vector traversal, 21 indexed dispatch sites and data checks. [Scenarios](scenarios.json) include natural title, launch, movement, firing, formations, pausing, two-player selection and demo. RAM-assisted trials covered later scenery, both boss views, warp, event loop, hidden message and Game Over. No full unassisted playthrough claimed. Sampled instruction starts 2,117 of 6,884, including 1,656 natural and 1,574 artificial with 461 unique to edited runs. No sampled starts outside static code. [Toolkit report](toolkit-issues.md) has one missing input validation/documentation feature, NES-001, zero confirmed or suspected bugs and no blocker. Use full buttons arrays.

## Round 1 — commentary in progress

Input pass-001, map SHA-256 4ba609329088701ae54594c6ffad95c9a7069fc8be06955d040086e206fdb39c. No lead IDs outstanding. All 210 regions require initial review.

Commentary checkpoint C1a. All 6,884 instructions edited in place and the first symbolic build was byte-identical. Review source references and data notes are being reconciled. Two behavior questions, C1-DROP and C1-JOIN, are in [commentary/uncertainties.md](../commentary/uncertainties.md). Structural classification is unchanged.

## Round 1 — commentary handoff C1

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Input and output map pass-001 unchanged, SHA-256 4ba609329088701ae54594c6ffad95c9a7069fc8be06955d040086e206fdb39c. No incoming lead IDs. All 210 regions, 449 units and 6,884 instructions reviewed, zero deferred ranges. [Scope](../commentary/progress.md), [source](../commentary/source/game.asm), [review](../commentary/review.json), [fresh byte-identical verification](../commentary/verification.json), [refreshed reading copy](../commentary/reading-after.asm). Source SHA-256 53d5d53f78cc477c2937c4b668bf76e291ec68241bc2e2460003834c1b47b14b. [C1-DROP and C1-JOIN](../commentary/uncertainties.md) are questions for redirect. No map changes or new ready classification leads. Editorial audit remains pending final acceptance.

## Round 1 — redirect in progress

Input C1 on pass-001. Check C1-DROP and C1-JOIN and any connected or independent promising questions. Structural complement is empty.

## Round 1 — redirect handoff R1

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). C1 and pass-001 unchanged. [R1 handoff](redirect/r1-c1/handoff.md), [leads](leads.json), [scenarios](scenarios.json). Verified C1-DROP, C1-JOIN and R1-ATTRACT as behavior. No ready classification leads or proposed bytes. Static audio parse and target checks agree. Combined sampled starts 3,088/6,884, including 1,432 artificial only. [NES-001](toolkit-issues.md) remains nonblocking. Next is final editorial audit and verification.

## Round 1 — terminal handoff, whole-ROM complete

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

[Pass-001](pass-001-verification.json) remains the final structural checkpoint. Internal store and portable map validation passed again. Current map, saved state, checkpoint and frozen commentary inputs share SHA-256 4ba609329088701ae54594c6ffad95c9a7069fc8be06955d040086e206fdb39c. R1 verified C1-DROP, C1-JOIN and R1-ATTRACT without structural changes. No pending classification proposals or rejections. [Handoff](redirect/r1-c1/handoff.md) explains the limits of artificial tests and the 3,088 sampled starts.

[Editorial acceptance](../commentary/editorial-audit.md) completed on the [final source](../commentary/source/game.asm). [Audit](../commentary/audit.json) passed for 210 regions and 449 units with full byte coverage, fresh byte-identical [verification](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). [Toolkit report](toolkit-issues.md) records one nonblocking missing feature, NES-001. [Archive options](../archive-options.json) retain the R1 plan and handoff alongside default documents. All 12 Markdown files accounted for, no disposable Markdown. No archive or publication performed.
