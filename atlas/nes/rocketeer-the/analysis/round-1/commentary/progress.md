# Commentary progress

## Round 1 · pass-001

Current-source readability complete across all 262,160 physical bytes. The two unclassified bytes have boundary notes only. The [inventory](review.json) records 1,039 reviewed scaffold entries and 1,349 unit records, including parts split at coverage boundaries. No deferred source ranges. Editorial acceptance is pending.

The [assembly](source/game.asm) uses 1,720 code labels and 487 routine or substantial block explanations across 15,326 instruction starts including all repeated trailers. The [symbols](source/symbols.inc) distinguish MMC1 selectors, shared scratch aliases, sprite fields and hardware ports. Branch, call, jump and memory operands use symbols. Small literal counts, coordinates, speeds and timing values often remain numeric. Asset references remain local.

* Pair 0/1 handles effect priority, split command dispatch, channel ownership and sequence playback. The repeated upper-window views in each earlier pair retain their own reset and bank-switch labels.
* Pair 26/27 covers the scene table, caption and credit layout, chapter codes, ending and fixed-point player movement, attacks and pickups' player-side dependencies.
* Pair 28/29 covers all 77 actor targets, including shared handlers, shot and actor contact tests, encounter progression, layouts and status displays. UpdateActors at game.asm line 8244 shows how the RAM jump is built.
* Pair 30/31 covers reset, story control, scrolling, terrain probes, sprite preparation, area resources, transfer descriptors, blanking, input and bank bridges. ExpandNibbleStream at line 17789 documents the literal-count wrap. Data bundles throughout the lower pairs use descriptor indices instead of address suffixes.

[Verification](../analysis/notes1/verification.json) rebuilt byte-identically with the configured binary after all edits. SHA-256 af9cc1eec0cc7f05979228f58ea8866715fe7267604143518aab41e5d96bf6f7. Refreshed [reading copy](reading-after.asm). Checked the complete physical partition, code unit lengths and source references. No editorial audit run.

See [uncertainties](uncertainties.md) for redirect. [Working records](../analysis/notes1/) are specific to the frozen pass-001 layout. Do not replay the first-pass edit script over a later commentary tree. Carry verified edits by physical range with view and dependency checks.

## Final editorial handoff · unchanged pass-001

[Editorial review](editorial-audit.md) and [audit](audit.json) complete after terminal redirect. The latest source clarifies flight and fuel handling, palette and actor boundaries, shared RAM aliases and the scroll table limit. Checked all 1,039 source entries and 1,349 unit records with no pending locations or deferred ranges. The audit verified byte identity and refreshed [the reading copy](reading-after.asm). The two [unknowns](uncertainties.md) remain physically $38010 and $3E5E4. Whole-ROM classification is incomplete at 262,158 of 262,160 bytes. No structural, toolkit or publication changes.
