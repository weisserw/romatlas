# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 complete for current source

Pass-002 map and state both changed to SHA-256 a6b27d7f87e2baeb5a98c36ca2972117fe46d3bb66e303c45daf6fa06b481d38. Preserved [round 1](../analysis/round-1/commentary/) intact before fresh preparation. [Carry checks](../analysis/commentary-2/carry.py) compared the full baseline assembly, verified prior source digests and matched physical boundaries and phase evidence across the scaffold. The only structural changes are seven three-byte [NMI slots](source/game.asm#L18297) in W1–7. Replaced the old unresolved triplets with NmiShadowW1 through NmiShadowW7 and NmiPlaceholder. Reviewed the W0 continuation and nearby reset and vector slots. Updated the [victory check](source/game.asm#L5930), [anchor animation](source/game.asm#L32085) and [unresolved return note](source/game.asm#L23432) against [redirect evidence](../analysis/redirect/r1-switch/review.md).

All 57,781 code bytes and 204,378 classified data bytes including the header reviewed. No deferred classified ranges. [Inventory validation](../analysis/commentary-2/validate.py) confirmed all 1,478 entries, 2,033 fragments, 1,174 named units, bank contexts, anchors, symbolic memory and control operands, 27,605 instructions and current build digests. [Verification](verification.json) passed byte-identically against 77a878028b7e11fadfb1f76899c8e64022783784092eb0e651f6369121741efe. Refreshed [reading copy](reading-after.asm). [C1-RTS](uncertainties.md) remains structurally unresolved. Editorial acceptance pending.

## Final editorial acceptance, pass-002

Reviewed the existing full inventory and targeted numeric suffixes, symbolic operands, empty callbacks, switch boundaries, short descriptions of long routines and unsupported claims. Renamed [the delayed population clear](source/game.asm#L5543) and moved the depth explanation to the next routine. Distinguished bonus and collection branches, expanded drawing and volley details and documented [area](source/game.asm#L5534), [form](source/game.asm#L8306) and [actor](source/game.asm#L32579) returns using the split columns. No address suffixes or unreviewed units remain. [Uncertainties](uncertainties.md) retain the unresolved W4 byte and semantic limits.

Final [audit](audit.json) passed, 1,478 regions and 2,033 physical fragments for 1,174 named units. [Verification](verification.json) matched the original 262,160-byte image SHA-256 77a878028b7e11fadfb1f76899c8e64022783784092eb0e651f6369121741efe. [Reading copy](reading-after.asm) refreshed. Independent inventory checks passed against the same digests. The earlier carry script predates these final edits.
