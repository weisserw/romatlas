# Disassembly round 1 handoff

Outcome: incomplete; exactly one substantive disassembly pass. No commentary/redirect work performed. ROM classification: 99.30% (24419 / 24592 bytes classified; 173 bytes unknown).

Verified baseline: analysis/baseline-verification.json. Current checkpoint: maps/round1-disassembly.json and generated/round1-disassembly; analysis/round1-disassembly-verification.json confirms byte identity. Current internal state analysis/state.json; supported ROM-free export maps/current.json. Input hash remains 263e5e9602943cfcb28c4d4492375a0e103c1d46c6f641ffab4da6f1f8422b4a. No toolkit edits, deletion or publishing.

Counts: Code13,413; Data2,814; Image8,192. Header16 data. Physical 8KiB PRG bank0 [$0010,$2010): code7,131/data1,054/unknown7. Bank1 [$2010,$4010): code6,282/data1,744/unknown166. CHR [$4010,$6010): image8,192/unknown0. Effective CPU banks [0,1,0,1]; physical offsets include header. Structural annotations cover all 24,419 classified bytes, with Static provenance and concise role/evidence; code has explicit CPU views. Labels/source editorial review is next phase, not certified complete here.

Evidence: static-all.json originally includes 6,592 candidates, 13,423 bytes, no conflicting starts. code-review.json preserves exact decoded paths. Accepted reset C41E/NMI C4A9 graph consists of 6,586 instruction starts, 13,413 bytes, seven intervals. Removed ten-byte IRQ-root extension at physical4000..4009: vector FFF0 enters non-code audio table; plausible decode did not prove routine. Indirect JMP ($0002) physical3186 remains a barrier. Data ranges checked against repeated byte/record patterns and indexed consumers, recorded in investigation.md; generic data used where schemas unresolved, not raw export fallback.

Residual physical half-open ranges and lead IDs:
- R1-L01 [$3426,$349D),119 bytes: coherent helper candidate; recover entry via dispatcher/call contracts.
- R1-L02 [$34B3,$34E2),47 bytes: apparent queue serialization; X push/pop and $0331 writes suggest contract, no accepted caller yet.
- R1-L03 [$0696,$0699),3 bytes and [$16D8,$16DC),4 bytes: small alternative entry candidates; inspect nearby branch/function contracts. Lack of natural caller is not itself disqualifying; establish a static role contract.
- R1-G01: arithmetic round/progression and Exercise terminal-state consumers; snapshots and title mode initialization available.

Runtime: initial button/pressed calls silently did nothing; rejected those route claims. Corrected buttons arrays and delayed initialization confirmed natural active Calculate A/B with signed targets and movement/jump. Durable played-a/b snapshots and images; Exercise menu and entry experiments preserved. Artificial supported call to award routine E0E4 after setting player0 apple count4 confirmed five-apple victory jump; before-win/win snapshots, register/RAM recipe in gameplay.md and win-shortcut.py. Artificial observation is not natural reachability. No conventional bosses/credits assumed for this arithmetic game; ten-problem Exercise summary remains unvisited and RAM/index contract needs research.

Execution separate from classification: played-summary.json exact session aggregate 1,309 unique physical instruction starts, aggregate_dropped0; win-summary.json1,002 in artificial session; not additive. Some coverage JSONs retain only first1000 items, so use exact aggregate counts rather than pretending complete per-address records. Detail capacity0 intentionally discards event details; deterministic routes and same-build snapshots retained locally. No broad compatibility claim.

Toolkit: one confirmed documentation/API-validation issue NES-001 in analysis/toolkit-issues.md; documented button/pressed ignored by NES, corrected array syntax is workaround. No blocker. No toolkit change authorized or made.

Recommended next work: full current-source commentary, then redirect inspect four residual code candidates using static control/queue contracts and optionally observed traces; do not demand runtime fetch when independent code evidence suffices. Exercise completion research should use actual problem initialization/answer consumers and built-in question-mark give-up, not brute-force flags. Data semantics remain partially unknown but code-versus-data classification supported; no need to reopen accepted non-code solely for missing names.

Final Exercise result: exercise-settled.png/snapshot/state show platform-only scene with DK/player but no initialized equation; not a confirmed arithmetic problem visit. Corrected Start pause and attempted right selection plus bounded waits and movement/B; unchanged long input now has reduced prospect. R1-G01 should inspect selector/initialization before continuing ten-problem milestones. No toolkit defect inferred. All evidence retained (~46MiB local round1 directory).
