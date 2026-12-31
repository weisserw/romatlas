# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round two handoff • pass-002

Current-source readability complete across 37,013 code bytes and 225,130 data bytes. No classified ranges deferred. The remaining 17 bytes in 14 intervals have boundary notes and [redirect questions](uncertainties.md). Whole-ROM classification and final editorial acceptance remain open.

Both map and state changed from 07c6803c… to eeac49cc… in the [manifest](manifest.json). Preserved the [entire previous commentary](../analysis/round-1/commentary/) before preparing a fresh baseline. Compared both generated assemblies, ROM images and all physical intervals with their evidence and execution views. Carried 1,259 unchanged regions with updated line references, reworked 20 changed regions and updated their callers, tables and dependent reviews. [Review](review.json) covers all 1,279 regions and 1,652 unit records. Checked containment, references, names, unknown intervals and long stretches in the [reading copy](reading-after.asm). Retained the annotated unrolled PPU transfers and map plane arithmetic. Clarified direction reversals, clock selection and the different carries for drawing and vertical scrolling.

- [TickMusic](source/game.asm#L18733) leads to [DispatchModulation](source/game.asm#L19193). [Ten handler words](source/game.asm#L20681) name both duty entries. [SlowDutyCycle](source/game.asm#L20689) reads shadow OAM while [CycleDuty](source/game.asm#L20693) decodes its operand as LDY. [MergeDuty](source/game.asm#L20698) combines the eight masks with preserved channel bits.
- [StartHeldEffect](source/game.asm#L19406) installs [HoldSoundSlot](source/game.asm#L19417). [DispatchAward](source/game.asm#L26987) uses the fifth [stacked destination](source/game.asm#L26999) to enter [IgnoreAward](source/game.asm#L27009).
- [CheckScreenEvents](source/game.asm#L25171) sets Y zero before entering selectors. [Sway](source/game.asm#L15441), [walker](source/game.asm#L16375) and [late steering](source/game.asm#L17656) explain excess depths and biases before allocation. [PrepareRow](source/game.asm#L22855) handles the [240-pixel wrap](source/game.asm#L22886) and [publishes](source/game.asm#L23715) for [NMI](source/game.asm#L24321).

Initial integration exposed a duplicate alternate duty label. Replaced its standalone encoding with the overlapping alias, then verified byte identity. Fresh [handoff verification](verification.json) after reading fixes matches ROM 83423caace3e85600182369a3f1d2e34a23dd768bde636afaf2cfa512c8a2f42. Source SHA-256 8e14a54abae2047aec94a7ea62cbf92a060095bf3c4345f34bfb01f3f07aeb8b. Reading refreshed. No new execution claims. No toolkit issues found, see [report](../analysis/toolkit-issues.md). No final audit performed.

## Final editorial acceptance • pass-002

[Editorial review](editorial-audit.md) complete across all classified source. Clarified the [opening skip](source/game.asm#L17934), [queue carry](source/game.asm#L24319) and all [unknown boundaries](uncertainties.md). Preserved symbols and line locations. An initial table-index check stopped the edit before writing and the pending inventory correctly failed acceptance. Counting from zero confirmed QueueSplitCard at word 34. The final [audit](audit.json) passed for 1,279 regions and 1,652 units. Fresh [verification](verification.json) matched the original ROM byte for byte, source SHA-256 82a19ed21190a0d53e4d2158eaa66144c9f677992b77ed36db6e918905e0b973. Checked the refreshed [reading copy](reading-after.asm). No editorial gaps deferred or new toolkit issues. Classification remains incomplete with 17 unknown bytes in 14 intervals.
