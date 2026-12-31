# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round one, batch one

Verified byte-identical after naming resident, audio, stage drawing and sprite pages and the early play loop. Review saved for header and PRG pages 1, 2, 4, 5, 6, 7 plus CHR. Remaining review scope physical $10–400F and $C010–1000F. Notes through CPU $8C7E on page zero staged. Continue analysis/c1 annotations, apply.py and verify again. The two redirect questions are unchanged from analysis/d1/evidence.md.

## Round one, current-source handoff

Completed the remaining physical $10–400F and $C010–1000F review and cross-checked the full [reading copy](reading-after.asm). All 1,037 [inventory entries](review.json) reviewed, including 771 code fragments and two explained unknowns, with 1,823 unit records split at physical region boundaries. Scope is 26,069 code bytes and 236,085 classified non-code bytes. Six bytes remain structurally unresolved. No classified commentary ranges deferred. Editorial acceptance remains pending.

The [buildable source](source/game.asm) uses [shared and role-specific symbols](source/symbols.inc) for CPU RAM, registers, fields, pages, selections and constants. The listing groups 16 KiB MMC1 pages. Execution views in the inventory preserve effective 8 KiB physical indices. All 25 BIT overlaps have alternate labels and mnemonic explanations. Inline service bytes, vector lists, wave records and action tables now refer to their named targets. No numeric direct branch destinations remain. Initial linker errors from data labels lacking CPU origins and conflicting alias names were resolved in the working source.

### Representative reading checks

* [PlayFrame](source/game.asm#L177), [WaveRecords](source/game.asm#L1646) and [NextWave](source/game.asm#L2680) connect frame scheduling to the five-byte record cursor, stacked handlers, remaining quota and colors.
* [ActorReturnTargets](source/game.asm#L2772) separates update and collision paths. [StepToward](source/game.asm#L5666) and [LateStep](source/game.asm#L13769) test each axis and return the accepted count, including a decrement concealed by BIT. [TestContact](source/game.asm#L6559) computes mirrored bounds, rejects depth and extension mismatches and reports the first overlap.
* [PrepareCell](source/game.asm#L7855) doubles the index, wraps at 192, derives tile and quadrant fields and stages a PPU update. [ComposeSprite](source/game.asm#L8191) decodes pose and mirroring, chooses traversal order and clips pieces before DMA.
* [RankPlayer](source/game.asm#L8977) compares six digits before grid entry, shifts records and recomputes the checksum. [InlineScreen](source/game.asm#L10001) consumes the stacked return, decodes immediate or paced output and dispatches six commands. [SetQuadrant](source/game.asm#L10175) merges just the selected color pair.
* [PulseOneTick](source/game.asm#L14408) resolves commands, pitch, duration, envelope and modulation. [InvokeService](source/game.asm#L17728) accounts for the selector in the stacked return and resolves the [bank directory](source/game.asm#L18421) before restoring the saved page.

After these checks, scratch names were separated for ranking, map probes, axis counts, projectiles and sprite pass order. Wave and action vectors were checked against their exact stored target-minus-one values by assembly. Fresh [verification](verification.json) passed with SHA-256 c65f415b9d47fe341b17f7046152c648d5f1bd91b46df4d9e091f532daf6f14c. The reading copy was refreshed. Both map and internal state match the frozen baseline. See [uncertainties](uncertainties.md) for redirect questions and [toolkit issues](../analysis/toolkit-issues.md) for the one nonblocking missing feature. No toolkit changes or final audit.
