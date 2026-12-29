# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

### Round one in progress

Pass-001 frozen and verified. New [routine notes](../analysis/c1/catalog) cover each code family, with aliases under review in the [RAM dictionary](../analysis/c1/ram). Source integration and verification still pending across physical [0,393232). Structural questions remain the [18 gaps](../analysis/d1/counts.md) in the disassembly handoff.

### Pass-001 handoff

Current-source readability complete. [Buildable source](source/game.asm), [mode aliases](source/symbols.inc), [reading copy](reading-after.asm) and [inventory](review.json) cover the header, 32 physical PRG banks and 16 CHR units. All 1,166 regions have source links. The 1,687 unit fragments partition 393,232 bytes, including 18 unresolved intervals documented at their boundaries. The [routine index](../analysis/c1/routines.txt) has 851 routine and block anchors including copies. No classified ranges deferred. The final editorial audit stays pending.

The first source integration [verified](../analysis/c1/first-verification.json). Refined direction, pose, music, menu and ramp field names, shared destinations and aliases, corrected a duplicate branch label during integration, and verified the final source again [byte-identical](verification.json). Refreshed reading-after.asm with commentary.py read. Frozen comparison files still match current map and state. See [uncertainties and redirect checks](uncertainties.md) and [handoff](../analysis/c1/handoff.md). Preserve source edits directly on subsequent passes. The local first-pass drafting scripts are historical and would replace the current source if rerun.
