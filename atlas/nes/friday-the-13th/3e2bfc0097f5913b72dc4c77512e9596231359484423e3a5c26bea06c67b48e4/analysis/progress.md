# Disassembly progress

Current terminal status supersedes the historical terminal-incomplete assessment below: complete under the explicitly authorized one-byte Manual fallback exception. ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown). Independently supported bytes: 65551; Manual generic Data fallback: 1 (physical $0431:$0432, meaning and code-versus-data ambiguity unresolved). Checkpoint pass-003-manual-fallback, full current-source commentary, final review, strict editorial audit and fresh byte-identical verification all pass. No active phase/runtime remains. Final handoff: analysis/final-003-handoff.md; verification: analysis/final-003-verification.json.

Terminal handoff reached after round002 redirect and final editorial acceptance: JUSTIFIED INCOMPLETE; orchestration complete, ROM classification incomplete. No active phase/runtime process. Current checkpoint pass-002 SHA d68c16b3d521af3327b123e0343047da477f81f6deeb485ac3c2b0f3f077325d. ROM classification:100.00% (65551 / 65552 bytes classified; 1 bytes unknown), exact99.99847449353186%. Final maintained source/reading, rejection review and archive preparation: analysis/final-handoff.md. All following phase entries are preserved history.

ROM classification: 83.38% (54654 / 65552 bytes classified; 10898 bytes unknown).

Formula: 100 * C / T; T=65,552 entire physical file bytes including header, C=54,654 unique evidence-backed non-Unknown bytes, U=T-C=10,898. Unknown gaps/raw export fallback excluded. Internal state analysis/state.json; exact unknown complement analysis/disassembly-001/unknown-ranges.json (74 ranges). Classification summary analysis/disassembly-001/classification-summary.json.

| Physical bank | Code | Data (incl. text) | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG0 | 6176 | 108 | 1908 |
| PRG1 | 5306 | 212 | 2674 |
| PRG2 | 3528 | 6 | 4658 |
| PRG3 | 5007 | 1527 | 1658 |
| CHR0 | 0 | 8192 | 0 |
| CHR1 | 0 | 8192 | 0 |
| CHR2 | 0 | 8192 | 0 |
| CHR3 | 0 | 8192 | 0 |

Kinds: Code 20,017; Data 34,601; Text 36. No explicit Unknown regions; gaps remain unknown. All 9,471 classified regions have structural evidence, all 9,456 code instructions have explicit fixed CNROM execution views [0,1,2,3]. Annotation coverage100% of classified regions by evidence/view contract; 12 labels and 0 behavior comments means substantial full-current-source readability work remains for commentary. Generated source generated/pass-001/game.asm is 56,870 lines including metadata/bytes; no editorial completion claim.

Verification: baseline once (analysis/baseline-verification.json); fresh pass-001 valid portable map and byte-identical ca65 rebuild (analysis/pass-001-verification.json). Map maps/pass-001.json SHA256 81ec45fabe36b0c07a663b6262ff6f2fe5d9d7aa7c5ba8d6feb316cff902de84; identical current export. ROM SHA256 3e2bfc0097f5913b72dc4c77512e9596231359484423e3a5c26bea06c67b48e4 unchanged. Configured toolkit /root/romatlas/target/release/romatlas unchanged, repository244155fbf146aa62ddb58f23b7b5c16893aa7ca7. Internal map validation analysis/disassembly-001/validate-world-batch.json passed. Nothing archived/published/deleted, toolkit not edited.

Evidence batches: validated vectors; startup literal scheduler $8CF0; bounded sound and player-state dispatch contracts; normal title/map/cabin and artificial day3-world fetch roots plus inspected static closure. Rejected sound-pointer fallthrough and inline JSR pointer fallthrough corrected with data barriers before final state. Static provenance does not imply natural reachability. Data consumer/pattern inspection recorded in investigation.md and map evidence; generic CHR data includes graphics and uploaded tables.

Gameplay: title/copyright/map, counselor/cabin briefing and coherent day3 outdoor movement/jump/attack visited. Day2/day3 transition initialized artificially via $8E18/$0522 source contract. Representative lake/forest/cave source-record shortcuts attempted with exact payload/pointer patches but corrupt rendering prevents full-visit claims. Ending shortcut attempts also corrupt/timed out. Specific missing render/transition prerequisites deferred; no unchanged retry. Exact scenarios/routes/snapshots analysis/scenarios.json, research analysis/gameplay.md, durable recipes analysis/disassembly-001/recipes/. Successful anchor day3-world.snapshot.json and day3-world.png.

