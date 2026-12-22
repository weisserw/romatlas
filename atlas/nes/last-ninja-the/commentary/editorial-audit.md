# Final editorial acceptance for pass-002

Retained the [round 2 inventory](review.json) and [redirect checks](../analysis/redirect/r2-check/handoff.md). No partition, execution view or game evidence changed. Targeted checks of [game.asm](source/game.asm) and [roles.inc](source/roles.inc) found no address suffixes. PatternSet numbers identify physical CHR groups. Numeric BIT operands preserve overlapping immediate loads.

* Lines 7286–7374 use a one-based backward copy. Replaced the adjacent equipment timer alias with RankingRows minus one. Named the row size, visible count and candidate offset. The ninth name still ends in the first opcode of InsertRanking.
* Lines 10020–10365 now distinguish scanning bit-7 continuations from processing a group backward. Successful commands retain only that grouping bit. Named the vector and page masks. Checked the text pointer carry and slot return against ReserveTransfer and the isolated password loads at 1337. Their execution remains unproven.
* Lines 11076–11132 use distinct item and equipment bounds. Renamed branches that test return to the original selection after wrapping. The item path checks whether the original flag survived. Equipment leaves the original selection unchanged on a full turn.

Source line references were preserved. [Uncertainties](uncertainties.md) remain applicable. Editorial acceptance concerns readability and fidelity, independent of classification or gameplay coverage.
