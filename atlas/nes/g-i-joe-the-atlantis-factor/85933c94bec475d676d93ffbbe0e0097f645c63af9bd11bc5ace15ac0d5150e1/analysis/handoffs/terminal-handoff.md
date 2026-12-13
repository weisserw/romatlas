# Terminal handoff — orchestration complete, ROM classification incomplete

The coordinator workflow reached its documented justified terminal-incomplete handoff on pass-004 after four sequential disassembly/commentary/redirect rounds, resumable same-phase commentary continuations, primary-backed rejection review and targeted final editorial acceptance. No blocked or interrupted work is being called terminal success. No ready lead remains. Reopen only for new evidence, a concrete corrected inference/method or explicit reassessment; preserve the current checkpoint and prior research.

ROM classification: **99.99% (393206 / 393232 bytes classified; 26 bytes unknown).** Exact percentage99.99338812711072%; fifteen residual physical intervals below. Structural totals:54498Code,84728Data,16Text,253964Image,26Unknown plus classified16-byte header included in Data. Classification is incomplete; workflow termination does not declare whole-ROM completion, natural game completion or hardware compatibility.

## Current local deliverables and verification

Current supported NES map maps/current.json and analysis/state.json equal maps/pass-004.json, commentary/baseline.json and commentary/phase1-state.json: SHA9a20b45f106b0b35eeb33378fb500bdd45ca155744f988d79c6925bf150509cc. Original input/game.nes unchanged SHA85933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1. Configured toolkit binary remains /root/romatlas/target/release/romatlas; no toolkit modifications authorized or performed.

Readable source commentary/source/game.asm and expanded commentary/reading-after.asm are current. SourceSHAea15cd7382a00ce05b2de4f84f64a73205e7e439f458f76260597c64f4e023c1. Full current-source readability and targeted final editorial acceptance cover3743reviewed regions and1041distinct meaningful units, with4061inventory associations and zero uncovered Code fragments. Reused valid prior review; final metadata fixes normalize source-relative locations and associate existing covering routines without inventing unit semantics. Prior source/reviews/uncertainties preserved locally. Unknown meanings have mechanical descriptions and explicit limits.

Fresh configured pass004 rebuild and final commentary audit are byte-identical. Evidence: analysis/pass-004-verification.json, analysis/round-004/map-validation.json, commentary/audit.json, commentary/verification.json and analysis/current-audit.json. The coordinator independently checked15completion conditions including physical occupancy, annotations/evidence presence, map/baseline identities, review/coverage/location scope, current reading content and cited gameplay artifacts. Mechanical audit supports the concrete judgment in commentary/editorial-audit.md and analysis/handoffs/final-editorial-acceptance.md; it is not a substitute for that judgment.

## Stopping rationale and residuals

Decisive rejection review: analysis/redirect/r004-residual-01/rejection-review.md; coordinator assessment: analysis/handoffs/coordinator-terminal-review.md. Thirteen isolated RTS-valued bytes have no distinguishing structural contract; BD99 duplicates an instruction suffix without establishing code/data; FFF0 is heterogeneous between independently bounded ASCII/vectors without a supported role. Counterexamples and reference negatives remain localized. No universal caller or natural selector prerequisite was imposed. The corrected C928 direct indexed consumer was reopened, independently accepted and commented in round004; that obsolete rejection was not inherited. New indexed-consumer checks found operand misalignments rather than real accesses. No useful revised test survives current review; retain uncertainty rather than speculative classification.

All offsets include the iNES header. End offsets exclusive; CPU aliases require their bank context from the linked ledger.

|Physical interval|8KiB PRG bank|CPU start|Unknown bytes|
|---|---:|---|---:|
|59200..59201|7|$8730|1|
|66047..66048|8|$A1EF|1|
|66420..66421|8|$A364|1|
|71018..71019|8|$B55A|1|
|71457..71458|8|$B711|1|
|71643..71644|8|$B7CB|1|
|78136..78137|9|$B128|1|
|78277..78278|9|$B1B5|1|
|78341..78342|9|$B1F5|1|
|78788..78789|9|$B3B4|1|
|102431..102432|12|$900F|1|
|113816..113817|13|$BC88|1|
|114089..114092|13|$BD99|3|
|126224..126225|15|$ED00|1|
|131072..131082|15|$FFF0|10|

Broad best-effort gameplay evidence in analysis/scenarios.json and analysis/gameplay.md covers normal startup/Route01 and initialized artificial Route16,AreaF,Cobra/projectiles,ending/CAST. Exact patches/routes/captures are retained; natural final defeat is unclaimed. No obvious supported unvisited milestone warrants unchanged replay. Historical leads/outcomes remain in analysis/leads.json and all round/attempt handoffs.

## Archive preparation and limits

Inspected /root/romatlas/scripts/archive.py document-selection contract. archive-options.json explicitly selects additional final analysis/commentary Markdown and identifies duplicate instruction scaffolds for omission. analysis/archive-document-selection.json accounts for every current discovered Markdown path according to that exact contract. Final conclusions, rejection reviews, progress and historical handoffs remain selected; no final result was omitted to satisfy selection. Omission is a future selection instruction, not file deletion. Built-in/exempt toolkit handling remains as documented in analysis/handoffs/coordinator-archive-contract.md.

All ROM-backed source/assets/state/traces remain local. No archive execution, cleanup/deletion, publication or commercial download occurred. One known nonblocking missing feature NES-UPLOAD-001 remains in analysis/toolkit-issues.md, with supported Data-container workaround; zero confirmed/suspected bugs. Only the platform-supported ROM-free portable mapping is eligible as a sharing deliverable; no sharing is performed here.
