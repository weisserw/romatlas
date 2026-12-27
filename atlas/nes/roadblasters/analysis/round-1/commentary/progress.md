# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

### First pass in progress

Reviewed the control flow from ranking entry through the selection builder. Staged 637 target names with routine notes in analysis/cedits, RAM roles in analysis/cram and additional data interpretations in analysis/cdata. The code review distinguishes collision tests in pair six from fixed-bank projection and identifies both menu nametable copies. Application to the editable source, review links and verification remain pending across the full image.

### Round 1 completed on pass-001

The [source](source/game.asm) and [symbol definitions](source/symbols.inc) cover all 10,426 instructions, PRG data, iNES header and 32 physical CHR pages. The [review inventory](review.json) covers all 496 scaffold entries and 262,160 bytes. Its 617 in-region records represent 375 distinct units, comprising 220 code routines or significant blocks and 155 data structures or subdivisions. No pending current-source ranges remain. The original phase-one labels and provenance remain frozen for comparison.

- Checked direct calls against effective PRG pairs, named all 637 flow targets, and expressed the dispatch tables as words referencing handlers. NMI and synthetic RTS destinations use label expressions. Named memory operands cover hardware, shared scratch aliases, shadow buffers and sixteen-slot object arrays. In the final listing no raw numeric branch, call or memory operand remains.
- Traced the 110-row raster pipeline, separate collision checks, projected object placement and the lane delivery script. Identified both the route menu and alternate nametable copies. Examined the text and record formats, CHR tile counts, and the sample bank caveat in [uncertainties](uncertainties.md).
- Verified after source batches and again after correcting OAM field expressions and decimal place names. The [fresh rebuild](verification.json) matched every byte of SHA-256 38c3d949c70b20f1d24ab6e7e1e5775e64a12aa6c1a8efe23acad5414aa5ca24. Refreshed [reading-after.asm](reading-after.asm) and checked the expanded include and every review label link with analysis/ccheck.py. The map and phase state still match the frozen baseline.
- Historical staging files in analysis beginning with cnotes, cfinish, cdata, cedits, cram, clinks, cunits and creview are working records of the initial pass. They precede final in-place changes and must not be reapplied over maintained source.

Editorial audit remains pending for final acceptance. No current-source review gap or new structural question requires another commentary batch.
