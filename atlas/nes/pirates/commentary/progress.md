# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · C1 complete on pass-001b

Reviewed all 634 regions, including 44,698 code bytes, 217,462 non-code bytes and no unknown interval. The [inventory](review.json) divides 338 code units and 136 non-code units at scaffold boundaries into 730 records. Source locations are relative to source/. The editorial audit remains pending for final acceptance.

Used the existing structural evidence, service and handler word arrays, block operands, branch conditions, table bytes and scenario records. Authored procedure and pool notes, then used scripts to propagate names and mechanically describe branch conditions and destinations. Refined special cases in the live listing. The one-time analysis/c1 scripts and scratch drafts predate final live edits and should not be replayed over the source.

[Terrain](source/game.asm#L2531), [save checks](source/game.asm#L6730), [ship contact return](source/game.asm#L8120), [duel outcome](source/game.asm#L27051) and bank restoration have explicit mechanisms. [Limitations](uncertainties.md) concern shared storage, units, record partitions and natural entry. No deferred ranges or structural proposals. Fresh [verification](../analysis/c1-verification.json) was byte-identical after resolving a local sound-pointer name collision. [Reading copy](reading-after.asm) refreshed. No toolkit issues found.

## Round 1 · final editorial acceptance

[Editorial review](editorial-audit.md) complete on pass-001b, C1 and R01. Clarified terrain extent and vectors, named shared fields and branch paths, and updated source links. No deferred ranges, map changes, new leads or toolkit issues. [Audit](audit.json) passed for all 634 regions and 730 unit records, with a fresh [byte-identical rebuild](verification.json) and refreshed [reading copy](reading-after.asm). Classification remains at zero unknown bytes. Remaining [semantic limits](uncertainties.md) concern interpretation and reachability.
