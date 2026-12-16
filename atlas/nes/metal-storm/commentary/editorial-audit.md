# Final editorial review of pass-002

Reused the [round 2 review](progress.md) and checked both [fixed transfers](../analysis/redirect/r1-fixed/handoff.md) against their source destinations. The contact jump needs the active sweep and saved state. The indirect jump follows the IRQ word to reset. Their descriptions leave entry unconfirmed. The adjacent constants, demo overlap, service stack and trailer still have the [documented limits](uncertainties.md).

Rechecked the [frame selectors and dimensions](../analysis/redirect/r2-check/results.txt) in PRG banks 12, 13, 14 and 15 against LoadFrameTiles and EmitSpriteGrid. In [game.asm](source/game.asm), SpriteDefinition03And66 names file $1A437–$1A505 inside EntityFrameData. Its sole grid pointer now names SharedBlankGrid. The comments at both fixed definitions distinguish their local grids from these shared zeros. The emitter explains which attributes and tile number it writes for each parity. These reads depend on the selected pose and phase.

Checked all distinct unit headings against their physical endpoints and labels, verified continuous coverage and scanned instruction operands for raw memory addresses. The nested definition adds one unit without changing the scaffold or physical byte count. Each scaffold reference to a spanning unit counts separately in the [audit](audit.json). No pending editorial ranges or new structural questions remain.

The final audit accepted 1,109 regions and 1,651 unit references for 1,066 distinct units, rebuilt the ROM byte for byte and refreshed the [reading copy](reading-after.asm). The [verification record](verification.json) identifies the audited source and original ROM.
