# Round 1 redirect handoff, part b

Replaces the ready batch of round-01-redirect.md. Its gameplay notes and limits still apply.

- Input: maps/pass-001.json, part a, and the sibling build in the user's ROM folder (read only, nothing copied).
- ROM, map, state, commentary and toolkit are unchanged.
- Result: file 25491 ($E383) stays unknown. File 12787 ($B1E3) is proposed back to unknown. Reasoning: ../redirect/round-01b/review.md. The coordinator should inspect it before accepting a terminal result.

## Ready batch for disassembly
Use ../redirect/round-01b/map-proposals.json (33 edits by region id), not the part a file.
1. L-007: region 399, $B1E3, code 0.8 to unknown, without a code view. This lowers the count from 65551 to 65550 of 65552.
2. L-004: evidence text for regions 385, 419 and 693. They stay data. Region 693 ($E110) also gets the label UnreferencedBytesBeforeCellEdgeOffsets.
3. L-002: label and evidence corrections, unchanged from part a.

Then validate, save a new checkpoint, rebuild byte-identically, and check that only the listed fields differ from pass-001.
Commentary needs the new labels of $B1E3 and $E110 and their comments.

## Still open
- L-001 is blocked. Both bytes need source, a listing, or a build in which the byte is used or its neighbor has an earlier form. The local files hold no further concrete test.
- If the coordinator accepts an unreferenced RTS as code after all, that must apply to both bytes.
