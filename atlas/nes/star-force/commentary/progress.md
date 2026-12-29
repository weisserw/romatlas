# Pass-003 commentary handoff

[Preserved pass-002](../analysis/round-2/commentary/progress.md). [Comparison and carry](../analysis/r3/commentary.py) checked backing bytes, physical ranges, kinds and CPU views. Generated source added three names already in the maintained source. Reconciled regions 77, 88, 412, 418 and 423 with their consumers and [checks](../analysis/r3/checks.txt). All 429 regions and 894 units reviewed. Two additional units distinguish the [uncertain color boundary and uniform tail](reading-after.asm#L11574). No pending source ranges or unknown bytes.

Checked review references and the longest stretches between explanations throughout the reading copy. The long opening blocks define symbols. The player path explains independent axes and scroll, and the projectile search spends quota before scanning all eight slots. Expanded the terrain dispatch explanation and simplified tile offsets.

* [Expansion](reading-after.asm#L5152) advances once before dispatch. [Family $24](reading-after.asm#L5239) and [family $53](reading-after.asm#L5363) probe two columns ahead. [Registration](reading-after.asm#L5060) converts tile X to cell column.
* [Shot matching](reading-after.asm#L3952) leads to durability loss, [scoring](reading-after.asm#L4353) before transformation and [decimal carry](reading-after.asm#L10020).
* [Jump](reading-after.asm#L12068) replaces the cursor. [Loop end](reading-after.asm#L12165) uses borrow to decrement and restores the saved cursor until the count expires. [Possible loops](reading-after.asm#L12280) remain outside the confirmed traversal.

[Fresh verification](verification.json) byte-identical and reading copy refreshed. [Limitations](uncertainties.md) remain. Editorial audit completed below. No toolkit issues found.

## Final acceptance

[Editorial review](editorial-audit.md) added two descriptor units and clarified the row-14 read and award limits. Fixed all 1,325 source references to resolve from the source directory. [Toolkit audit](audit.json) passed with 429 regions, 896 units and a fresh byte-identical rebuild. [Reading copy](reading-after.asm) refreshed. No pending editorial items.
