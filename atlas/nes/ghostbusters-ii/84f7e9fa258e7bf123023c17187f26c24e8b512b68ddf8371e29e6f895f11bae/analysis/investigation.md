# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 evidence and lead outcomes

ROM classification: 72.87% (191043 / 262160 bytes classified; 71117 bytes unknown).

Final checkpoint: `maps/pass-001-final.json`, `generated/pass-001-final/`, `analysis/pass-001-final-verification.json`; map validation and ca65 rebuild byte-identical. Header16 bytes classified Data. {'Data': 26744, 'Image': 144384, 'Code': 19915}. Exact per-bank metrics and unknown complement: `analysis/round-001/metrics.json`, `unknown-ranges.json`.

| Space/bank | Code | Data (incl. images) | Unknown |
|---|---:|---:|---:|
| PRG0 | 2198 | 74 | 5920 |
| PRG1 | 3181 | 1275 | 3736 |
| PRG2 | 3830 | 1074 | 3288 |
| PRG3 | 0 | 8186 | 6 |
| PRG4 | 1901 | 4 | 6287 |
| PRG5 | 1139 | 4790 | 2263 |
| PRG6 | 573 | 4 | 7615 |
| PRG7 | 1487 | 1892 | 4813 |
| PRG8 | 6 | 0 | 8186 |
| PRG9 | 6 | 82 | 8104 |
| PRG10 | 6 | 0 | 8186 |
| PRG11 | 0 | 6914 | 1278 |
| PRG12 | 6 | 8186 | 0 |
| PRG13 | 0 | 4915 | 3277 |
| PRG14 | 1919 | 0 | 6273 |
| PRG15 | 3663 | 2644 | 1885 |
| CHR0–15 (each) | 0 | 8192 | 0 |

Annotation evidence covers 191043 classified bytes (647 regions); semantic readability is the next commentary phase, not asserted complete. Durable runtime coverage: {'unique_rom_opcode_offsets': 4794, 'unique_rom_instruction_bytes': 11345, 'durable_natural_opcode_offsets': 0, 'durable_artificial_opcode_offsets': 4794} (opcode starts and instruction bytes separate from classification). Historical first server observed441 opcode starts at59frames before an external process exit; current durable coverage comes from later artificial scenario traces. Aggregate/detail budgets saved in `trace-*.json`; capacity0 deliberately drops details while preserving aggregates, aggregate_dropped=0 in retained summaries.

Progression: natural boot/title; verified artificial running10, driving12, Statue/river23, museum31, Vigo portrait40 and ending37. Final museum35 attempted and rendered; full combat trigger unresolved. Credits39 attempts ended with external exit143, not a toolkit defect; practical recipe retained. Rejected title wait patches0510/05 were restored away and did not establish progression. Static RAM-only successor roots and conservative call contracts grew code; a stricter audit separated ordinary RTS stack precondition from actual caller reachability. Final static expansion467bytes, closure reached; museum35 gave zero new fetched offsets.

Lead outcomes: D001/D003/D004 verified; D002 rejected, no unchanged retry. R001–R004 are redirect investigations with missing facts/recipes in leads.json. No prior ready leads existed. This is ordinary easy-gain handoff, not terminal research exhaustion. All classified boundaries/evidence retained; no unsupported unknown bytes promoted to data because unexecuted.

No toolkit issues found; `analysis/toolkit-issues.md`. External process143 interruptions and documented conservative bank propagation are limitations, not demonstrated toolkit bugs. No toolkit or ROM edits. Input SHA256 remains 84f7e9fa258e7bf123023c17187f26c24e8b512b68ddf8371e29e6f895f11bae. Free disk at handoff approximately22GiB; cited evidence retained. Compact handoff: `analysis/disassembly-round-001.md`.

