# Investigation ledger

## Round1 disassembly

Scope: baseline, reset/NMI/IRQ static code, bounded startup/accepted-input gameplay, built-in cheat, representative late-stage RAM shortcuts and obvious non-code structures. See analysis/progress.md for exact classification/per-bank counts, analysis/scenarios.json for replay and analysis/leads.json for lead IDs/statuses. All artifacts local.

Accepted: 5326 vector-root instructions initially, then connected observed-root batches; all initial decoded instructions official, no overlap. Fixed CNROM PRG windows [0,1,2,3]. Indirect barriers at physical3260,3371,54BC,54BF initially remained. Bounded review of pointer/ASCII/record patterns, maximal uniform runs and graphics-facing CHR resources supplied data classifications; unsupported mixed gaps retained unknown. CHR bank2 upload was localized: endpoint C1E0 encodes06FE, payload C1E2..C470 equals RAM0470..06FE in actual1/5/10 and stage3/7 captures. This corrects first checkpoint's overbroad image role without inventing uploaded code views.

Runtime: initial protocol-style button/pressed requests returned success with no inputs (NES-001); earlier captures remain attract evidence only. Correct buttons lists unlocked cheat, exposed sideview transitions, stage3 and7 active caverns. RAM shortcuts used source-established main-loop progression, separately restored snapshots and exact patches. Ending tests patched03A6 and scroll endpoint controls; revised test wrapped final stage to0, so neither boss defeat nor ending is claimed. The changed second test tested strict-greater endpoint branch rather than repeating first test. No final exhaustive rejection review is claimed or required for this productive handoff.

Remaining promising research: R001-SOUND-DISPATCH (indirect audio dispatch plus handlers/data), R001-RESIDUAL-STRUCTURE (short table/pattern gaps and mixed late-game routines), R001-ENDING (boss/final victory contract). No ready starting leads existed. Do not repeat startup or same ending patches without new premise. Investigate these before deciding terminal exhaustion; unknown means structural ambiguity, not unknown game meaning. Toolkit issue report: analysis/toolkit-issues.md.


## Round 2 disassembly

# Disassembly round 2 — structural batch accepted, incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Independent review accepted all 21 Code intervals (1,638 bytes) and 38 Data intervals (6,162 bytes), adding 7,800 unique bytes to pass-001-final. All new annotations are Static with exact physical bounds; PRG execution views use effective banks [0,1,2,3], CPU = file offset + $7FF0. Existing regions are unchanged. maps/current.json and analysis/state.json validated; fresh maps/pass-002-final.json / generated/pass-002-final rebuild byte-identically (analysis/pass-002-final-verification.json). ROM SHA256 remains 4728808a5afc3bff8b4bbef8db946e04e95cdf89b225a2fe1e2a9006a9152f10.

| Physical bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 6090 | 2102 | 8192 | 0 |
| PRG 1 | 3141 | 5051 | 8192 | 0 |
| PRG 2 | 7010 | 1182 | 8192 | 0 |
| PRG 3 | 6037 | 2154 | 8191 | 1 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Review: decoded complete new routine bodies, their direct shared continuations and independently supported entry contracts against closure.json/closure.txt, inspected residual bytes and established consumer references in unknown-inspection.txt, and freshly decoded all 21 canonical intervals (analysis/disassembly-r002/rpc.json). Sound dispatch has seven effect slots and six modulation slots; enemy initializer/update arrays each have 24 targets, including secondary type19 producer. Exact data boundaries follow numeric/text/palette/phase patterns and consumer contracts. Clear noncode whose full internal organization is unresolved remains generic Data with mechanical role explanation; no raw-export or lack-of-execution inference. The finite terrain asset interval includes palette plus seven repeated 256-byte tile pages. B370/B373 overlapping LDY/BIT entries remain one canonical byte stream, with alternate-entry note for commentary.

Changed premise independently accepted: BDE9..BFF1 is a coherent cockpit initializer with balanced control/stack behavior, uploaded main-state continuation, D8D9/9F93 callees, and specific parameter arrays. C000/C003 are duplicate reset/NMI trampolines; BFF1..C000 is uniform FF Data. Code-byte seed reads BE3A,X do not imply Data overlap. Prior provisional whole-sound-resource interpretation is superseded only for this localized split. No unsupported instruction pointer alone is treated as code.

Reachability is separate: redirect ending evidence reuses artificial altitude/state contract and observed welcome/HOME AGAIN captures. Its exact patches, releases, snapshots, timed-out budgets and context-pagination limitations remain in analysis/redirect/r001-a/findings.md and scenarios.json. No unchanged gameplay replay, natural full-game route or exhaustive credits/compatibility claim. Broad later-stage and ending checklist reviewed; ready structural leads and their connected continuations are exhausted for this pass without an additional useful runtime question.

Residual: physical $7DBC..$7DBD / CPU $FDAC is an isolated $60 between pulse setup return FDAB and established routine FDAD. No caller/selector/fallthrough or independent noncode pattern distinguishes intentional no-op from padding. Accepted routines elsewhere have multi-instruction mechanical contracts or bounded dispatch structure; that is the discriminating difference. No forced-PC experiment would resolve this. Review: analysis/redirect/r001-a/residual-review.md. Unknown remains one byte despite rounded 100.00%; whole-ROM classification remains incomplete, and this is not final acceptance or terminal exhaustion.

Leads R001-SOUND-DISPATCH, R001-RESIDUAL-STRUCTURE and R001-COCKPIT-INITIALIZER verified for supported batch, with FDAC retained separately. R001-ENDING remains verified artificial output. Full CURRENT-source commentary must run after rebase; old commentary/source/game.asm and history preserved unchanged (SHA256 13661473d770d796cba68aa1382560a90c6c99b620d47a49e8749dea40139f88). Handoff: analysis/handoff-disassembly-r002.md. No toolkit modifications; existing confirmed bug NES-001 and missing feature NES-002 remain, neither blocks this checkpoint; no new toolkit issue found. See analysis/toolkit-issues.md. No archive, publication, deletion or cleanup.



## User-directed residual fallback

Exact sole residual $7DBC/FDAC was assigned Manual Data under explicit <=10-byte batch exception, not a new structural inference. Evidence-backed65551 +Manual1; unknown0. Prior isolated RTS versus padding ambiguity and research remain preserved. See analysis/handoff-disassembly-fallback.md and analysis/disassembly-fallback-complement-before.json. New checkpoint pass-003-manual-fallback verifies byte-identically; no redirect research.
