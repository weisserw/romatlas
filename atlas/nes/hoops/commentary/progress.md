# Round 3 commentary

Both phase inputs changed. Preserved [round 2](../analysis/round-2/commentary/) before preparation. The generated assembly comparison added one data boundary. Checked the physical extent, views and evidence of carried reviews against the new scaffold. [All 619 entries and 930 units](review.json) reviewed across 485 code, 118 data and 16 image regions. Two sparse ranges retain generic notes. No deferred ranges.

[Source](source/game.asm#L5493) now names both bytes after RestoreShotView by their match to CourtColorIds, explains the BRK alternative and connects SceneColors to court order. [Uncertainties](uncertainties.md) include the absent reader. Checked unit names, source references and numeric operands across the listing. Corrected stale unit references for ChooseWinningScore and DispatchVideo.

Fresh [verification](verification.json) matched the input byte for byte and the [reading copy](reading-after.asm) was refreshed. Formal audit pending. Free space 24 GiB, scratch 1.2 MiB.

## Final acceptance

[Editorial review](editorial-audit.md) completed across the pass-003 inventory. Corrected the attribute count, named pointer loads and shared limits, and clarified scrolling and possession branches. [Known uncertainties](uncertainties.md) remain documented. No deferred ranges. The [audit](audit.json) passed for 619 regions and 930 units with a fresh byte-identical rebuild. Verified the refreshed reading copy against the full source body.
