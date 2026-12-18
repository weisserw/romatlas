# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 handoff • pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Both baselines changed. Preserved [round 1](../analysis/round-1/commentary/) intact before preparation. The [source](source/game.asm) and [inventory](review.json) cover all 317 regions and 776 units. [Checks](../analysis/checkcarry2.py) confirmed 727 units with identical physical spans, names and summaries, verified every unit location and covered 8,216 instructions and all data without gaps. All 570 direct routine or handler targets and 860 branch destinations have names. Physical PRG banks remain fixed at [0,1,2,3].

Applied all four [pass-002 findings](../analysis/investigation.md#pass-002). [Twin turn offsets](source/game.asm#L11235) replace the apparent rotate. [One-based queue masks](source/game.asm#L945) follow the eighth grid row limit. [Wave lists](source/game.asm#L11525) now show one variant per line. The screen and sound readers distinguish direct runs from queued blocks and the [pause pulse](source/game.asm#L11764). Reviewed title, collision, boss, envelope and note paths for missing details. Remaining [semantic limits](uncertainties.md) do not defer any ranges.

[Fresh verification](verification.json) rebuilt byte-identically and the [reading copy](reading-after.asm) was refreshed. Current-source readability complete. Final editorial audit pending.
