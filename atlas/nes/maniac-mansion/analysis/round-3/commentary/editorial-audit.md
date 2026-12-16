# Final editorial acceptance · pass-003

Accepted the current listing. Reused the [round 3 review](../analysis/c3/handoff.md) and checked the [full inventory and edits](../analysis/c3/editorial.py). All 956 scaffold entries and 1,220 unit references are reviewed. Shared references resolve to 478 code and 419 data units. Their ranges, padding and the explained unknown partition 262,160 bytes. Each unit location resolves to its named label. All 9,410 instruction mnemonics and 442 binary ranges match the frozen listing in order. The maintained listing groups contiguous code and also gives data CPU origins. Those extra origins agree with the physical offsets within each 16 KiB window.

Checked the state-array lookups, display and redraw consumers, room script setup and inventory exhaustion path. Named their pointer halves, flag masks, hook IDs and reset reason. Corrected the descriptions of eight scripts whose entire payload is EndScript. Preserved the [prior listing and review](../analysis/c3/pre-editorial/) for historical line references. The ten new constant definitions shift all subsequent source references by ten lines.

In fixed banks 30 and 31, ActorScanSpareReturn and MonitorSpareInterruptReturn duplicate the preceding exits. Neither has a demonstrated caller. At file $3C140 the closed frame loop supplies no such exit to match. The [redirect controls](../analysis/redirect/r3-detached/review.md) distinguish the next reset entry but leave a detached RTS and an isolated literal unresolved. Structural classification remains incomplete. See [uncertainties](uncertainties.md) for remaining semantic limits.

The [final audit](audit.json) passed, rebuilt the ROM byte-identically and refreshed [reading-after.asm](reading-after.asm). No editorial work remains pending.
