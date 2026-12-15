# Round 2 commentary

Current-source readability is complete for [pass-002](../maps/pass-002.json). The [review](review.json) covers 279 entries and 735 units across all 196,624 bytes. There are 584 code units, 109 data, 28 image, six text, six padding and two explained unknowns. No classified ranges deferred. Final editorial acceptance passed.

Preserved the [entire previous commentary](../analysis/round-1/commentary/) before preparation. The [pass-specific carry helper](carry.py) checked boundaries, kind, evidence, execution views and matching assets for 263 retained entries. It replaces eight old entries with sixteen, updates affected consumers, checks contiguous units and remaps all label locations. The generated baseline diff was confined to R1-SCAN and R1-GRID. Both frozen inputs match pass-002.

The [source](source/game.asm) explains the saved slot, carry on exhaustion and active-player assumption at ResumePlayerOverlap (3502) and CheckPlayerOverlap (3513). BuildSpriteGrid (13613) skips attributes of empty cells. OpeningSpriteAttributes (13665) supplies one attribute for each of 50 occupied cells. The background rectangles, badge, caption and portrait have separate bounds and format notes. Both portrait fade callers now use PortraitPalette (14398). See [uncertainties](uncertainties.md) for the remaining four bytes and interpretation limits.

[Fresh verification](verification.json) matched every byte of ROM SHA256 49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e. Assembly SHA256 611f80c3506d87118bef6463966fc5d7af97e7df3507558f6c3524e23f3debae. [Reading copy](reading-after.asm) refreshed. No toolkit issues found.

## Final editorial acceptance

The [audit](audit.json) passed with 279 reviewed entries and 735 reviewed units. Both inventories cover the file without gaps or overlaps. Every unit location matches its label. Checked the overlap scan, opening grid, portrait callers and [two unresolved boundaries](uncertainties.md). Clarified the interval convention and attribute description. No structural contradictions or assembly changes. The fresh rebuild matched all 196,624 bytes and the refreshed reading copy matches game.asm inside its wrapper. Classification remains incomplete with four unknown bytes.
