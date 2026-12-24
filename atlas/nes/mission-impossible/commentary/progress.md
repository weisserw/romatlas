# Round 2 commentary handoff

The [pass-002 map](../maps/pass-002.json) has zero unknown bytes. The previous [commentary](../analysis/round-1/commentary/) is preserved. Comparing the frozen listings and all scaffold ranges, views and evidence identified one change, R1-C1. The raw three bytes at physical $16E4B–$16E4D are now [JumpToMotionTail](source/game.asm#L17900) in PRG 11. The [mask test](source/game.asm#L17856) and [shared motion exit](source/game.asm#L17928) explain the control flow. Entry remains unestablished.

Reviewed the complete [inventory](review.json) across the header, PRG 0–15 and CHR pages 0–127. All 1,416 records and 2,041 units have review credit and refreshed source locations. Checked the symbol inventory for embedded offsets and the routine summaries for missing explanations. Updated 44 routine descriptions, corrected [saved scroll axes](source/game.asm#L25587), named shot vector components and [mission text tables](source/game.asm#L23359), and clarified [projectile bounds](source/game.asm#L6374) and [animation timing](source/game.asm#L26356). Preserved prior review elsewhere.

[Fresh rebuild](../analysis/round2-commentary-verification.json) matched 262,160 bytes. [Reading copy](reading-after.asm) refreshed. No pending readability ranges, new structural leads, or new toolkit issues. See [limits](uncertainties.md). Final editorial acceptance remains pending after redirect.

## Final acceptance after redirect

[Editorial findings](editorial-audit.md) supersede the pending status above. Corrected the interaction record format, carry branches, slot constants, hit extents and fade sequence. Finer data splits added four units. The [audit](audit.json) accepted 1,416 regions and 2,045 units. The [rebuild](verification.json) matched all 262,160 bytes and [reading copy](reading-after.asm) contains the current listing. No deferred ranges or new structural leads.
