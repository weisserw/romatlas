# Round 001 disassembly handoff

Round=1; phase=disassembly; pass finished **incomplete**. One substantial disassembly pass performed; this is not terminal exhaustion. No publishing, archive, deletion, toolkit edits, or ROM edits performed.

ROM classification: 45.88% (60138 / 131088 bytes classified; 70950 bytes unknown).

Counts derive from saved internal [state](../state.json), not raw export fallback. 9174 code bytes; 50964 data bytes. All 363 classified regions have evidence (363/363); full source readability/editorial review remains for commentary. Header contributes16 Data bytes outside the PRG table. [Exact counts](../round-001/classification-report.json); [exact unknown complement](../round-001/unknown-complement.json).

| Physical 8 KiB bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 1840 | 136 | 6216 |
| 7 | 372 | 661 | 7159 |
| 8 | 21 | 0 | 8171 |
| 9 | 855 | 120 | 7217 |
| 10 | 434 | 381 | 7377 |
| 11 | 661 | 178 | 7353 |
| 12 | 2046 | 0 | 6146 |
| 13 | 396 | 155 | 7641 |
| 14 | 1908 | 46 | 6238 |
| 15 | 641 | 119 | 7432 |


## Findings and scope

Validated iNES header, vectors, mapper2 contexts and configured release binary. Baseline rebuilt byte-identically. Six complete 8KiB pattern banks classified from continuous coherent 2bpp sprites/fonts/backgrounds, exact endpoints and CHR-RAM upload consumer. Startup, interrupt/controller/PPU/sound code, bank trampolines, menus/passwords, sprite composition, combat initialization and progression paths classified with explicit physical views. Supported sound/control data, inline dispatch words, progression records and bounded uniform generic Data slices also classified. Structural evidence and reachability remain separate.

Gameplay: English Flying Dragon title and mode selection; initial story; natural BAAA password; World Tournament bracket; actual combat and visible first defeat via timer/HP shortcuts; distinct later opponent at stage14. Durable five-iteration late progression; ending/credits and side-scrolling journey remain unvisited. Stage-only patch rejected; graph-informed patch and source-supported Select skip reached coherent dialogue then graph17 transition, providing redirect frontier. [Recipes/checklist](../scenarios.json), [research](../gameplay.md), [rejection/continuation review](../round-001/rejection-review.md), [late log](../round-001/late-progress-log.json).

Durably retained observed subset: 3772 distinct ROM instruction starts / 4390 effective contexts across saved context files. This is execution evidence, not classification percentage or total game coverage. Startup session separately reported949 unique starts before its termination. Trace capacity0 intentionally retained aggregates rather than detail; aggregate_dropped=0 in saved summaries; bounded timeout partial state was retained. RAM execution at CPU $006D was encountered; no ROM origin inferred.

## Checkpoints and verification

Final [portable ROM-free map](../../maps/current.json), [checkpoint map](../../maps/round-001-final.json), [local generated source](../../generated/round-001-final/game.asm), [verification](../round-001-final-verification.json). Internal validate and independent generation/rebuild succeeded; byte_identical=true. Map SHA256 `ee8a5104b2b5379e7d103c7b35a5f724a489d55614ec37b04d4f43724444bc1c`. Input SHA256 remains `3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2`.

Earlier `round-001-initial` was an empty-map fidelity checkpoint created before queued mutations finished; superseded, preserved and explicitly corrected in progress. `round-001-classified-initial` and `round-001-supported-batch` are actual verified classification checkpoints. Persistent subprocess termination interrupted some late runtime work; self-contained direct configured-binary batches and durable snapshots prevent loss of accepted classifications.

## Remaining/deferred work

[Leads](../leads.json): R1-GRAPH-JOURNEY (stage/graph initializer), R1-STATIC-RETURNS (callee bank/return contracts beyond conservative JSR barriers), R1-AUDIO-DATA (bounded audio streams and handlers), R1-LATE-ENDING (transformation/next-phase conditions). All require investigation, rather than being already verified annotation batches. No incoming leads existed. Stage-only and impossible static fallthrough were rejected within their actual scope; graph-informed correction yielded useful evidence. [Review](../round-001/rejection-review.md) contains exact claims, competing interpretations and concrete next tests. Do not replay title, repeat stage20-only patch, or blindly annotate all static candidates. Current source commentary can proceed across all classified code; structural residuals are70,950 bytes across banks6..15.

No toolkit issues found: 0 confirmed bugs, 0 suspected bugs, 0 missing features, no toolkit blocker. [Persistent report](../toolkit-issues.md). Sandbox transport/subprocess orchestration incidents were not attributed to toolkit defects.
