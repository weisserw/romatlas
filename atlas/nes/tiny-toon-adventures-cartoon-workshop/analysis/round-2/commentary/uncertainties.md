# C2 limitations

Physical offsets below include the header. [R1 comparison](../analysis/redirect/r1-exits/handoff.md) and [D2 review](../analysis/d2/handoff.md) address the C1 questions. Effective slots [14,b,10,15] with b unspecified for fixed code. None of the six newly mapped transfers has established entry.

Three individual 60 bytes remain unknown. Reopen only if an independent boundary, entry or repeated suffix discriminates between a return and a spacer.

- R1-film 1605F, bank 11, after NibbleCounts at source/game.asm line 16131. Four shifts cap the lookup at fifteen. The matched scenery table has no such suffix and the film routine already returned before its table.
- R1-sound 197CB, bank 12, before EmptySoundHook at 23719. The lookup already has success and failure exits. Adjacent returns elsewhere have independent uses missing here.
- R1-copy 1ECAF, fixed bank 15, before FarBankHigh at 35275. The earlier return follows full restoration. The stepped table begins with zero and its readers index forward.

Score boundaries follow explicit commands and phrase offsets. Actual selection, some command payloads, DMC gaps, bank trailers, object flags and precise packed-resource ownership remain uncertain. No new structural lead follows from them.

Final review after R2 moved FarBankHigh to source/game.asm line 35342. [R2](../analysis/redirect/r2-joins/handoff.md) found no universal alignment rule. The possible extra event list and sparse sequence at lines 24364 and 24374 have no identified consumer. Both are within classified data.
