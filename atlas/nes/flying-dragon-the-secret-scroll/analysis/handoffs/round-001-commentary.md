# Round 001 commentary handoff

Round=1; phase=commentary; current-source readability **complete**. Ready for coordinator redirect; whole-ROM classification and final editorial acceptance remain incomplete. No archive/publish/cleanup, ROM edits, toolkit edits or structural changes performed.

Covered all 328 classified code fragments (9,174 bytes), 35 data regions (50,964 bytes) and 278 unknown extents. Read the full original 6,499-line source; supplied routine/branch names, shared RAM/hardware/audio/actor-field symbols, algorithm/record comments and concise data-format notes. All 641 scaffold entries have summaries/source locations, with 344 reviewed routine/structure units. Generic data remains generic; unknown bytes remain unknown with explicit local boundary notes. Remaining current-source readability ranges: **none**. Final `editorial_audit` remains pending; no final audit invoked.

Examples: `SelectPrgBank`/`DispatchAndRestoreBank` explain bank-call arguments/results and bus-conflict-safe writes; `InlineDispatchAndRandom` and `AdvanceRandomState` explain stack dispatch and feedback shift state; `InterpretPpuPacket` describes destination/count/stride/repeat records; `UploadChangedChrPages` explains the cache and four-page transfer; audio notes explain ownership, period/timing/envelope fields; graph and actor-script fragments retain mechanical descriptions when narrative/action meanings are unresolved. CPU aliases are explicitly separate from physical data labels; cross-bank targets without established effective context remain numeric.

Local [source](../../commentary/source/game.asm), [refreshed reading copy](../../commentary/reading-after.asm), [review](../../commentary/review.json), [progress](../../commentary/progress.md), [uncertainties](../../commentary/uncertainties.md). All source/assets remain local.

Fresh final [verification](../round-001-commentary-verification.json): ok=true, byte_identical=true, source SHA256 `b23980afa05c216bf8f54bab9f782160de2098fd16285a7c75e32518d5167469`. Reading copy refreshed after that final verification. Input SHA256 `3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2`. `maps/current.json` remains byte-identical to frozen commentary baseline and round-001-final map: SHA256 `ee8a5104b2b5379e7d103c7b35a5f724a489d55614ec37b04d4f43724444bc1c`; internal state remains byte-identical to phase1-state.json.

An intermediate symbolic table-base edit failed byte verification because generated data labels use physical relocation rather than CPU aliases. Corrected it with explicit bank-3 CPU alias constants and reverified byte-identically; no map or bytes were reclassified. This was a source-edit issue, not a toolkit defect.

Deferred meanings: full graph route/initialization/ending conditions; complete actor command schemas and unnamed numeric fields; per-track and complete sound table domains; per-scene tile assignments; unknown cross-bank callee contracts. These are documented limits, not skipped readability. Continue the existing R1-GRAPH-JOURNEY, R1-STATIC-RETURNS, R1-AUDIO-DATA and R1-LATE-ENDING leads. Classification remains 60,138/131,088, with 70,950 unknown bytes; gameplay journey/ending coverage remains unresolved as in disassembly handoff.

No toolkit issues found: 0 confirmed/suspected bugs or grounded missing features; no blocker. [Persistent report](../toolkit-issues.md).
