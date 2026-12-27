# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 002

The [round-one record](../analysis/round-1/commentary/uncertainties.md) preserves the earlier hypotheses. The [redirect evidence](../analysis/redirect/r1/handoff.md) and [disassembly checks](../analysis/pass2check.py) now bound the player, contact, IRQ and audio tables and the animation base. Data names reflect local consumers. The indexed offsets identify read bases, not necessarily full field widths. Stage, pose and voice payloads may include other record types. Some location, effect and pose names are tentative. LocalA serves as a secondary state for several handlers while the common dispatcher uses ObjState. Scratch storage and stack aliases are local conventions. Case membership does not establish a natural call.

Two physical bytes remain ambiguous. At [$16ADE](source/game.asm#L22659) in pair 10/11 the signed calculation joins before a tail jump. At [$1EFEF](source/game.asm#L34531) in fixed bank 15 the selected player pair receives the tail jump and a separate return follows the byte. Both contain $60. No new independent target, layout boundary or conflicting data read emerged in the commentary checks. A proven computed return targeting either byte would justify revisiting that byte individually. Forcing execution would only demonstrate RTS semantics.
