# Editorial acceptance · pass-002

Retained the [round 2 review](progress.md) and its earlier evidence. Checked physical coverage across all 560 regions. The 641 records partition 262160 bytes in order, each with bank context and a source location. All 315 unit names resolve to one definition with an opening explanation. Continuation records point into the appropriate assembly span. No deferred ranges.

Reviewed [redirect 2](../analysis/redirect/r2-boundaries/results.md) against the [listing](source/game.asm). InitVehicle clears the first delay without indexing. CheckTurnDelay explains why a normal schedule reaches the last heading change before another marker check and how slot zero can differ. ReadTurnMarker separates pair choice from the second random test. IconPairs records the selector ranges and DrawFrozenTime uses named digit and separator indices. Updated the affected summaries and relocated source references throughout the inventory.

The copied movement return still has no established entry. The setup reads overlap instructions, and traffic use of the entire copied grid set is unconfirmed. The text boundaries, marker tails and remaining [uncertainties](uncertainties.md) warrant no further structural edits. Acceptance concerns explanation and fidelity. It makes no claim of exhaustive execution.

[Official audit](audit.json) passed with a fresh byte-identical rebuild and refreshed reading copy. The listing has 958 labels and 676 equates.
