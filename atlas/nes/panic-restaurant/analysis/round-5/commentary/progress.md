# Pass 005 commentary

Both baseline files changed. Preserved [round four](../analysis/round-4/commentary/progress.md) before preparing anew. The generated diff removes one RTS. Matched all 30,936 retained instructions and CPU views, checked unchanged records by physical range, and updated review locations. All 1,291 regions and 2,149 units reviewed, covering 67,299 code bytes, 194,857 other classified bytes and four explained unknowns. No classified ranges deferred.

Replaced ReturnFromPanel with a gap note. CyclePanelColor explains the unusual ADC entry. PanelBlockLength and PanelHeaderLow distinguish the queue arguments. Updated 355 branch labels across the listing, including FinishPanelTick for the shared countdown exit and DecodeSelectedRow for the common row path. See [limitations](uncertainties.md).

[Inventory checks](../analysis/c5/validate.py) passed. [Verification](verification.json) matched the input byte for byte and the [reading copy](reading-after.asm) was refreshed. Final editorial audit pending.

## Final acceptance after redirect 005

[Editorial review](editorial-audit.md) completed. Updated 34 routine comments and matching summaries, six branch names and voice, panel and mapper operands. The [audit](audit.json) passed all 1,291 regions and 2,149 units, rebuilt byte-identically and refreshed the reading copy. No editorial ranges deferred. Four unknown bytes remain in phase 1.
