# Disassembly round 1 handoff

Exactly one pass; incomplete. ROM classification: 72.41% (118647 / 163856 bytes classified; 45209 bytes unknown).

Checkpoint: maps/pass-001.json / generated/pass-001 / analysis/pass-001-verification.json, byte-identical; map.validate passed. Baseline also verified. Current state analysis/state.json, portable map maps/current.json. Input hash unchanged. 237/237 evidence annotations; 10,316 code,108,331 non-code. Commentary not yet done. Durable observed union4,054 instruction starts/8,795 instruction bytes includes artificial scenarios; separate metric.

| Section/bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 0 | 156 | 156 | 8036 |
| PRG 5 | 898 | 232 | 1130 | 7062 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 849 | 1163 | 2012 | 6180 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 247 | 0 | 247 | 7945 |
| PRG 13 | 929 | 0 | 929 | 7263 |
| PRG 14 | 4221 | 37 | 4258 | 3934 |
| PRG 15 | 3172 | 231 | 3403 | 4789 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Header16 classified. Evidence scope and provenance: bank-aware static graph from validated vectors and actual contextual roots; reviewed full candidate listing, no instruction overlap/unofficial/KIL/BRK anomalies. Generic Data banks0-3 uniformFF;6-9 repeated map/tile/pointer/attribute content;11 graphics/palette content. CHR full32KiB Image by declared patternstorage and rendering. Uniform runs and debugsequence independently bounded. Generic data makes no exact schema/semantic-extent claim. Evidence files: round1/contexts-initial.json, contexts-final.json, candidates-final.json, candidate-review-final.txt, prg-pattern-review.txt, debug-flag-review.json, metrics.json, unknown.json; scenario/patch ledger round1/rpc.jsonl and analysis/scenarios.json.

Gameplay: startup/title, park mechanics, initialized cemetery stage5 and fence stage6, Hyde dark world and left+Up+B tested. RAM04A5=1 enables supported port2 A/B; use30-frame holds,2-frame pulses miss handler. RAM1A patches alone did not prove stages;1B is initialized copy. Delay helper C6AE proven busy wait; at instruction boundary PC inC6B8..C6CC may redirect to RTS C6CC with caller stack intact. Exact successful edits retained skipped-hyde-delays.json/skipped-ending-delays.json. Restore snapshots and release/reassert both ports. All snapshot/editor scenarios artificial.

Ending attempt entered bank4 from stage6 but process exit143 interrupted final replay before terminal frame; boss/alternateending unvisited (position/scroll contract missing). No terminal exhaustion claim. No more long play needed before next structural investigation. Initial empty leadlist; R1-L1 verified; R1-L2 terminal/boss route ready; R1-L3 inline dispatch/controlflow ready; R1-L4 audio code/table/stream boundaries ready. Read exact recipes/evidence in leads.json and investigation.md. Mixed unknownbanks4/5/10/12-15 remain; exact residual complement round1/unknown.json. Connected static paths and specific non-code table slices should be next, not whole-gap guesses.

Local helper race interrupted first session, fixed atomic requests; final server process exit143 caused late replay loss, not attributed to toolkit. Existing artifacts preserved; code batch recreated from durable contexts/candidates. No toolkit issues found (analysis/toolkit-issues.md). No toolkit/input edits; no publication/archive/deletion. Coordinator should begin full current-source commentary, then redirect these leads.
