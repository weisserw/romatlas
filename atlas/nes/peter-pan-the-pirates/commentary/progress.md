# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete on pass-002

Reviewed all 167 regions and 392 units. Source inventory covers all 196624 bytes including the header, 8740 instructions and all CHR sets. No deferred ranges or unresolved naming backlog. Reviewed banked call targets, serial mapper writes, RAM aliases, directional probes, HUD publication, enemy slots, bonus room swaps and music cursors. See uncertainties.md for interpretation bounds.

Fresh verify passed byte-identically, recorded in verification.json. Refreshed reading-after.asm and checked every review location against source/game.asm and every inventory length. Final editorial audit remains pending. Historical editing aids in analysis/r1 are specific to the frozen baseline and must not be run over later edits.

## Round 2 complete on pass-003

Preserved the entire previous tree under analysis/round-1/commentary. Both frozen inputs changed together. The fresh generated assembly differs only in naming AlternateFacing, already present in the maintained listing. Reconciled unchanged boundaries and execution and data views, retaining the new scaffold evidence. Checked the source anchors and partition of all 392 units in 167 regions including the eight uniform runs. No deferred ranges.

Named the five direct color sets, layout bases, HUD buffer and PPU destinations and directional comparisons. Expanded notes on contact, steering, sprite attributes, ascent thresholds, page seeking and bank restoration. All three incoming corrections are reflected in source. Alternate entry and carried state activation remain unresolved as described in uncertainties.md.

Fresh verification.json confirms byte equality for 196624 bytes. Refreshed reading-after.asm and checked it contains the current listing. Editorial audit pending. The reconciliation aid in analysis/r2 records this transition only and would replace subsequent edits if rerun.

## Final acceptance on pass-003

[Editorial review](editorial-audit.md) finished with no pending units. Updated the demo timer note and review summaries. The [audit](audit.json) verified 167 regions and 392 units, rebuilt byte-identically and refreshed the reading copy.
