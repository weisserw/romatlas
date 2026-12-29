# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001

All 95 classified regions and the one unknown boundary reviewed in [source](source/game.asm). The [inventory](review.json) covers 198 code units in 43 code regions, 52 other classified regions and one unresolved byte. Each unit is indexed by physical range and source line. No deferred classified ranges. The 6,150 instructions use symbolic memory and control operands. The four dispatch tables and CPU vectors now refer to the corresponding labels. The listing explains controller filtering, collision, scrolling, actor state, the NMI transfer ring and sound decoding. See [limitations](uncertainties.md) for the redirect question and two newly recognized data consumers.

The [fresh verification](verification.json) matches all 40,976 input bytes, SHA-256 bfefe6e981a906bec7ae307b6ab4845fb34e650e23d7a2118848204bbf615632. Refreshed [reading copy](reading-after.asm). Baseline, internal state and current map still match pass-001. The local editor script and its tables record this first pass only. They rebuild from the frozen listing and should not be rerun over subsequent work. Editorial audit pending. No toolkit issues found, see [report](../analysis/toolkit-issues.md).
