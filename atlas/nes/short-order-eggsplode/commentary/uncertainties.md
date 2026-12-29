# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* The twin page at physical [16400,32784) matches the entire first PRG page. Twin labels indicate the same CPU addresses with slots 2 and 3 substituted. No observed mapper selection or natural caller for BlinkTitleSprite. Reset copies can change mapping at the first write. The vectors describe the matching upper-window layout.
* The title mask loop ScanTitleMasks at CPU $AFCF consumes bit records but drops its selection on the stack restore. It advances animation state without an evident per-bit screen write. The precise intended effect is uncertain. PauseEggGame likewise finishes with a register transfer after restoring the hook. No assumed bug fix.
* The timing and direction labels describe arithmetic and sprite motion. The identities of individual characters, exact audio instruments and the meanings of some icon and caption variants are unresolved. The title and order tables reuse RAM fields at different times. Aliases describe the active role where identifiable.
* Checked relative consumers, endpoints, stride and repeat patterns for the display groups, track headers, motion curves, and the duplicate display tail. Large binary groups have unresolved inner boundaries, particularly unused poses and stream suffixes. CHR page numbers indicate physical 4 KiB pages. Exact art ownership and natural selector coverage remain open. See [investigation](../analysis/investigation.md) and [gameplay evidence](../analysis/gameplay.md). Edited scenarios bypassed the pressure pad and cannot confirm natural timing.

## Final review

[Redirect findings](../analysis/redirect/r1-context/review.md) establish the mask layouts, vertical patch boundaries and all 71 stream ends. Playback paths and the intended effect of the discarded mask bits remain uncertain. With UpdateEggFrame installed, resuming from pause makes the next decrement restart the indicator scan. No inference about alternate hooks is needed.
