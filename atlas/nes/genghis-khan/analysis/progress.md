# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input initialized workspace, no checkpoint or leads. Baseline pending. Separate worker assigned prompts/disassembly.txt.

## Pass 001 — Genghis Khan NES

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete for this pass. Readability, editorial review, full gameplay and compatibility are separate. No incoming leads. The initialized empty internal store was loaded, [baseline](baseline-verification.json) was verified once and no baseline regions were imported. [Internal state](state.json) and [portable map](../maps/current.json) passed validation. [pass-001 verification](pass-001-verification.json) confirms byte-identical [source](../generated/pass-001/game.asm) from the [frozen mapping](../maps/pass-001.json). Map SHA-256 05d15acc772f959b1efd59889a332f1ffd1dbfc18ac88b2a547aa82ffbe3820f. Input/rebuild SHA-256 ada7066d9e71a81310fff78bc7037126798018a69dc2b92382c3cbdcd9b243b3.

[Counts](r1stats.py) use the sorted physical intervals, checked for exact adjacency. All 2,254 regions have evidence. Native code 10,348 bytes. Non-code 251,812 bytes includes Data 251,266, Text 498 and Image 48. This includes interpreted program streams as data for the 6502, not passive assets. No unknown complement. Static and observed provenance remain distinct. See [investigation](investigation.md) and [replay checklist](scenarios.json). Natural accepted opcode starts numbered 1,275 at startup and 341 additional during World Conquest setup. Artificial victory contributed 204 further starts and unification one more. Union 1,821 starts covering 3,997 native instruction bytes, 477 artificial-only. These measurements cover four short trace windows. No aggregate loss. Zero-capacity detail was intentionally discarded.

The remaining task is full source commentary and independent structural review, including the interpreter boundary model, null module headers and asset pools. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no blocker or confirmed bug.

| 8 KiB PRG | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 339 | 7853 | 8192 | 0 |
| 1 | 111 | 8081 | 8192 | 0 |
| 2 | 342 | 7850 | 8192 | 0 |
| 3 | 78 | 8114 | 8192 | 0 |
| 4 | 330 | 7862 | 8192 | 0 |
| 5 | 135 | 8057 | 8192 | 0 |
| 6 | 324 | 7868 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 183 | 8009 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 362 | 7830 | 8192 | 0 |
| 11 | 247 | 7945 | 8192 | 0 |
| 12 | 9 | 8183 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 0 | 8192 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 0 | 8192 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 0 | 8192 | 8192 | 0 |
| 20 | 21 | 8171 | 8192 | 0 |
| 21 | 0 | 8192 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 0 | 8192 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 0 | 8192 | 8192 | 0 |
| 26 | 12 | 8180 | 8192 | 0 |
| 27 | 0 | 8192 | 8192 | 0 |
| 28 | 1289 | 6903 | 8192 | 0 |
| 29 | 0 | 8192 | 8192 | 0 |
| 30 | 2878 | 5314 | 8192 | 0 |
| 31 | 3688 | 4504 | 8192 | 0 |

## Round 1 — commentary in progress

Input pass-001. Coordinator confirmed physical interval coverage and verification report. No incoming redirect leads. Review the interpreted streams as well as native services.

## Round 1 — commentary handoff

Pass-001 map and internal state unchanged. [Commentary progress](../commentary/progress.md) covers all 2,254 physical entries and 1,426 distinct reviewed units, including 986 individually named and decoded scripts. [Static checks](commentary-checks.json) resolved direct calls, all ordinary branches and switch destinations, and the 173 page-five overlay arguments. Five further computed-call vectors are documented. [Verified rebuild](commentary-verification.json) is byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. No deferred current-source ranges or new structural leads. [Remaining uncertainty](../commentary/uncertainties.md) concerns game meanings, data formats, callback selection and board wiring. Independent redirect can check the null module slot against subordinate overlay calls. Final editorial acceptance remains pending. No new [toolkit issues](toolkit-issues.md).

## Round 1 — redirect in progress

Pass-001 verified commentary and reading copy accepted for independent review. No incoming lead IDs. Zero-byte unknown complement. Check callback and module contracts and practical battle progression.

## Round 1 — redirect handoff

Pass-001 and verified commentary unchanged. [Review and exact empty complement](redirect/r1-review/review.md), [checks](redirect/r1-review/check.log), [gameplay](scenarios.json), [lead record](leads.json). Zero proposed or accepted bytes, no IDs consumed or produced. All 262160 bytes classified. No competing native boundaries. Static evidence resolves alternate overlay pushes, callback targets, package and command extents, shared sound stream and graphics across the audio-page split. Natural AI surrender, artificial tactical grid, victory portraits and final licensing card reached. Remaining natural routes and save wiring unverified. Final audit should incorporate the shared call labels, pool descriptions and terminal self-loop. No new toolkit issue. NES-01 remains nonblocking. No final audit or archive performed by redirect.

## Round 1 — final editorial acceptance in progress

No classification lead remains after redirect-001. Input pass-001, unchanged map and state. Final review targets the redirect corrections in [the independent review](redirect/r1-review/review.md) and the naming and explanation checks. The archive document selection preserves both the changed research plan and decisive findings. No archive execution.

## Final commentary acceptance after redirect 1

[Audit](../commentary/audit.json) passed for 2,254 scaffold regions and 2,319 attached review records, representing 2,217 distinct units. [Verification](../commentary/verification.json) was byte-identical and the refreshed [reading copy](../commentary/reading-after.asm) contains the reviewed source. [Final editorial notes](../commentary/progress.md) cover the ending self-loop, shared bridge targets, callback predicates and mixed graphics and score pools. No further structural or commentary gaps, no new toolkit issue. [Known limits](../commentary/uncertainties.md) remain on gameplay reachability, detailed resource semantics and RAM wiring. Source SHA-256 af215266d4644e20e7fae2d34a62954824d522f94931c98e7b0445c0a5ee9086. Map and state unchanged.

## Terminal handoff — round 1, pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and current-source editorial acceptance complete. The configured store and portable map validators both returned ok. The state, current map, pass-001 and both frozen commentary inputs match the checkpoint map digest above. The input and both rebuild reports match the original workspace identity. The final source hash matches [audit](../commentary/audit.json) and [verification](../commentary/verification.json), and the reading copy includes that source. Independently checked ordered physical coverage, evidence and code views, reviewed scaffold equality and the full interval union of 2,217 units. The 986 inline stream entries share their unit with the native entry immediately before them. No separate empty-range review is needed. [Redirect-001](redirect/r1-review/review.md) left [no ready leads](leads.json). Its line references and diagnostic output refer to the pre-acceptance source identified there. Use the final [commentary handoff](../commentary/progress.md) for current locations.

[Archive options](../archive-options.json) account for all additional Markdown in the two trees. Both research documents are retained and there were no scratch Markdown documents to omit. [Game identification](gameplay.md) records the release evidence. The ROM, analysis state, captures and assembly remain local. No toolkit edit, cleanup, publication or archive execution. Disk at handoff had 24 GiB available, scratch 12 MiB. One [missing input-validation feature](toolkit-issues.md) with workaround, no blocker. Natural victory, hardware persistence and exact divisions within mixed resource pools remain unverified. See [scenarios](scenarios.json) for artificial versus ordinary execution.
