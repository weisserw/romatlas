# Round 3 commentary · pass-003

Current-source readability complete across 54,097 code bytes and 208,059 data bytes including the header. [Inventory](review.json) covers 353 entries and 1,769 units. No deferred source ranges. Four unknown bytes in three gaps have [boundary notes and redirect criteria](uncertainties.md). Whole-ROM classification remains open and final editorial audit pending.

Both frozen inputs changed from 85528070… to 5460dea8…. Preserved the [entire prior tree](../analysis/round-2/commentary/progress.md) before preparation. [Guarded transfer](transfer.py) checked the previous verified source hash, asset, layout, unchanged 349 map records including evidence and views, and the generated listing difference. Retained 352 matching reviews including the three unresolved boundaries. Replaced the slot-five gap review with the new [S4](../analysis/p3/notes.md) record. The transfer script records the initial migration only. Preserve the final source directly.

Checked full listing continuity, long instruction spans, data boundaries, numeric address operands and all unit locations. The two literal jumps to zero are unassigned destinations. The longest directive run is the [128-entry dispatch table](source/game.asm#L17482) with handlers encoded minus one. Added local explanations for scene selection, terrain probes, actor motion, attribute queues and scrolling. Representative checks in game.asm follow.

* [Slot five](source/game.asm#L2708) returns before PlayerServiceTail. The other empty services explain its width. The audio branch uses a different physical bank.
* [Frame selection](source/game.asm#L7738) combines the mode with clock bit three and velocity sign, then passes the chosen ID to SetSecondFrame. [DrawTitle](source/game.asm#L17252) now names both script addresses and selects the header beyond the unresolved byte.
* [Rightward motion](source/game.asm#L30539) preserves fractional carry across the page change and boundary test. The same carry advances tile phase and determines the next strip request.
* [Leftward spawn test](source/game.asm#L35673) compares wrapped offsets, assigns equality to the second row, and advances by the record stride until the cell changes.

[Final verification](verification.json) byte-identical after the symbolic title operands. Source SHA-256 e119ccb16686553f3eb02ff3b0e8db9136468301141cfbf764ca748af0994f07. Refreshed [reading copy](reading-after.asm) matches the assembly inside its wrapper. No new execution, mapping change or toolkit issue. [Existing issues](../analysis/toolkit-issues.md) remain nonblocking. 20 GB free, commentary 5.9 MB, no scratch.

Final acceptance completed after redirect. [Editorial review](editorial-audit.md) and [audit](audit.json) passed for the unchanged source with a fresh byte-identical rebuild and refreshed reading copy. Four unknown bytes remain. See [terminal decision](../analysis/progress.md).
