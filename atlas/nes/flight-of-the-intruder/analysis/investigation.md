# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.


## Round 1 investigation record — incomplete ROM classification

ROM classification: 40.00% (52441 / 131088 bytes classified; 78647 bytes unknown).

Authoritative checkpoint: [pass-001-audited verification](pass-001-audited-verification.json), [portable current map](../maps/current.json), [frozen map](../maps/pass-001-audited.json), [generated source](../generated/pass-001-audited/game.asm), [internal state](state.json). Validation succeeded; ca65/ld65 rebuild is byte-identical. Earlier pass-001 and pass-001-final checkpoints remain historical; final audit removed 12 unsupported static bytes. Input SHA-256 remains `7ac70d72fbcbf62091bdaf7c465b4fb9e7efb116990b35f26f07a9cba8571348`. No toolkit/input edits, publication, archive or deletion performed.

21,765 Code bytes (15,228 Observed, 6,537 Static); 27,673 Data and 3,003 Text bytes. 1,006 regions all carry structural evidence; code has explicit execution views. Execution coverage is separate: 7,155 distinct fetched physical instruction starts across scenarios, 5,774 in natural scenario sets and 4,092 in artificial sets (overlap allowed). Max aggregate_dropped=0; event detail was intentionally disabled. Static paths are never labeled Observed, and artificial scenarios do not prove natural reachability.

| Physical 8 KiB PRG bank | Code | Data/Text | Unknown |
|---|---:|---:|---:|
| 0 | 2769 | 336 | 5087 |
| 1 | 4316 | 0 | 3876 |
| 2 | 0 | 2002 | 6190 |
| 3 | 0 | 1427 | 6765 |
| 4 | 0 | 5155 | 3037 |
| 5 | 0 | 568 | 7624 |
| 6 | 787 | 49 | 7356 |
| 7 | 2509 | 4058 | 1625 |
| 8 | 5537 | 0 | 2655 |
| 9 | 871 | 3044 | 4277 |
| 10 | 0 | 3937 | 4255 |
| 11 | 0 | 1672 | 6520 |
| 12 | 0 | 2031 | 6161 |
| 13 | 0 | 3088 | 5104 |
| 14 | 3588 | 1340 | 3264 |
| 15 | 1388 | 1953 | 4851 |

The 16-byte header is classified Data separately. Full machine-readable counts and exact unknown complement: [counts](pass-001/counts.json), [unknown ranges](pass-001/unknown-ranges.json). No CHR ROM or trainer.

Static evidence: validated reset/NMI/IRQ vectors, fetched bank-aware roots and bounded branch/fallthrough closure; direct JSR entry contracts were explored in three shrinking batches, without propagating across returns or mapper stores. Specific data includes five eight-byte mode dispatch records, five effective mapper selectors, text pointer data, mission/screen/rank text and hardware vectors/header. [Uniform-data evidence](pass-001/uniform-data.json) documents 27,538 generic data bytes: uniform 00/FF interiors, nearby boundary inspection and conflicting-code check; eight-byte margins retained unknown, purpose unresolved. Generic data is a completed structural classification, with no unsupported fill-purpose claim.

Audit correction: hypothetical NMI branch at C612 calls $81F9. Under bank pairs0/1,6/7,10/11,12/13 the targets produced incoherent KIL/BRK/stack fragments; direct call plus valid decoding was insufficient because flag/bank entry preconditions were not proved. Removed 12 bytes (physical 521..523,49673..49676,82441..82444,98825); these stay unknown. Bank8 $81F9 was actually fetched in cockpit scenarios and remains code. [Call audit](pass-001/call-audit.json), lead R1-NMI-CONTEXT. This is a localized rejection, not a claim that these bytes are dead or generic data.

Gameplay: natural licensing/title, mission-one map/briefing, carrier launch and F-4 combat were visited and exercised. Supported artificial mode initialization visited A-6 sea-target combat. Later mission6/12 map patches, landing variants and ending attempts did not prove their full intended states. [Scenario checklist/recipes](scenarios.json) preserves precise inputs, RAM patches, budgets, captures and obstacles; [gameplay research](gameplay.md) records manual source and unconfirmed routes. Representative easy gains were followed; further progress needs campaign/consumer contracts rather than longer early-game repetition or more arbitrary patches.

Next separate phase: commentary across all current classified source, then redirect. Lead IDs: R1-ASSETS, R1-PROGRESSION, R1-STATIC-CALLS; verified R1-MODES and narrowed rejection R1-NMI-CONTEXT. No terminal exhaustion claim: obvious missing facts and concrete redirect tests are recorded in [leads](leads.json) and [handoff](disassembly-round1-handoff.md). Full readability/editorial audit remains deferred to its assigned phase.

No toolkit issues found. [Persistent toolkit report](toolkit-issues.md). Disk at handoff: approximately 27 GiB free; cited evidence retained and scratch under 1 MiB.

## Round2 disassembly completed — incomplete classification

ROM classification: 99.63% (130603 / 131088 bytes classified; 485 bytes unknown).