Execution separate: union of saved accepted scenario coverage gives at least 4,841 unique physical opcode starts /9,936 decoded instruction bytes; artificial day3 advancement explicitly distinguished. Some earlier pages were bounded; no full execution coverage claim. Corrupt forced area/ending scenarios excluded from classification roots. capacity0 instruction aggregate capture, no aggregate drops reported in accepted world summary; detail dropped by design.

Lead outcomes: D001-VECTORS/SCHEDULER/SOUND/PLAYER-DISPATCH/WORLD/INLINE/DATA verified supported slices; D001-INPUT rejected old signature and corrected; D001-AREAS/ENDING attempted partial and deferred for prerequisites. New redirect questions and exact ranges in analysis/leads.json. Remaining obvious code-shaped gaps and actor-dispatch families require research; no terminal exhaustion conclusion.

Toolkit report analysis/toolkit-issues.md: 2 confirmed documentation/API-schema bugs (input buttons signature, max_instructions budget field), 0 suspected bugs,0 missing features, no blockers; bounded workarounds used. Artificial PPU-copy/render corruption is not established as toolkit defect. Storage at handoff ~25GiB free; scratch<200KiB; cited evidence/snapshots preserved locally.

## Commentary checkpoint 001-A

Current phase commentary, incomplete. Prepared frozen commentary baseline and reviewed semantic prefix CPU $8000-$8FAA; next frontier CPU $8FAB / physical $000FBB. Full current-source scope remains active. Added routine/branch explanations and symbols; coherent batch rebuilt byte-identically with unchanged input. Detailed frontier and remaining editorial work: commentary/progress.md. No redirect, archive, publication or toolkit change.

## Commentary checkpoint 001-B

Same active commentary phase. Semantic code frontier advanced through CPU $9B17; next code CPU $A7F3 / physical $002803, with intervening data/unknown boundary notes pending. Bidirectional scrolling, parallax, staged tile/attribute/collision decoding and uploaded location records explained. Fresh byte-identical source verification passed. commentary/progress.md records exact remaining scope.

## Commentary checkpoint 001-C

Same active commentary phase. Reviewed code through CPU $BB30; exact next code frontier $BB83 / physical $003B93, with later classified code through the sound engine still pending. Added actor/animation/player/event mechanics and scene-transition contracts, all raw/data boundary notes, consistent RAM/hardware/branch symbols. Source rebuilt byte-identically and reading-after refreshed (source hash 5e19dddf55c73d9de91b3d777e72362c141d54af01f991f8ed641dacdd4a7a62). Review scaffold/unit reconciliation and remaining source are still active work; no successful phase handoff.

## Commentary checkpoint 001-D

Current phase remains commentary, incomplete. Code semantic edit frontier CPU $E0D2 / physical $0060E2. Item/NPC spawn/motion/dispatch, collision/damage, map return and counselor selection now explained. Verified byte-identical source hash c14cbebf8ff86ff86fdaddf3e8bddac3e7028acc83adda73b7016620baf703fe. Later map/resource/room/item/audio code remains to edit; review inventory reconciliation and final verification/reading copy remain. Structural map/state unchanged.

## Commentary checkpoint 001-E

Full current-source semantic sweep complete; commentary remains active for reconciliation and handoff checks. No unvisited classified source range remains. Source has startup through audio behavior explanations and symbols; local data/unknown notes preserve classification. Remaining exact work: unit/scaffold coverage and source-location checks, map/state/frozen identity checks, compact corrections/uncertainties, final verification/read refresh and full-scope assessment. Latest verify byte-identical, source hash 200452c54d0331b18ace010d9d2cee0b1a08017bae6f8df9062e4588087620f3. No redirect phase started.

## Commentary final checkpoint 001-F

Full current-source readability complete after complete physical-order review, source naming/explanation and focused consistency refinement; no deferred source range. Structural classification remains 83.38% with 10,898 unknown bytes. All 20,017 Code bytes covered by code units; all 9,545 scaffold records and 480 units reviewed with validated final source locations. Source SHA791e2f72240435d12bca59c3bbc502acf6d10251c477d6cf477a7c65bdaaa930 rebuilt byte-identically; reading-after refreshed. Final matching scope/hashes: analysis/commentary-001/scope-check.json. Frozen map and state match current files, ROM unchanged. Details: commentary/scope-assessment.md and analysis/commentary-001-handoff.md. Final editorial audit pending separately. Two existing toolkit documentation/API-schema findings remain nonblocking; no toolkit changes, archive/publication, redirect experiments or live sessions. Coordinator handoff ready.

