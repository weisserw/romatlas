# Round 1 disassembly handoff

Pass complete; ROM incomplete. Continue with separate commentary worker, then redirect. Do not restart baseline or repeat unchanged failed final-stage patch.

ROM classification: 70.98% (279101 / 393232 bytes classified; 114131 bytes unknown).

- Internal state: `analysis/state.json`; portable NES map: `maps/current.json`.
- Fresh verified checkpoint: `maps/r001-disassembly.json`, `generated/r001-disassembly`, `analysis/r001-disassembly-verification.json`. Map SHA256 `e469ba65ce42e59654ef450c3bdd1d4fae89f860b7ab1dcb0cfc2fb52439dafd`. Valid, byte-identical whole-image ca65 rebuild; unchanged input hash `5bb4b0afa39465410fc0f0558073206f582032d676af115cc3ad7fadb887d8ff`.
- Structural totals: Code13802, Data3155 (header16, vectors6, exact uniform generic-data runs3133), Image262144. Unknown251 physical intervals; full complement and per-bank counts in `analysis/r001/classification-summary.json`, `per-bank-counts.csv`, progress/investigation ledgers.
- 1954 regions all have evidence. Only3 semantic labels; full current-source readability/commentary remains required. Static alternate branch code retains Static; exact actual instruction fetch extents retain Observed. No RAM fetch attributed to ROM origin.
- Execution union separately:5056 unique ROM instruction starts,9739 effective context identities, RAM trampoline start$01fd. Saved aggregates have aggregate_dropped0; detail capacity0 intentional, no detail evidence claimed. No natural route claim for edited scenarios.

ROM title observed: The Flintstones: The Rescue of Dino & Hoppy,1991 Taito, likely US. Natural route boot200frames→Start2/release60 gives intro→Start2/release180 gives stage0; movement/jump/club exercised. Successful artificial later-area recipe: restore `r001/game2.snapshot.json`, reassert released inputs, patch RAM$0303=$0a,$0300=$08;90traced+120untraced settling frames,then20traced right+a+b. Normal life loss/reload followed by coherent blue-rock cliff/flying enemies scene; `shortcut10-settled.png`, exercised scene and exact contexts prove visit. Durable snapshots and exact budgets/presses/releases in `analysis/scenarios.json`, scripts and `r001/rpc-direct.jsonl`.

Candidate final-area stage$11 with identical recipe reverted$0303 to0; final/ending unvisited. This observed overwrite motivates loader/progression research, not another unchanged patch. No arbitrary register jumps or ROM backing edits. External source hypotheses and version uncertainty in `analysis/gameplay.md`; walkthrough full-page retrieval failed, sources did not classify ROM bytes.

Redirect leads (`analysis/leads.json`):
1. R001-L01 CPU$b84e / physical79966 indirect JMP($001b), indexed pointer reads$b851/$b852; establish selector/extent/entry contracts and connected batch.
2. R001-L02 stage loader bank10$82c5 writes0303 from$87d2[05e5], bank8 mode table$8337,0301/038a state contracts. Recover map/basketball/boss/final/ending initialization; first final-stage shortcut's failure scope is the uninitialized recipe only.
3. R001-L03 banks0..5 structured non-code-looking records. Already accepted maximal repeated runs; larger data blocks need bounded consumer/boundary inspection. Lack of semantic schema alone must not retain clear non-code unknown.

Stopping rationale: initial startup/static paths, title/intro, representative normal stage mechanics, a practical successful later-state shortcut and one failed final candidate completed. Full connected static scan used max_instructions15000 (visited3852,no exhaustion), yielded3096 reviewed alternate-path bytes and one unresolved indirect frontier. Follow-on exact-fetch gains were1151 bytes, then0 for failed final candidate. Remaining work is selector/consumer/data-boundary research for redirect; no terminal research exhaustion claim or full-game compatibility claim.

Toolkit report: `analysis/toolkit-issues.md`,1 suspected bug NES-001 (discovery candidate execution_coverage alwaysfalse/Static even at accepted fetch roots),0 confirmed bugs/missing features,no blockers. Workaround saved-context join plus exact decoder lengths. No toolkit edits. Persistent file-RPC host terminatedexit143; all useful state/contexts/checkpoints preserved. Use direct driver for new bounded sessions: map.load,emulator.start,snapshot.import,reassert buttons,trace configuration; named snapshots do not survive. Baseline artifacts retained once. Earlier empty r001-batch1 remains historical; latest checkpoint supersedes it.