Accepted all78,162 uniquely new evidence-backed bytes from the independently reviewed connected packet:11,100 Code (4,718 artificial Observed;6,382 Static),66,775 Data and287 Text. Current totals: 32865 Code, 94448 Data, 3290 Text. Every original region survives exactly, including evidence/views/commentary metadata. Optional existing Static-to-Observed upgrades were not applied; they add no classified bytes. Code records preserve per-instruction bank contexts and EC12 canonical BIT plus EC13 alternate-entry evidence. B9B6 remains the JMP operand; non-code startsB9B7. Conditional/asynchronous interfaces retain qualified scope.

Authoritative new checkpoint: maps/pass-002-reviewed.json, generated/pass-002-reviewed/game.asm, analysis/pass-002-reviewed-verification.json. Internal analysis/state.json and maps/current.json saved and validated. Configured release binary generated and reassembled ca65/ld65 source byte-identically; ROM SHA-256 remains 7ac70d72fbcbf62091bdaf7c465b4fb9e7efb116990b35f26f07a9cba8571348. No toolkit/input changes. All prior commentary source/review/history remain untouched; generated new source requires a separate entire-current-source commentary pass. No archive/publication/deletion.

Evidence/independent reasoning: analysis/pass-002/independent-review.md, critical-decodes.json and instruction-review.json. Exact counts/per-bank totals and485-byte unknown complement: counts.json/unknown-ranges.json. Frozen primary packet: analysis/redirect/round1-20261211/review-index.json. R1-ASSETS, R1-PROGRESSION and R1-STATIC-CALLS verified for these structural slices; natural use remains unresolved for static entries and artificial routes. R1-NMI-CONTEXT remains rejected for its original wrong-context entries.

Reused corrected later-flight/victory experiments and representative milestone checklist in analysis/scenarios.json; no unchanged scenario replay. Landing remains unproved, and prior failed shortcuts remain historical. Existing saved fetch/context evidence sufficed for this pass; no new productive gameplay experiment was identified for the remaining mixed islands. This is an easy-gain stopping point, not terminal gameplay/investigation exhaustion. After commentary, redirect should review485 residual bytes and missing entry/stack/bank/indirect contracts using the exact complement; do not simply reinterpret all mixed gaps as Data. No toolkit issues found; preserve analysis/toolkit-issues.md.

| Physical 8 KiB bank | Code | Data/Text | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 5773 | 2401 | 8174 | 18 |
| 1 | 5759 | 2389 | 8148 | 44 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 1264 | 6923 | 8187 | 5 |
| 7 | 3230 | 4941 | 8171 | 21 |
| 8 | 7776 | 24 | 7800 | 392 |
| 9 | 1895 | 6297 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 5440 | 2747 | 8187 | 5 |
| 15 | 1728 | 6464 | 8192 | 0 |

Header16 bytes classified Data separately. Unknown gaps are excluded from totals.

## Round3 disassembly completed — incomplete classification

ROM classification: 99.98% (131068 / 131088 bytes classified; 20 bytes unknown).

One bounded pass independently accepted465 Static bytes (432 Code,33 Data), with no execution/natural reachability claim. Totals33297 Code,94481 Data,3290 Text. All6260 existing regions and144 protected commentary/review files unchanged. Input/toolkit unchanged. Checkpoint maps/pass-003-reviewed.json and generated/pass-003-reviewed verified byte-identically with configured release binary; report analysis/pass-003-reviewed-verification.json. Internal state/export saved and valid.

Independent actual source/consumer/stack/bank reasoning: analysis/pass-003/independent-review.md; exact219 configured decodes and5 external instruction-start continuations: independent-decodes.json and review-checks.json. Frozen round2 packet unchanged. All four R2 leads verified: DIRECT-CONSUMERS13,STATUS-CALLBACK84,STATIC-HELPERS361,TEXT-RETURNS7 bytes; prior history preserved. Status0799 precondition0..6 and Y0..2;9CA4 table callback accepted,9CF8 unknown; text guarded/async two-frame qualifiers and C480 indirect boundary preserved.

Exact unknown complement:1411/5,4157/7,55495/4,56541/1,72968/1,117611/1,117770/1 (physical offset/length); analysis/pass-003/unknown-ranges.json. No unchanged gameplay replay: later-flight/victory already visited artificially; landing still lacks corrected incoming-approach contract. This is a connected ready-batch acceptance stop, not terminal exhaustion. Next separate phase commentary must integrate432 new Code bytes/33 Data bytes and changed dependency/boundary notes against all current classified source, reusing existing sound review. Original commentary/source/review unchanged here. Then redirect reviews20 residuals under evidence-policy.md. Final editorial audit pending. No toolkit issues found; analysis/toolkit-issues.md preserved.

| Physical8KiB bank | Code | Data/Text | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 5773 | 2407 | 8180 | 12 |
| 1 | 5803 | 2389 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 1264 | 6923 | 8187 | 5 |
| 7 | 3251 | 4941 | 8192 | 0 |
| 8 | 8140 | 51 | 8191 | 1 |
| 9 | 1895 | 6297 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 5443 | 2747 | 8190 | 2 |
| 15 | 1728 | 6464 | 8192 | 0 |

Header16 Data bytes counted separately. Exact counts: analysis/pass-003/counts.json. Disk26GiB free; scratch992KiB; no deletion/publication/archive or live worker jobs. Compact handoff analysis/disassembly-round3-handoff.md.