## Redirect round 001 in progress
Input commentary-001 handoff accepted; frozen pass-001 map SHA81ec45fabe36b0c07a663b6262ff6f2fe5d9d7aa7c5ba8d6feb316cff902de84, 54,654/65,552 classified, 10,898 unknown in74 ranges. Research only in analysis/redirect/round001/. Current frontier: bounded bank-aware decode of unknown complement, actor inline contract expansion and safe scene transition investigation. No map/source/state changes authorized in this phase. First decode request at physical$1B28 exceeded response size; reducing decode pages, not changing toolkit.

Redirect durable checkpoint: analysis/redirect/round001/results.md records actor graph885 instructions/1,999 unknown candidate code bytes +62 inline Data bytes, with actor-graph.json and actor-listing.txt reproducible evidence. Active frontier is full B986 safe alternate scene experiment; changed method and stop conditions in progression-plan.md. Independent residual-data consumers remain actionable, so redirect continues.

Redirect runtime breakthrough: analysis/redirect/round001/fresh_nmi.py clearsFrameReady afterPushAndDisableRendering atB991; all3 scene-resource uploads exact; coherent lake/forest captures inspected, cave active bounded experiment(exec6043). See attemptresults.md for decisivePPUMASK trace. Sound-rest warning corrected by actualLDX flag overwrite; rest-sign-review.md. Independent initializer/code graph adds274candidateCode bytes, so totalnewcode2,273plus62inlineData pendingreview. No map/source/state mutation.

## Redirect round001 complete — combined proposal ready
Research directory analysis/redirect/round001/; results.md records all outcomes. Current accepted classification remains54,654/65,552 (83.38%),10,898unknown in74ranges. Research proposes2,273StaticCode +8,624StaticData =10,897bytes; acceptednewbytes0. Exact frozen-map complement verified in unknown-ledger.json; projected residual onlyphysical0431 length1 if independent disassembly accepts entire batch. code/data-proposals.json and static-contracts.md/data-inspection.md supply exact boundaries/contracts. No map/source/state changes.

Fresh-NMI contract verified by actualPPUMASK0 and exactCHRuploads; coherent lake/canoe, forest, cave, Jason encounter, room24 three-actor boss, full ending and Start restart inspected/exercised. scenarios/leads preserve failed timing and XDF entry outcomes plus successful recipes. All runtime servers finished; no active handles. Sound-rest source correction required nextcommentary: F874LDX overwritesN, so BPL tests nonnegative registeroffset, not control sign. One-byte rejection localized in single-byte-review.md/evidence.json, not global exhaustion. Ready for independent disassembly, then complete current-source commentary and redirect; final editorial/archive acceptance stillpending.

## Disassembly pass 002 complete — incomplete ROM

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Exact unrounded percentage: 99.99847449353186%. Remaining physical $0431:$0432, CPU $8421, fixed PRG [0,1,2,3], byte $60. Rounding does not establish completion. Independent review accepted 2,273 Static Code bytes and 8,624 Static Data bytes (10,897 unique new bytes), retaining all previous classifications. See disassembly-002/review.md and independent-decode-check.json: every proposed instruction decoded again, every direct successor joined a supported instruction start, inline dispatch tables remained barriers, and exact physical complement/disjointness passed. Whole data families reviewed against consumers and patterns; semantic extent caveats retained.

| Bank | Code | Data | Text | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 0 | 0 |
| PRG0 | 6293 | 1862 | 36 | 1 |
| PRG1 | 5332 | 2860 | 0 | 0 |
| PRG2 | 5658 | 2534 | 0 | 0 |
| PRG3 | 5007 | 3185 | 0 | 0 |
| CHR0 | 0 | 8192 | 0 | 0 |
| CHR1 | 0 | 8192 | 0 | 0 |
| CHR2 | 0 | 8192 | 0 | 0 |
| CHR3 | 0 | 8192 | 0 | 0 |

Totals: Code 22290, Data 43225, Text 36; 10570/10570 regions have structural evidence; 10472/10472 Code regions have explicit execution views. Structural annotations are complete for all classified bytes; semantic commentary scope has changed and remains next. Previous accepted Observed provenance remains 4,841 opcode starts / 9,936 bytes; all newly accepted code uses Static provenance. Redirect saved artificial ending/boss fetches support the mechanical contracts without establishing natural gameplay reachability. Existing representative lake/canoe, forest, cave, Jason, room24 boss, ending and restart routes reused; no unchanged replay.

