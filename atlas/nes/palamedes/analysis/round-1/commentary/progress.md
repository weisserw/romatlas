# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 completed current-source review

Prepared once from the frozen map and state (both match the current copies, SHA256 665df906f8c1e7fd5e2a686a244692531fd4dd9132b5a470b6c2b9aeb0e5ab9b). Reviewed the entire physical interval [0,65552), including all 431 classified regions and one explanatory unknown entry. [Inventory](review.json) has 538 commented divisions recorded as 715 pieces across the 432 scaffold entries. Repeated names indicate a split at evidence boundaries. Editorial audit remains pending. No readability backlog.

Traced 6,535 instruction starts through the dispatcher lists, direct targets, mirrored CPU strategies and object arrays. Compared both planner copies including side-specific board and hand origins. Documented six-column indexing, hand awards, timer-driven scenes, NMI reentry, queued PPU transfers, mapper writes, interrupting pulse effects and stream commands. Expanded all 27 inline tables to symbolic words. Data references remain local. Details and the redirect question are in [uncertainties](uncertainties.md). The pass-specific work notes and scripts here correspond only to this frozen input. Preserve source/game.asm as the edited master.

The first local conversion needed explicit CPU origins for ROM data. After correcting that, the first complete batch verified, then a second pass distinguished shared constant values, array fields and the envelope overlap. Final [verify](verification.json) returned byte_identical true for the whole cartridge, source SHA256 b3531666b7f2f6fb7be8f69495d68f682fbba20fc95a1f2f64ac2fc393ac1280. Refreshed [reading copy](reading-after.asm). No toolkit issues found.

## Round 1 • final editorial acceptance

[Audit](audit.json) passed on pass-001 with all 432 regions and 715 unit pieces reviewed, byte-identical rebuild and refreshed [reading copy](reading-after.asm). Existing source line references preserved. Checked unit labels and numeric suffixes. Clarified X as a zero-page address for the score, timer and audio helpers, including all three CursorLo callers. Named the bracket scratch array RoundEntrants. No pending editorial gaps.

[Redirect review](../analysis/redirect/r1/handoff.md) leaves D1-E64E unknown at file $665E. Classification remains incomplete at 65,551 of 65,552 bytes. Stream overlap, sample extents and scene details remain as documented in [uncertainties](uncertainties.md).
