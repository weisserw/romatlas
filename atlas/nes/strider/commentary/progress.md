# Round 4 commentary · pass-004

Current-source readability complete. The [inventory](review.json) covers all 353 regions and 1,769 units with no deferred source. The [checkpoint](../analysis/p4/notes.md) counts 54,097 code bytes, 208,059 evidence-backed non-code bytes including text and header, and four Manual Data bytes by user exception. Zero unmapped bytes. Meaning and code versus data remain unresolved for all four. [Boundary notes](uncertainties.md) retain the alternatives and criteria for revisiting them. No new research or redirect lead.

Both frozen inputs changed from 5460dea8… to 0cb1de18…. Preserved the [round 3 tree](../analysis/round-3/commentary/progress.md) before preparation. The [initial migration](transfer.py) checked the verified source hash, layout, image, generated differences and 350 unchanged records with their views and evidence. Re-reviewed the three changed ranges and updated source references throughout. Retained names and kept the manual ranges unlabeled. Preserve the final source directly, including later refinements to contact and attribute comments.

Checked the full inventory, long instruction and table spans, numeric operands and refreshed listing. Both literal jumps to zero still lack a target contract. Representative checks in game.asm include the following.

* [SelectAuxFrame](source/game.asm#L7741) follows the unpaired trigger byte. Mode, clock and velocity sign select one of 16 IDs. A fifth group would cross the next call.
* [DrawTitle](source/game.asm#L17267) skips the unresolved byte after the writer and passes the five-byte header for the option text.
* [ExpandFirstAttributes](source/game.asm#L29737) distinguishes staging 64 cells from merging one bounded row. [SelectNeutralPose](source/game.asm#L33274) explains when a comparison requires restoring facing in carry.
* [StageActorHandlers](source/game.asm#L17497) marks the 128 return addresses minus one and the escape to the secondary page.

[Fresh rebuild](verification.json) byte-identical. The [reading copy](reading-after.asm) contains the verified source unchanged inside its wrapper. Source SHA-256 c6f682135f8030674fb6fc37cdc1b811fff3f79e841b3a5ae304d7f6c93a349d. [Editorial review](editorial-audit.md) completed after redirect.

[Strict audit](audit.json) passed with all 353 regions and 1,769 units reviewed. It rebuilt the same source byte-identically and refreshed the reading copy.
