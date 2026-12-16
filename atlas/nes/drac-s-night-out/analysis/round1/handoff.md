# Round 1 disassembly compact handoff

ROM classification: 58.65% (153751 / 262160 bytes classified; 108409 bytes unknown).

Single disassembly pass complete; ROM incomplete. Code17,086; Data5,593; CHR Image131,072;836 evidence-annotated regions. Per-bank exact totals and264-range unknown complement: classification.json and unknown-complement.json. Execution separately:5,224 saved unique physical instruction starts,10,784 contextual roots, mixed natural/artificial; incomplete initial paging. No claim of all gameplay or hardware fidelity.

Restore analysis/state.json. Configured binary remains /root/romatlas/target/release/romatlas. Final map maps/current.json equals maps/pass-001-final.json; generated/pass-001-final; analysis/pass-001-final-verification.json confirms valid map and byte-identical assembly. Baseline and interim pass-001 preserved. ROM hash unchanged. No toolkit edits, archive, deletion or publishing. No live server remains.

Critical API discovery: NES input is {port:1,buttons:[complete held set]}, not shared protocol button/pressed. Early failed single-button experiments are attract mode and must not be reported as gameplay. NES-001 documented in analysis/toolkit-issues.md: one confirmed documentation bug and associated suspected validation defect; workaround works, no blocker.

Natural first-castle progress and representative stairs/enemy/status mechanics visited. Artificial states: round2/5 castle with03C7=1/4,01C0=81; carriage82; village83; bedroom84; basement85; bonus88; license89; finalround+03C8=1+86 gives Game Over. End interaction trials did not reach ending. Each branch restores actual-start.snapshot.json, clears controls and patches RAM only. Recipes/budgets in scenarios.json, shortcuts.py, late.py, ending.py. Snapshots/captures local and persistent. Broad best-effort progression satisfied; natural ending/transformations remain research leads.

Static direct-JSR entry closure bounded to three depths326/15/4 seeds; never assumes return context after mapper-affecting calls. All accepted groups independently decoded with explicit views; zero conflicting instruction boundaries. CHR storage/header/vectors/state descriptors structurally classified. Generic uniform data interiors have neighbor/reference review in uniform-reference-review.json; exact trim prevents unsupported boundary claims.

Next: commentary reviews readability across full current classified source. Redirect then investigates leads R1-001 lower-bank map/record data, R1-002 Mina/ending/transformation contract, R1-003 fixed-bank residual consumers/dispatch. These are open concrete opportunities, not a terminal-exhaustion claim. Do not restart old ignored-input trials or repeat bounded unsuccessful room movement without a changed contract. No other phase executed by this worker.
