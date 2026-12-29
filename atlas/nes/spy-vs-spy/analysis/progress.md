# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized workspace, with no baseline or prior checkpoint and no inherited leads.

## Round 1 — disassembly handoff

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Structural pass complete. Code 19215, Data 13447, Text 122, Image 8192. All 163 regions have structural evidence and comments, including 89 code regions. No explicit unknowns or uncovered bytes.

| Physical bank | Code | Data incl. Text/Image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5750 | 2442 | 0 |
| PRG 1 | 1812 | 6380 | 0 |
| PRG 2 | 4627 | 3565 | 0 |
| PRG 3 | 7026 | 1166 | 0 |
| CHR 0 | 0 | 8192 | 0 |

[Investigation](investigation.md) covers fixed NROM [0,1,2,3], vector traversal, eight dispatch tables, the isolated $856F wrapper, and pattern/reference review. No inherited leads or remaining structural candidates. Static classification throughout. [Scenarios](scenarios.json) and [gameplay notes](gameplay.md) cover Spy vs Spy training, level 8 VS COM and two terminal outcomes. Sampled natural execution 1869 opcode starts spanning 3863 decoded bytes. Including artificial scenarios 3079 starts spanning 6302 bytes. Late stage, victory and timeout used RAM edits. No claim of full reachability.

[Baseline](baseline-verification.json), [first map](pass-001-verification.json) and [current verified checkpoint](pass-001-roles-verification.json) rebuilt byte-identically to input SHA-256 7ca704e6f27087185b768240160c64fd56341335d154ce5104b46804330f8e0a. map.validate passed. [State](state.json) and [current export](../maps/current.json) match [pass-001-roles](../maps/pass-001-roles.json), map SHA-256 83204c5848c8301048117afa4782f2b321ef9b6f89793941b9aefc247e32142a. Follow-up adds code comments with boundaries and evidence unchanged. Next phase reviews [current source](../generated/pass-001-roles/game.asm) for routine, branch, RAM names and behavior. Editorial completion pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Use buttons arrays for NES, including [] for release.

## Round 1 — commentary in progress

Input pass-001-roles. Coordinator verified continuous physical coverage and evidence and comments on all 163 regions. No incoming redirect leads.

## Round 1 — commentary handoff

[Complete readability review](../commentary/progress.md) of pass-001-roles covers all 163 regions and 711 units. Fixed PRG slots [0,1,2,3], header and CHR reviewed. No deferred ranges. Examples include [storage search and stack exit](../commentary/source/game.asm#L1552), [video queue and interrupt](../commentary/source/game.asm#L3339), [case-holder and inventory checks](../commentary/source/game.asm#L10943) and [route priorities](../commentary/source/game.asm#L12638). [Uncertainties](../commentary/uncertainties.md) describe boundary behavior, planner assumptions and unresolved data purpose. No new structural candidates. [Verification](../commentary/verification.json) rebuilt byte-identically and [reading copy](../commentary/reading-after.asm) refreshed. Structural classification unchanged at 40,976 / 40,976 bytes with zero unknown. Editorial audit pending.

## Round 1 — redirect in progress

Commentary accepted on pass-001-roles. Coordinator traced display dispatch through pattern expansion, storage field search through stack unwind, planner rank probes and case-holder versus shared inventory. Named mode and escape constants checked after repair. No incoming lead IDs. Check planner assumptions in commentary/uncertainties.md.

## Round 1 — redirect handoff

[Redirect review](redirect/r1-rooms/review.md), [lead outcomes](leads.json) and [level 5 branches](scenarios.json). Pass-001-roles unchanged, same verified map SHA and bank counts as above. 40976/40976 classified, exact unknown complement empty, zero proposed or changed bytes. All 90 dispatch entries resolve. Artificial planner overreads and floor descent confirmed. Combined sampled PC count 3600 spanning 7355 decoded bytes, natural subset unchanged. No ready lead or structural conflict. No toolkit issues found. Coordinator editorial audit and final verification remain.

## Round 1 — terminal handoff, whole-ROM classification complete

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001-roles](pass-001-roles-verification.json). Redirect consumed no inherited leads and resolved R1-route, R1-cursor and R1-edges without changing classification. The [room investigation](redirect/r1-rooms/review.md) and [lead ledger](leads.json) leave no ready structural proposals. Reproduced the room audit exactly. The [editorial repairs](../commentary/progress.md) incorporate these findings, correct the turn wrap and align query fields. No further disassembly cycle warranted.

Store and portable map validation both passed. State, current export, checkpoint and frozen maps share SHA-256 83204c5848c8301048117afa4782f2b321ef9b6f89793941b9aefc247e32142a. [Editorial review](../commentary/editorial-audit.md) and [fresh audit](../commentary/audit.json) passed for all 163 regions and 711 units. Verified source SHA-256 f41430cc731d2a3930b25e9be2e6eb314c3802526a4ddf7e96d8bde1ebd6249f rebuilt byte-identically to the unchanged input. [Reading copy](../commentary/reading-after.asm) refreshed. [Uncertainties](../commentary/uncertainties.md) remain about natural reachability and some data meanings. No toolkit issues found. [Archive options](../archive-options.json) retain the redirect review alongside the standard final documents. No archival, publication or cleanup performed.
