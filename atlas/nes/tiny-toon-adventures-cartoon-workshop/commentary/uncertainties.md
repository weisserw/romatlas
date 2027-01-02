# C3 limitations

[D3](../analysis/d3/handoff.md) changes only the classification of three isolated $60 bytes under the user's exception. Each is Manual generic Data of unknown meaning, confidence zero, without a label or execution view. An RTS and a separator remain plausible at each. [R2 comparisons](../analysis/redirect/r2-joins/handoff.md) found neither independent entries nor a discriminating alignment rule. Offsets include the header. Effective slots [14,b,10,15].

* R1-film $1605F, b=11, source/game.asm 16134. The lookup has sixteen possible indices. Its return precedes the table.
* R1-sound $197CB, b=12, line 23714. Both result paths return. The next hook establishes its own frame.
* R1-copy $1ECAF, bank 15 with b unspecified, line 35337. Restoration precedes the byte and all known bank table reads index forward from the following zero.

[Earlier limitations](../analysis/round-2/commentary/uncertainties.md) still apply to reachability of six static transfers, score selection and payloads, DMC gaps, trailers, object flags and packed resources. The possible extra event list and sparse sequence at lines 24364 and 24374 lack identified consumers. No new structural leads.
