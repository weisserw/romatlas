## Round 1 disassembly → commentary
Initialized empty state → verified [baseline](../baseline-verification.json) → [pass-001](../pass-001-verification.json). No leads received, attempted or produced. All 689 regions have structural evidence. Internal validation and stock map validation passed. The ca65 rebuild is byte-identical. Full readability and independent review remain pending.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Physical bank|Code|Data including images and padding|Classified|Unknown|Observed instruction bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|7258|934|8192|0|4262|
|PRG 1|4489|3703|8192|0|2150|
|PRG 2|0|8192|8192|0|0|
|PRG 3|4|8188|8192|0|4|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|Total|11751|53801|65552|0|6416|

The Last Starfighter, CNROM fixed [0,1,2,3]. [Scenario ledger](../scenarios.json) includes ordinary play, two-player selection, demo, artificial levels 8/15, forced landing and scoring, wrap and game over. 3,123 fetched opcode sites span 6,416 bytes including operands. Natural traces cover 2,497 sites and 5,117 bytes, artificial-only 626 sites and 1,299 bytes. Static-only code totals 5,335 bytes. No unknown complement. No toolkit issues found in [report](../toolkit-issues.md).

Next review the entire [assembly](../../generated/pass-001/game.asm) for procedure, branch and RAM names and useful behavior commentary. [Decoded listing](list) marks fetched sites with stars. [Graph](graph.py) and [region logic](classify.py) document inline data and static boundaries. Preserve the evidence and avoid replaying the first-pass scripts over existing captures. Check the $A0A0 unreferenced column-like pair and internal graphics grouping during independent review. Reach of helper entries, precise record subdivisions, collision route and hidden endings remain unproven.
