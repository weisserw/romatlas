# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 3 · pass-003 current-source review complete

[Preserved pass-002](../analysis/round-2/commentary/) before preparation. Both frozen inputs changed, and now match current map and state at SHA-256 3f52755a292caa3068a1aa93aa47069d2ef813cb5d298f46a7c18b3aa0c1f054. Only the skipped load changed in generated assembly. [Carry checks](../analysis/round3/commentary.py) matched boundaries, evidence, physical views, review fields and contiguous code coverage. All 527 entries and 1,383 unit slices reviewed across 59,682 code bytes, 202,476 classified non-code bytes including the header and two explained unknown bytes. No deferred ranges.

[LoadSlotBeforePrompt](source/game.asm#L24072) explains both paths around the load and how RefreshCampaignPanel would overwrite its result. OrderRetryCode links RetryOrder to both menu loops. Branch names distinguish the conquest recheck and extra holdings. [Limits](uncertainties.md) include entry, movement, box capture and support selectors. Preparation, edit batch and [handoff verification](verification.json) rebuilt byte-identically against SHA-256 372f1efe7a27b511ea71c178dbed8dea1eb760d3c1c140342999aa297f7f7a5f. [Reading copy](reading-after.asm) refreshed. Final editorial audit pending.

## Final editorial review · pass-003

Reused the reviewed scaffold and prior data inspections. The 1,383 slices cover all 380 code regions and every named structure. Every direct JSR target has an inventory entry. The unsliced entries are fifteen constant runs, the two isolated bytes after the packet return and the [two explained unknowns](uncertainties.md). No newly discovered structure or deferred review. Page suffixes on reset copies, vectors and footers identify MMC1 selections. No address-derived symbol was found.

[AdjustSelection](source/game.asm#L35) and [ShowRoundLimit](source/game.asm#L16168) now share RestartField and a symbolic cross-page destination. Nested transfers use ReturnPage while CallBanked saves NormalPage. Replaced stale branch labels for input, arithmetic and stream handling. Distinguished controller buttons from editor options and the decimal marker, direct glyph prefix and initial random factor from space tiles. Split display flags from panel compression, opponent search and arithmetic masks. Updated affected summaries without shifting source references.

Batch verification passed. The first audit build caught a missed rename of the round-limit exit. After correcting its definition, standalone verification reproduced the original SHA-256.

The [final audit](audit.json) passed all 527 regions and 1,383 unit slices. Fresh rebuild byte-identical, [reading copy](reading-after.asm) refreshed. Editorial acceptance is complete. Classification remains incomplete at 262,158 of 262,160 bytes.
