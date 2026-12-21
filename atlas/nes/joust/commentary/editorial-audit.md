# Final acceptance · Joust

The maintained game.asm and review inventory cover 88 regions and 237 units. The union of unit intervals spans all 32,784 bytes. Each unit points at its named label. The operand scan found no raw numeric transfer destinations or direct numeric RAM operands. Symbol definitions were checked for address suffixes. The reviewed wave logic distinguishes the repeating population index from the decimal display. NMI comments explain saved registers, pause and the RAM dispatch. Data notes distinguish the two CHR banks and the five thresholds from the adjacent zero.

The [redirect review](../analysis/redirect/r1-static/handoff.md) resolved the first pulse sweep. The first tick reads the eighth control and subsequent cycles span seven. Updated source, both review summaries and uncertainties together. The second sweep still shares its seventh value with a live instruction encoding. The three alternative audio entries have static support without established callers. See [remaining interpretations](uncertainties.md).

[Final audit](audit.json) passed after the correction, with the reading copy refreshed and the source rebuilt byte for byte. The frozen map and state match pass-001. No pending units or known editorial gaps remain.
