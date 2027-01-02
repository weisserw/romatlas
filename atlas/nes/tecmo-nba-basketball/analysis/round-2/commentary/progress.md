# Round 2 commentary handoff · pass-002

Readability is complete across all classified source, with no deferred ranges. This includes the header, 25,712 instruction starts, all PRG data and 32 CHR blocks. Four bytes remain structurally unknown with local notes. Final editorial acceptance is pending. No audit run.

The map and state changed from pass-001. Preserved the entire [previous tree](../analysis/round-1/commentary/progress.md) before fresh preparation. Both new frozen inputs match the active files at SHA-256 b871acd4e78ca1610d0701da4664d9e43147e0d0ebb4583faefb6eae6cb45bed. Migrated the [edit ledger](../analysis/c2/README.md) by physical offsets, effective pairs and dependencies. Checked the old instruction sequence against the new boundaries excluding the eight added starts. Reconciled the new staff-route splits and review anchors. All 1,314 scaffold regions and 2,067 units reviewed. Of 2,052 previous units, 1,999 retain names, bounds and summaries exactly. Seven old names changed at their original starts for the calendar and game pairs. The rest reflect revised summaries or splits. Source scans found no address-derived symbol candidates or numeric direct control targets.

Reviewed the expanded listing for branch-heavy code and long spans, distinguishing unrolled operations and service tables from actual gaps. Representative checks in [source/game.asm](source/game.asm), two lines later in [reading-after.asm](reading-after.asm):

* 7083–7229 and 12639 connect the banked calendar search to game indices, month or round triplets and FINALS. Check score and schedule consumers at 8558 and 11062. [Calendar check](../analysis/c2/calendar_check.py) verifies all keys and packed values.
* 8140, 8797–8920, 11175–11317, 12644 and 14402 connect doubled game offsets, team counters, packed completion bits, real versus placeholder IDs and simulated scores. The alternate load is static. The known score callers bypass it.
* 1726 and 8165–8235 link the signed emblem steps to the staff roll, frame waits and both page flips. The [staff route](../analysis/d2/review.md) was artificial.
* 7535, 8689 and 13525 apply the inclusive rectangle counters at 32968. The ten-tile prompt, 25-tile score row and eight-by-eight portrait have different dimensions. At 32846–32894 direct and exchange loops both transfer one byte at width zero.
* 11784, 22851 and 31356 cover navigation table selection, signed shifts across four bytes and decimal percentage formatting. The detached returns at 8063, 18227, 21469, 21927, 28463, 30202 and 37826 have no assumed incoming edges.

Fresh [verification](verification.json) passed byte-identical for game.asm SHA-256 e50d6216ad16cf8d0016090fb39c2a9d995bf27ee61c32a79bac01e3454ae917 and original ROM SHA-256 e94ca84505098185858bfaac91e9f196052d3aa4b33e01927d6916c8bb22ce50. Refreshed the reading copy and checked it contains the complete source. See [remaining uncertainties](uncertainties.md).

## Final editorial acceptance · pass-002

Accepted after the [coordinator review](../analysis/progress.md). Reused prior reading checks. All 2,067 unit names appear at or within eleven lines of their cited anchors. No address suffixes or numeric direct transfers surfaced. [Round two comparisons](../analysis/redirect/r2/review.md) agree with the prompt, coordinate and camera boundaries. C0F4, 187BC–187BD and 1E177 remain structurally unknown. No pending editorial work.

Clarified menu initialization at source line 7598. Checked [refreshed listing](reading-after.asm) 26513–26596 for the X-controlled scan, Y wrap, target planes and last slot returned in ValueLo. Lines 35664–35853 show the retained limits, slow latch and left comparison taking priority when far limits overlap. Updated corresponding unit summaries without changing source line numbers.

[Audit](audit.json) passed all 1,314 regions and 2,067 units. Fresh [verification](verification.json) was byte-identical to the original ROM. Final game.asm SHA-256 655df0bbb9abdc63401d3ad0f29d4e3e8a16473b09653359277ba3c66a7cdfc1 supersedes the earlier handoff digest.