Consumed lead IDs D001-ACTOR-INLINE, D001-RESIDUAL-DATA, R001-STATIC-UTILITIES are verified; historical records retained. Produced D002-8421-RESIDUAL deferred to redirect after commentary. Localized one-byte ambiguity reviewed against primary neighborhood/reference evidence; no useful further easy-gain scenario identified. This is an ordinary phase handoff, not terminal exhaustion.

Internal map validation and stock map validation passed; maps/current.json, analysis/state.json and maps/pass-002.json share SHA d68c16b3d521af3327b123e0343047da477f81f6deeb485ac3c2b0f3f077325d. generated/pass-002 reassembled byte-identically: analysis/pass-002-verification.json. ROM SHA unchanged. Entire commentary/source/game.asm and commentary history preserved, source SHA 791e2f72240435d12bca59c3bbc502acf6d10251c477d6cf477a7c65bdaaa930; carry this source forward rather than overwrite the sole copy. Next complete entire changed-map current-source commentary and correct rest flags (F874 LDX overwrites N/Z before F879 BPL, keep F87B command-pointer Data), then redirect.

Toolkit findings: two existing confirmed documentation/schema issues, no new issues and no blockers; analysis/toolkit-issues.md preserved. No toolkit edits, archive/publication, deletion or ROM mutation. Disk ~25GiB free, scratch172KiB; cited evidence retained. No live runtime/server process remains.

## Commentary round 002 — coherent review batch

Changed-map prepare followed preservation of the entire prior commentary at analysis/round-002/commentary-001 (old source SHA791e2f72240435d12bca59c3bbc502acf6d10251c477a7c65bdaaa930). Current frozen map/state is d68c16b3d521af3327b123e0343047da477f81f6deeb485ac3c2b0f3f077325d. Exact physical-range carry preserved 9,471 classified records; new source prose/names cover 74 code units,166 entry/control explanations and83 data blocks. Fresh byte-identical verification passes. Source readability is still in progress pending complete scaffold/unit reconciliation, boundary/branch review and uncertainty refresh; resume this same commentary phase, not redirect. See commentary/progress.md and analysis/commentary-002/.

## Commentary round 002 — complete current-source gate

All resulting current-source readability is complete, with no deferred range. Final source SHA da3f93c1d1a019f388b76727fb8f2931ab464e0954b461552bd00d701eafc3e6 passes fresh byte-identical verification and reading-after is refreshed. Review reconciles10,571 scaffold records/637 units and22,290 Code bytes with zero coverage/reference gaps. Preserve/reuse the entire prior commentary under analysis/round-002/commentary-001. See commentary/scope-assessment.md, analysis/commentary-002/scope-check.json and analysis/commentary-002-handoff.md. New-source review found CEDE:CEEE uses unchanged A after INC memory (index0..7, correcting historical index-eight premise), alongside the required F874 flag correction; classification unchanged. Final editorial audit remains pending; classification still has one Unknown byte at physical0431/CPU8421. No new toolkit issues; TK-001/TK-002 remain nonblocking.

## Redirect round002 active
Current-source commentary-002 gate met. Research frontier analysis/redirect/round002/frontier.md: localized residual and alternate fabricated-return/indirect consumers; map/state/source preserved. Input65551/65552 classified,1unknown.

## Redirect round002 review complete — incomplete recommendation
Primary-evidence rejection review and adjusted-RTS-return alternative recorded in analysis/redirect/round002/rejection-review.md, check.json and indirect-consumers.txt. Exact complement remains physical0431:0432/CPU8421 byte60;65551/65552 classified, proposed0/accepted0. No useful discriminating revised method identified after existing indirect consumers and adjusted8420 encodings inspected. Code-vs-data ambiguity persists; no universal natural-caller requirement imposed. Updated leads/pass history; no ready lead. Coordinator must inspect before terminal acceptance. Current-source readability complete; final editorial remains pending. Handoff analysis/redirect-002-handoff.md. ROM/map/state/source/configured binary unchanged, no runtime started. Two existing nonblocking toolkit documentation/API issues; none new. No archive/publication/deletion.

## Final editorial acceptance — terminal incomplete

