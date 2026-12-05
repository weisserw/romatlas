# Round 1 commentary handoff

Phase: commentary complete for the full current classified-source scope; final editorial audit pending. Whole-ROM classification remains incomplete: 153,751/262,160 bytes (58.65%); 108,409 unknown.

Editable local deliverable: commentary/source/game.asm and commentary/source/symbols.inc, with local binary assets. Reading copy: commentary/reading-after.asm. Frozen baseline: commentary/before/, baseline.json and phase1-state.json. Inventory: commentary/review.json (1,100 reviewed entries, 94 meaningful behavior units). Scope/counts: analysis/round1/commentary/coverage.json. Final rebuild: commentary/verification.json, ok=true and byte_identical=true, ROM SHA-256 3434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc.

All 812 code fragments have mechanical input/state/control explanations and effective bank context. Shared operands use consistent symbols; branch/call destinations use physical code identities where classified. Larger routines explain algorithms, including controller edges, scene/status decisions, clock and blood/score arithmetic, actor/object dispatch, collision/event queues, audio sequence markers, fixed-point scroll integration and clipped tile/attribute transfers. All 24 classified non-code regions have format/boundary notes; all 264 unknown spans have explicit unresolved-role notes. No current readability ranges remain deferred. The 718 less-understood continuations retain nearby game-purpose uncertainty; their mechanical explanations are intentionally not a claim of recovered game semantics.

Unresolved questions: commentary/uncertainties.md. Existing redirect avenues R1-001 map/record consumers, R1-002 natural ending/transformation contract, R1-003 fixed-bank residual consumers/dispatch remain open; no redirect was performed. Preserve the original gameplay/evidence caveats from analysis/round1/handoff.md and analysis/scenarios.json.

maps/current.json remains byte-for-byte maps/pass-001-final.json, SHA-256 1909544704eb7d698dfac2015488dd5d70798837dbdca11ea3b95d5be791a02b. State unchanged. No live server, toolkit edits, archive, deletion or publication. Toolkit findings unchanged: NES-001, one confirmed documentation bug with associated suspected validation defect; workaround works, no blocker (analysis/toolkit-issues.md).

Review scope is mechanical/current-source readability. Final editorial/archive acceptance is explicitly pending. Later structural changes must preserve this source and carry review by physical ranges/dependencies rather than regenerate over it.
