# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Pass 001 interim record

Verified baseline (maps/baseline.json, SHA256 0ac3a4070dcc89a705927fa1ba06ece90932c88ea910df8c6b54bf6b5995d78b) and generated/baseline byte-identical to input. US L'Empereur, MMC5. analysis/d1/route.jsonl contains the experiment log. Natural path starts at "150 start20" with port 1 buttons array, reaches final selectable campaign 1806, AI strategy, foreign and army command menus, treasury display and Rest transition. At n3 saved VM frame patch 05C4=5A86 and 05B5=1486 (bytes) takes bank 16 alternate $865A scenario-end branch through $9122, animated city sunrise seen. Earlier runs before "90 start 50 @real" used singular button parameters, which are ignored and should be read as neutral throughout. Boot, accept, turn and artificial late traces in analysis/d1/*.gz. Candidate work in analysis/d1/plan.py, native.py, tail.py and extra.py. Still reviewing small residuals prior to annotation and checkpoint. No incoming leads.

## Pass 001 — structural pass complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

41,866 code and 351,366 data bytes. [Physical bank accounting](d1/counts.md) from the internal map, all 3323 regions have structural evidence. No unknown complement. 3934 bytes labeled Observed. Trace union 2083 natural physical instruction starts and one additional artificial start. Some fetched instructions remain in larger Static routines. No incoming leads. See [investigation](investigation.md) for VM and native contracts, [scenarios](scenarios.json) for setup, late campaign, commands, Rest, AI transitions, artificial ending branch and limitations. [Toolkit issues](toolkit-issues.md) has one missing input-validation feature, NES-001, worked around. No blockers.

map.validate passed. analysis/state.json and maps/current.json matched [pass-001](../maps/pass-001.json) SHA-256 7b7fdb29d6cce2fa008e66c0f8849229510aa85f02898d3a75bbebb036660608. [Verification](pass-001-verification.json) confirms generated/pass-001 reassembled byte-identically to 89fbeb3e9720bf5b48e07271a601d195e089f82cadf866472f7e749ce1379223. Handoff to full current-source commentary. Prioritize the VM/native bridges, frame entry labels, bank 27 sound, bank 31 service dispatch and software-stack variables. Editorial and semantic review remain pending. No independent review or compatibility claim.

### Round 1 coordinator
Disassembly baseline → pass-001 verified. No lead IDs consumed or produced. Starting commentary on pass-001.

### Round 1 commentary handoff

Input and output structural checkpoint pass-001 unchanged. All 3,323 regions, 3,655 unit segments and 393,232 classified bytes reviewed in [source](../commentary/source/game.asm). [Verification](c1/handoff.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [Phase notes](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md) cover handler-index bounds, unresolved lower slots and campaign semantics. No lead IDs consumed or assigned. No deferred ranges. Editorial audit pending final acceptance.

Round 1 commentary completed on unchanged pass-001, no lead IDs. All 3323 regions and 3655 unit segments reviewed, byte-identical verification and refreshed reading copy. See [handoff](../commentary/progress.md) and [questions](../commentary/uncertainties.md). Starting redirect.

### Round 1 redirect and acceptance

Input and output pass-001 unchanged. No incoming lead IDs. R1-indexed produced and verified by combining selector producers with local handler targets. [Plan](redirect/r1/plan.md) and [results](redirect/r1/results.md) confirm 45 handler entries, no conflicting native evidence or ready map changes. Artificial terminal-loop test saved in [scenarios](scenarios.json). Zero unknown. Proceeding to final editorial acceptance and re-verification on pass-001.

## Round 1 terminal handoff — whole-ROM complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Pass-001 remains the final checkpoint. The configured binary validated the internal store and portable map again. Both match the frozen commentary inputs and checkpoint hash above. Independent interval checks found 41,866 native code bytes and 351,366 other bytes including VM streams. All have evidence. [R1-indexed](leads.json) verified, incorporated in final commentary, no remaining ready leads. No rejection review needed because there is no unknown complement.

[Editorial audit](../commentary/editorial-audit.md) and [toolkit audit](../commentary/audit.json) passed. All 3,323 regions and 3,670 final unit segments have source references, reviewed summaries and exact physical coverage. The [source](../commentary/source/game.asm) SHA-256 is 4aa41e58d0d9359b461394047517205e5ba2110a4b91d02c666999db00190828. [Verification](../commentary/verification.json) confirms a byte-identical rebuild and the [reading copy](../commentary/reading-after.asm) is current.

Execution was sampled. The final copyright loop was reached artificially. Natural victory, full credits, dedicated combat and some field meanings remain unverified. See [limits](../commentary/uncertainties.md) and [routes](scenarios.json). NES-001 remains a nonblocking input validation limitation with a tested workaround in [toolkit issues](toolkit-issues.md). Disk check found 22 GiB available. [Archive options](../archive-options.json) select the bank accounting and R1 plan and results in addition to the standard records. No disposable Markdown identified. No archive, cleanup or publication performed.
