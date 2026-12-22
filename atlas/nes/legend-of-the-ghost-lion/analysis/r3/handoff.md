# Pass-003 incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

R2-01 verified all eight bytes as Static Data. [Totals](totals.md), [independent checks](check.py), [results](result.txt#L161), [MMC1 contexts](ledger.json), [annotations](apply.py), [redirect evidence](../redirect/r2/handoff.md). Checks use frozen pass-002. The redirect output reproduced unchanged, then I examined every instruction placement crossing either edge, including starts up to two bytes before each gap. The accepted bytes all require overlap with an independently supported neighbor to be part of an instruction. No supporting overlap contract emerged. Program ancestry remains uncertain.

- 03F4F and 07934 follow exact 16/32-cell row endings. A preceding SLO would start on a run count. LSR or SAX from inside the gap consumes the LDX or JSR of an established tail. The repeated register match is stronger at 03F4F.
- 03FFC stands outside the possible LDY. SLO and LDA would both consume the SEI targeted by the bank's reset vectors. 07F5C–07F5E follows the final palette quad. BMI would start on its last color and both internal starts cross the next call. D38F resembles a lost call operand.
- 0AE0F and 0B20F are isolated after complete instructions. STA would cut the first of 17 aligned pairs, LDA the B200 low byte indexed at file 1D0AC. 0B0B1 survives after the last grid's final attribute and before a recurring call with a characteristic 8E operand immediately before it. No intact store fits.

[Remaining physical intervals](unknown.txt) are half-open. Each permits a complete standalone instruction and a spare byte interpretation. 03FFA–03FFC LDY #1F has no established Y use before reset and the copy loop elsewhere continues differently. 0ADA1 RTS fits after the final FF but carry targets AD92. 1C1AE RTS between two returns lacks the dispatch role of its neighbor, verified directly against selectors 0A and 0B. 1F71C RTI lies outside both adjacent routines but the fixed IRQ vector selects FFE9. No pattern strong enough to infer data in those gaps. Further investigation needs a distinguishing contract or better independent structural comparison. No reason to rerun unchanged operand searches or force entry.

[Gameplay](../scenarios.json) reused through bosses and final loop. No new fetch claims. [Verification](../pass-003-verification.json) byte-identical. Commentary still at pass-002, fresh review pending. [Toolkit](../toolkit-issues.md) — no toolkit issues found.
