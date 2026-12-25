# Round 3 commentary · pass 003

Both frozen hashes changed. Preserved [round 2](../analysis/round-2/commentary/) before preparing. Matched all 902 physical intervals and their execution views. Carried valid source and review by range, replaced ten unknown notes with evidence for twelve residual data bytes, and rechecked the three adjacent race entries whose evidence changed. The pass-specific carry.py writes source/game.asm and review.json from prior work. Preserve later edits before reuse.

Reviewed 531 code ranges (62,726 bytes, 1,584 units), 364 data and four image ranges (199,431 bytes, 96 units), and three one-byte unknowns. Checked review status, containment, source anchors and code lengths. No deferred classified ranges. Whole-ROM classification is incomplete. See [remaining questions](uncertainties.md). Final editorial acceptance remains pending.

The [source](reading-after.asm) now distinguishes course token scanning, skipping, marker extraction and carry-set exhaustion. The latter belongs to RaceReadCoursePoint, outside the preceding uploader. Lift comparisons test a shared top Y limit against each platform. Also distinguished horizontal clipping, decimal score adjustment, color loops and speed strip branches.

At physical $3CF0F, the pulse enable is followed by HUD selection. Contrary to the older sound-service description, $DAEE sets $60/$61 from a word table. RaceWriteHudMessage consumes that pointer as coordinates and tiles. The $C003 hook also queues HUD messages. Documented fourteen fixed records, one RAM record and the row tables. This clarification leaves code boundaries and map intact.

Integration and final [verification](verification.json) were byte-identical to 83f66b806a69c41e341ee4d86d88808d0a22bc35c00fc9e63e291ee31bc50e1a. Final game.asm SHA-256 e4b3df54adb2329be97db3c684057df1cad82841606817be682f27c6e70cc6d7. Refreshed reading-after.asm. No new toolkit issue.

## Final editorial handoff

[Review](editorial-audit.md) and [audit](audit.json) complete for all pass-003 source. Refined 29 branch names, text delimiters, row and palette operands and HUD timing. No deferred ranges. Fresh rebuild byte-identical to the input and [reading copy](reading-after.asm) refreshed. Final game.asm SHA-256 ea28844df829c2ae374443ee03a22c435278bbf6c687ec146cf6e3d7392cc3ff. Classification remains incomplete at the [three ambiguous returns](uncertainties.md).