Final targeted editorial assessment passed using valid prior whole-source review. No assembly edits; corrected final review nesting/source-root paths only, preserving pre-acceptance review and all earlier commentary. Toolkit commentary audit completed exit0:10571 reviewed scaffold records,10570 membership references to637 canonical units, byte-identical rebuild and refreshed reading copy. Exact physical-reference/coverage check passes. Source da3f93c1d1a019f388b76727fb8f2931ab464e0954b461552bd00d701eafc3e6; reading aae64b8aca4f34e3eaef82c9c1b2045132fec63e9b8ae15d0d4f488b4c5f7118. Map/state/ROM unchanged. OneUnknown physical0431 remains; classification incomplete. See commentary/editorial-audit.md, commentary/audit.json, analysis/final-editorial/check.json and final-editorial-handoff.md. No archive/publication/deletion/new redirect/toolkit edits. Coordinator's document selection and final requirement audit remain separate.

## Coordinator terminal acceptance

Both rounds and final editorial gates passed; terminal incomplete reasoning accepted after primary-evidence review. No ready leads remain. Archive document selections and requirement verification prepared without archive execution or cleanup. See analysis/final-handoff.md, completion-audit.md, final-verification.json and ../archive-options.json. Source readability/editorial acceptance does not classify the final unknown byte.

## Disassembly pass 003 — explicit Manual fallback exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This is full map coverage under the user's explicit <=10-byte exception: 65,551 bytes retain prior independently supported classifications, and 1 byte is user-directed Manual generic Data. It is not a claim that new Static/Observed evidence resolved that byte's role. Before mutation, the exact entire internal-map complement was verified as physical $0431:$0432 (offset1073 length1), CPU $8421, fixed PRG [0,1,2,3], byte $60; threshold passed. Prior code-versus-data ambiguity (standalone RTS versus literal data) and unknown meaning remain explicit. Reused bounded inspection/rejection evidence at analysis/redirect/round002/rejection-review.md; no renewed research or gameplay replay.

Supported map.annotate added only that one-byte Data region with Manual provenance and uncertainty/evidence notes. Prior state preserved at analysis/disassembly-003/state-before.json. Input checkpoint pass-002; output pass-003-manual-fallback. Internal and stock portable-map validation passed; state/current/checkpoint map SHA a38f1d5c5c35f389d9d38524859bae97579a939bc28e214a94485a060b9ef143. Fresh generated/pass-003-manual-fallback rebuild is byte-identical: analysis/pass-003-manual-fallback-verification.json. ROM SHA remains 3e2bfc0097f5913b72dc4c77512e9596231359484423e3a5c26bea06c67b48e4.

Per-bank classified/unknown: Header16/0; PRG0 8192/0 (Code6293, Data1863, Text36); PRG1 8192/0 (Code5332, Data2860); PRG2 8192/0 (Code5658, Data2534); PRG3 8192/0 (Code5007, Data3185); CHR0..3 each8192/0 Data. Totals Code22290, Data43226, Text36. Machine-readable counts and exact pre/post complement: analysis/disassembly-003/classification-summary.json, precheck.json and postcheck.json.

Lead D002-8421-RESIDUAL is administratively covered by the explicit user fallback, not independently verified or evidentially disproved; historical rejection remains valid. No new lead. Prior source/commentary and final-verification artifacts preserved. Next is the coordinator's requested commentary/final acceptance handling; no commentary phase performed here. Two existing nonblocking toolkit documentation/schema findings remain; no new toolkit issue. No toolkit/ROM edits, archive, publication or deletion. Server closed. Disk ~25GiB free; scratch172KiB.

## Coordinator final acceptance — explicit Manual exception

Sequential workers completed disassembly003, commentary003, then final editorial acceptance. The exact pre-complement was only offset1073 length1. Supported map.annotate saved Manual Data with explicit authorization and prior unresolved RTS-versus-literal ambiguity; all prior classifications unchanged. ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown), including65551 independently supported bytes plus1 Manual fallback. No claim of evidence-backed non-code for that byte. See manual-fallback-record.md.

Final strict audit passes10571 reviewed regions/10570 unit references;637 canonical units cover all22290 Code bytes. Independent physical references, full partition, pending counts and code coverage checks pass. Fresh source rebuild byte-identical; reading refreshed. Current state/current/checkpoint map SHA a38f1d5c5c35f389d9d38524859bae97579a939bc28e214a94485a060b9ef143; original ROM unchanged and configured binary matches prior final. Final-003 verification passes with35 additional Markdown documents,6 frozen duplicate instruction omissions,0 unaccounted Markdown. archive-options.json includes manual-fallback-record.md and all current/historical conclusions and handoffs. No archive, deletion, publication or toolkit edits; no remaining blocker. Full requirements: completion-003-audit.md.
