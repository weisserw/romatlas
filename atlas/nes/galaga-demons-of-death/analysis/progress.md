# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly — in progress

Baseline established with `python3 run.py inspect` and `baseline`; generated/baseline is byte-identical. Mapper 0, 40,976 bytes, SHA-256 matches workspace identity.
Reset C000 (physical 0x4010), NMI C0C8 (0x40d8), IRQ C000 validated. Initial recursive closure inspected; inline JSR C301 dispatcher at 0x6c6e requires a data barrier at 0x6c71..0x6c95. With barrier, 1,144 instructions / 2,237 bytes decoded, no BRK/KIL; reviewed artifact analysis/round1/static-reviewed.json. Annotation underway.
Classified fixed CHR image section and header/vectors; immutable scan establishes non-code FF intervals 0x10..0x3e10 and 0x3e69..0x3f10. Full first PRG bank is uniform FF. No inference from execution absence alone.
Runtime title identifies Galaga, Namco 1981/1985, licensed Bandai/Nintendo. Title captured at analysis/round1/current.ppm.png. Correct NES input API is whole-state `buttons:[...]`; generic protocol `button/pressed` silently produced no input. Replaying with correct API. Trace detail bounded to 2,000 then zero, aggregate_dropped=0. Scenario execution chunks 45 frames with 30-second deadline; larger requests can time out with partial state retained.

Accepted 1,142 static instruction regions / 2,232 code bytes with evidence metadata and explicit [0,1,2,3] views; map.validate passed and state/current map saved. Three overlapping BIT-skip bytes 0x45b0..0x45b3 remain unknown under current region model (NES-MAP-002). Correct Start input at frame 483..485 successfully reached START/ship intro by frame 530, then intro continued to frame 575. Clean snapshots exported; the earlier misleadingly named stage1 snapshot was title-only (frame 436), not gameplay. Broad gameplay and RAM progression tests ongoing.

Natural stage 1 gameplay reached by frame 1645: enemy formations/dives, shots, movement, score 1080 and one life lost observed (analysis/round1/enemies.ppm.png). Trace-enabled representative fight follows at frames 1645..1660. All seven raw JSR C301 sites inspected for inline pointer-record barriers before broader closure from observed roots. Initial verification checkpoint pass-001-initial succeeded byte-identically. The BIT-skip representation restriction is being narrowed: structural Code can use 3-byte BIT as emission owner and document alternate LDA entry, without requiring overlapping regions.

## Round 1 classification checkpoint

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Checkpoint `pass-001`: map.validate passed, maps/pass-001.json hash f8eb372f099bdb7f8fcd53473c72885e966e5cfb9c831d35aa01c7123f2162fa; generated/pass-001 rebuilt byte-identically, ROM SHA-256 unchanged. This completes structural coverage only; commentary/readability and final editorial review remain pending.
Audio static dispatch expansion added 2,211 bytes, with a three-byte lookup barrier at 0x66a8 correcting an infeasible static fallthrough to KIL. Evidence: dispatch-reviewed.json and CaptureTimingValues annotation. Static handlers use supported C301 return-address dispatch contracts, not bare pointer plausibility. All remaining non-code blocks reviewed with consumers, local boundaries and full pattern rows in analysis/round1/data-review.json. Generic data used where schema/meaning remains partial. BIT-skip owners widened by one byte with alternate-entry comments; no residual unknowns.
Artificial finish-wave 0494=00 advanced stage counters and exercised initialized stage 2. Setting 0482/0483=9, 0494=0, lives 0485=9 from clean wave1 then 600 frames reached displayed stage10 badge and active enemy attack/score. Direct patch 0079 before transition was overwritten (no dual-ship claim). Two successive unmodified-counter finish-wave transitions each followed by 360 frames reached CHALLENGING STAGE at frame 2380; old enemy formation persists under this shortcut, so full fidelity of skipped transition is not claimed. All artificial state observations are distinct from natural stage1 reachability. Dual-ship and game-over attempts remain bounded final checks.

### Final round 1 accounting and handoff

| Physical section | Code | Non-code | Unknown |
| --- | ---: | ---: | ---: |
| Header | 0 | 16 | 0 |
| PRG 8 KiB bank 0 | 0 | 8192 | 0 |
| PRG 8 KiB bank 1 | 89 | 8103 | 0 |
| PRG 8 KiB bank 2 | 8072 | 120 | 0 |
| PRG 8 KiB bank 3 | 3096 | 5096 | 0 |
| CHR 8 KiB bank 0 | 0 | 8192 | 0 |
| Total | 11257 | 29719 | 0 |

1,680 regions, all classified bytes have evidence annotations; 23 named regions. Natural fetch-context roots retained through frame1660: 2,262. Final mixed natural/artificial trace: 4,237 unique physical instruction starts, 4,691 edges, aggregate_dropped=0; retained event detail=0 and detail drops expected by configured zero capacity. These are execution metrics, not classification percentages. See round1/metrics.json, natural-contexts.json and final-trace.json.

Dual-ship patch at 0079 after challenge setup did not show a completed dual ship in 15 traced frames; deferred pending a supported capture-state contract. Game-over attempt set 0485/0487=0 from clean wave1, released all buttons, ran 600 frames; ship survived and no game-over screen was claimed. All milestones and exact patch routes recorded in scenarios.json. Source stage wrap FF→FC is documented; a separate ending remains unestablished. No further gameplay required to decide any current structural byte.

