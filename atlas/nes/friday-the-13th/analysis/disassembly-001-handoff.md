# Round 001 disassembly handoff

Scope: exactly one initial easy-gain pass. State saved; no live sessions. Overall incomplete, next phase commentary, then redirect. Do not rerun baseline or repeat failed forced-state scenarios unchanged.

ROM classification: 83.38% (54654 / 65552 bytes classified; 10898 bytes unknown).

C/T counts unique structural bytes over entire physical ROM; U=T-C. Full per-bank counts, annotation/execution distinction and verification in analysis/progress.md; machine summary analysis/disassembly-001/classification-summary.json. 74 unknown ranges in unknown-ranges.json. 20,017 Code +34,601 Data +36 Text. All 9,471 regions have evidence; all 9,456 code instructions have views. 12 labels/0 comments leaves full current-source readability backlog.

Checkpoint: maps/pass-001.json (SHA256 81ec45fabe36b0c07a663b6262ff6f2fe5d9d7aa7c5ba8d6feb316cff902de84), generated/pass-001/game.asm, analysis/pass-001-verification.json: valid and byte_identical=true. Baseline preserved. ROM hash unchanged. analysis/state.json and maps/current.json final saved. Toolkit unchanged; 2 confirmed schema/documentation findings, no blockers: analysis/toolkit-issues.md.

Supported work: vector/static scheduler graph; sound dispatch16 pointers; player dispatch17 coherent handler contracts; accepted title/map/cabin/day3-world opcode roots and static closure; consumer/pattern data blocks including entire non-CPU CHR backing. Invalid sound-tail and inline-data continuation hypotheses corrected before final map. Inline $D8EB pops JSR return; $CB7D-$CB82 Data barrier. Listings, decode evidence and compact investigation ledger provide boundaries/contracts. See investigation.md.

Gameplay: verified natural title/copyright/map/cabin briefing; artificial day2/3 initializer $8E18 increments $0522 and resets dependent state; day3-world.png demonstrates Mark outside and inputs exercised jump/attack/movement. Successful day3-world.snapshot.json is reusable. Source-derived lake/forest/cave record shortcuts yielded selected trails and partial actors but corrupt render, so attempted only. Ending retries corrupt/timed out, no ending claim. Exact patches and budgets in scenarios.json and durable recipes/. Do not treat corrupt forced execution as accepted roots. At least 4,841 saved accepted opcode starts /9,936 bytes; separate lower-bound execution metric.

Unresolved/deferred: correct render/PPU-safe transition contracts for later areas and ending; remaining actor inline/state dispatch graphs and code-shaped gaps; data subdivisions in large residuals. Concrete lead IDs/methods in analysis/leads.json. Ordinary easy-gain phase stopped after substantial connected static/runtime gains and bounded failed progression shortcuts; redirect should research these prerequisites and remaining opportunities. This is not terminal exhaustion and needs no terminal rejection review yet.

Commentary must cover all current classified source, naming routines/branches/RAM and meaningful behavior rather than paraphrase, preserving structural evidence and byte identity. Readability/editorial completion remains separate from 83.38% structural classification. Preserve all history, no toolkit edits or archive/publication from this handoff.