## Round 2 — disassembly complete, classification incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Accepted 71,113 previously unknown bytes (15,238 Code +55,875 Data); by kind now {'Data': 82619, 'Code': 35153, 'Image': 144384}. Exactly one pass from pass-001-final, baseline not repeated. Static provenance throughout new annotations; structural role and reachability kept separate. R001/R002/R003/R005 verified for 13,159/31,634/24,241/2,079 bytes. All previous647 regions retained byte-for-byte, including IDs and provenance; new206 regions, total853.

Independent review: [structural-review](round-002/structural-review.md), all6,608 fresh bank-aware decodes,34 BIT-skip alternatives, individual37 residual routine contracts,61 Data proposals. B431 unwinds stack; no returning fallthrough. Progress table ADA5 has six words; false ED70 unofficial decode excluded and glyph Data accepted. Seven column containers/eight sprite directories and audio/resource formats meet independent consumer/boundary constraints. Generic non-code does not claim complete original schema.

| Space/bank | Code | Data + Image | Unknown |
|---|---:|---:|---:|
| PRG0 | 4600 | 3592 | 0 |
| PRG1 | 6179 | 2013 | 0 |
| PRG2 | 5733 | 2459 | 0 |
| PRG3 | 0 | 8192 | 0 |
| PRG4 | 2017 | 6175 | 0 |
| PRG5 | 3201 | 4988 | 3 |
| PRG6 | 2951 | 5241 | 0 |
| PRG7 | 3914 | 4278 | 0 |
| PRG8 | 6 | 8186 | 0 |
| PRG9 | 6 | 8186 | 0 |
| PRG10 | 6 | 8186 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 6 | 8186 | 0 |
| PRG13 | 0 | 8192 | 0 |
| PRG14 | 2311 | 5880 | 1 |
| PRG15 | 4223 | 3969 | 0 |
| CHR0–15 (each) | 0 | 8192 | 0 |

Header16 classified Data. Exact metrics/complement: round-002/metrics.json and round-002/unknown-ranges.json, computed from internal analysis/state.json. Four unknown RTS bytes at physical42070+1 (PRG5:A446),42761+2 (PRG5:A6F9),115392+1 (PRG14:C2B0). Lack of an independent code/data anchor retains ambiguity, while neighboring selected RTS handlers are Code. Rounded100.00% is incomplete. Primary remaining review: redirect/r001-a01/unproposed-four-bytes.json; no terminal exhaustion asserted by this phase.

Checkpoint pass-002-final: map validation ok; ca65 generation/rebuild byte-identical; analysis/pass-002-final-verification.json. State/current/checkpoint SHA256 eb3fb20b6571114fea60ebe1d2c1ea7ad48366a3caed1e8e71d050f128d72267. Frequent durable intermediate map saves completed. ROM hash unchanged; no toolkit/ROM edits, publication or cleanup.

Before acceptance preserved entire prior commentary at [prior-commentary-pass-001-final](round-002/prior-commentary-pass-001-final/) with round-002/prior-commentary-manifest.json. Existing maintained commentary/source unchanged and still refers to prior map. Full current-source commentary must now carry forward valid physical/dependency names/prose and cover every new region; editorial audit/final completion gates remain pending.

Scenarios/progression evidence reused: representative running/driving/river/museum mechanics and ending37. No new runtime experiment: no changed structural question justified unchanged replay. Full Vigo combat/natural credits unclaimed; documented external143 credits attempts retained. No toolkit issues found; [report](toolkit-issues.md). Compact handoff: [disassembly-round-002](disassembly-round-002.md).

## Explicit Manual fallback, no new investigation

User-authorized exception applied to exact four-byte complement 42070+1,42761+2,115392+1 after <=10-byte preflight. Generic Data/Manual only; unknown meaning and prior code-versus-data ambiguity retained. No redirect or new execution evidence. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). See fallback-disassembly.md and fallback-disassembly/metrics.json for provenance limits, per-bank counts and verified pass-003-manual-fallback checkpoint. Prior rejection records remain valid as evidence assessments. No toolkit issues found.