Full single disassembly pass complete; whole task still pending full current-source commentary and final editorial review. Fresh saved analysis/state.json and maps/current.json validated. Checkpoint pass-001 remains exact and authoritative; subsequent writes changed only notes/scenarios. Server stopped cleanly (exit 0); no live analysis process retained. Disk at last review: 25 GiB free; analysis/round1 ~38 MiB before final selected captures. No files deleted.

Toolkit summary: one confirmed docs/API bug NES-DOC-001, one nonblocking missing editorial feature NES-MAP-002 (narrowed correction appended); no blockers. See [toolkit-issues.md](toolkit-issues.md). Handoff: [round1/handoff.md](round1/handoff.md).

## Round 1 commentary — in progress

Prepared commentary from pass-001/current map f8eb372f099bdb7f8fcd53473c72885e966e5cfb9c831d35aa01c7123f2162fa; frozen before source and preparation rebuild are byte-identical. Full initial mechanical source read completed through CPU F7B3, including all classified data boundaries and phase-1 data-review evidence. Authored routine/control names and functional explanations in round1/commentary-names.json and commentary-notes.json; validating precise symbol boundaries against saved decodes before applying the source transform. Shared RAM/hardware/table symbols and branch names are in round1/apply_commentary.py. Output verification and reading-after refresh are pending; phase is incomplete. Remaining work: apply and inspect full-source naming, verify meaningful routine/branch/field coverage, review all scaffold records, fresh byte-identical verification and refreshed reading copy. No toolkit edits or structural map changes.

### Round 1 commentary complete

Completed full current-source readability across all 40,976 physical bytes; 1,680/1,680 scaffold records reviewed and 104 functional groups recorded. All classified code, data boundaries and broad mixed-data consumer origins inspected. Source now contains 757 descriptive routine/control labels plus 13 alternate-entry aliases, shared RAM/hardware/table symbols, entity fields and mechanical explanations with local uncertainty. No readability ranges remain pending. Source fixes include distinct CPU aliases for relocatable data labels and explicit alternate BIT-entry interpretations; final byte-identical rebuilding passes.

Fresh commentary/verification.json confirms byte_identical=true, unchanged ROM SHA-256. Final game.asm hash db35085c86b83c3ddde50624f5528a09428e2bd748dae95635d137d7df8dd43d; symbols.inc e0bea228a729d2c13d3550a3a7610ad78ce8fab1b1f53e1097f6c52c83880a6f. commentary/reading-after.asm refreshed after verification. Frozen baseline, maps/current.json and analysis/state.json preserved. Final editorial/archive acceptance remains pending; no audit or redirect performed by this worker.

Semantic limits and handoff: commentary/uncertainties.md, commentary/progress.md, round1/commentary-handoff.md and round1/commentary-coverage.json. No new structural concern or toolkit issue found; existing two nonblocking toolkit findings unchanged. Disk about 25 GiB free; no deletion, toolkit edit, archive or publication.

### Round 1 redirect complete

Preserved exact pass-001 map/source/ROM and zero-unknown complement. Source/primary-evidence review found no structural correction; researched decimal arithmetic/results display and actual turn-end/dual consumer contracts. New bounded artificial scenarios now show GAME OVER, results25shots9hits36.0%, and two player ships moving/firing with14pixel spacing. Natural capture/release remains unobserved. Persistent scenarios/leads updated with prior records retained. Final editorial audit should incorporate resolved ratio scaling and narrow historical failed-shortcut wording; fresh verification still required. See redirect/r1-source-contract-20261212/{results.md,handoff.md,unknown-ledger.json}. No new toolkit issues found; existing two nonblocking findings unchanged. No toolkit edits, archive, publication, map/source mutation or deletion. Disk~25GiB free, research attempt<1MiB.

### Final editorial acceptance complete

After unchanged-map redirect, corrected percentage interpretation/domain and historical game-over/dual shortcut limitations in current source and uncertainty records. Targeted editorial review checked source purpose/algorithm explanations, contextual field/control naming, CPU/storage aliases, BIT alternate entries, mixed-data consumer notes and source anchors; valid full-source credit retained. commentary/editorial-audit.md records substantive findings/fixes, not only inventory status.

Documented final commentary audit passes: 1,680 regions, 104 distinct functional groups (1,689 references across physical fragments), editorial_audit=true and fresh byte_identical=true. Audit refreshed commentary/reading-after.asm. Final game.asm hash 6147676c37c67ba6776356953a5642fd4bfe8e7531b98e2e2674791b6fe566c9; symbols.inc 71cfbe938baeb3ed7d77891045a4b25c67acce06b0d24f8c70822ccaf94b203f. ROM/map/state match frozen manifest; no structural change. No remaining editorial gate or readability range identified. Handoff: round1/final-acceptance.md. Residual semantic limits stay explicit; whole-goal completion is coordinator-owned. No archive execution, deletion, publication, toolkit edit or new toolkit issue.

### Coordinator terminal handoff

Round 1 complete in required sequential order: disassembly → commentary → redirect → final editorial acceptance. Inputs/outputs and lead outcomes are summarized in terminal-handoff.md. Independent current-store/current-map validation passes; exact partition and evidence coverage verified, zero unknown, final source hashes match fresh successful editorial audit. R1-EDITORIAL is now verified; no ready leads remain. Classification remains 100.00% (40976/40976), independently accepted on current evidence. Final archive preparation selection is ../archive-options.json; no archive or cleanup executed. Machine-readable coordinator evidence: current-audit.json.
