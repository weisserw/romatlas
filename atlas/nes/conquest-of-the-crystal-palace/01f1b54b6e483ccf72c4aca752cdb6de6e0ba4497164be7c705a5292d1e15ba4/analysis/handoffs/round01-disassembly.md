# Round 1 disassembly handoff

ROM classification: 55.96% (146710 / 262160 bytes classified; 115450 bytes unknown).

Status: phase complete; ROM incomplete. Configured release binary unchanged. Source/checkpoint verified byte-identical; no toolkit issues found (analysis/toolkit-issues.md). All experiments ended.

- Final internal state: analysis/state.json; portable map: maps/current.json.
- Exact verified checkpoint: maps/pass-001-final.json; generated/pass-001-final/game.asm; analysis/pass-001-final-verification.json. Baseline and pass-001 retained.
- Counts: code9750, data/image136960, unknown115450; per-bank/annotation/execution data in analysis/round01/classification-counts.json; unknown complement in unknown-ranges.json.
- Execution lower bound:4659 physical instruction starts,9651 bytes; natural startup/intro versus artificial later stages separately evidenced. All4799 classified regions have evidence;15 labels only, so commentary must review full current source and add readable semantics.
- Progression: title and crystal introduction naturally; stages1..5 artificial initialized gameplay with attacks/jumps/dog; terminal mode6/stage6 visibly shows CONGRATULATIONS/THANK YOU/FOR PLAYING. Best captures later-action-2..5.png, milestone-1.png, terminal300.png; snapshots and exact recipes in scenarios.json and round01 scripts. Boss/shop transition contracts unresolved.
- Main structural finding: JSR$F980 consumes return address and dispatches through inline words. Never linear-decode those words or assume ordinary return. Seven-word main table and four-word live-level table proven by selector guards; other patterned inline gaps genericData, selected-domain extent unasserted.
- Ready next work: R1-005 other selector domains/connected fixed-bank handlers; R1-006 stage object pointer consumer$D9B3/actor initializer$D9C1 to establish boss/shop position/transition contract; R1-008 bounded mixed PRG data pattern/boundary investigation. PRG1 contains observed code, so avoid whole early-bank data assumptions. Exact evidence and recipes in leads.json/investigation.md.
- Controller correction: NES input uses arrays {buttons:[...]}; old button/pressed experiments were attract-mode only. Snapshots restore held input; reassert desired buttons. Two process/budget interruptions documented; completed evidence retained, unfinished branch only resumed.

| Bank (8 KiB) | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG0 | 0 | 402 | 7790 |
| PRG1 | 200 | 1675 | 6317 |
| PRG2 | 0 | 1326 | 6866 |
| PRG3 | 0 | 461 | 7731 |
| PRG4 | 0 | 268 | 7924 |
| PRG5 | 0 | 880 | 7312 |
| PRG6 | 0 | 0 | 8192 |
| PRG7 | 1096 | 643 | 6453 |
| PRG8 | 2034 | 0 | 6158 |
| PRG9 | 0 | 0 | 8192 |
| PRG10 | 453 | 14 | 7725 |
| PRG11 | 0 | 0 | 8192 |
| PRG12 | 9 | 0 | 8183 |
| PRG13 | 72 | 89 | 8031 |
| PRG14 | 4381 | 14 | 3797 |
| PRG15 | 1505 | 100 | 6587 |
| CHR0–CHR15, each | 0 | 8192 | 0 |


No terminal rejection review required for this ordinary productive phase handoff. Do not interpret this pass as full easy-gain/structural-research exhaustion; continue commentary then redirect from these concrete questions. Preserve all artifacts; no cleanup.
