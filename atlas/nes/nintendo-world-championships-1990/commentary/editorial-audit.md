# Pass 004 editorial review

Both frozen inputs match the current map and state. The [carry check](carry.py) found 899 identical static records including views. In the generated listing only three Manual Data headings were added. Preserved the entire [previous commentary](../analysis/round-3/commentary/) and retained its valid reviews. Checked the full inventory for gaps, unit containment, code partition, source references at each range, numeric direct operands and address suffixes. All 902 ranges and 1,681 units are reviewed.

Rechecked each [ambiguous boundary](uncertainties.md) and the adjacent callers against the previous redirect findings. Replaced the repeated generic notes with local explanations of countdown exits, the RAM call past color setup and the curve update after drift. Removed the stale unknown-gap description. The adjacent code keeps the same PRG views. No execution view is inferred for the Manual bytes.

Named the countdown mask, title color page and drift direction threshold. The drift comment now explains how the final shift supplies rounding carry. RaceReturnWithoutDrift distinguishes a fraction that has yet to wrap from suspension of the whole driving update. The table at physical $3C29C has sixteen two-byte pairs. RaceSetRoadPhase clears the low index bit and reads adjacent offsets for the two RAM patches.

No pending source edits. [Verification](verification.json) passed and the [reading copy](reading-after.asm) contains the exact source between generated markers. Strict audit is a separate coordinator step after redirect.

## Coordinator acceptance

The [strict audit](audit.json) passed after redirect for all 902 regions and 1,681 units. [Fresh verification](verification.json) confirmed byte identity. The source digest matches both reports and the reading copy contains the entire source between its markers. All review identities, kinds and physical bounds agree with pass-004. The three Manual entries remain explicitly uncertain.
