# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001 commentary complete

Reviewed all 131,088 bytes, 20,460 code and 110,628 other, with no deferred physical range. The [inventory](review.json) retains 624 scaffold entries. Its 556 distinct physical units include structures and grouped routines. Shared units recur where a routine crosses provenance boundaries. Final editorial audit remains pending. No classification, ROM or toolkit changes.

The [source](source/game.asm) defines 16 KiB page origins and names the RAM columns, their context-dependent aliases, register ports, masks, direct targets and dispatch entries. The physical 8 KiB context appears at each page boundary. Page seven leaves switched banks unspecified until a caller selects a page. Preserved separate page-five and page-six code at CPU $8000. Reused the data boundary and consumer checks in [the investigation](../analysis/investigation.md) and [classification work](../analysis/d1/classify.py). See [uncertainties](uncertainties.md) for remaining meanings and timing questions.

Checked the refreshed [reading copy](reading-after.asm) and realigned stage comments, including the style directory and terrain indexing. Representative paths in the current source follow.

* [Object dispatch](source/game.asm#L500) selects slots and indexes symbolic handler words. [Core setup](source/game.asm#L730) attempts ten reservations and checks the shared survivor count before requesting the ending.
* [Sprite expansion](source/game.asm#L6235) resolves frame, offset and style directories, sign-extends and clips coordinates and advances OAM only for emitted pieces.
* [NMI write slicing](source/game.asm#L6681) tests the allowance after a byte, adjusts the destination for a partially sent run and writes a replacement header into consumed space.
* [Checkpoint loading](source/game.asm#L9322) seeks two streams at different pages. [Spawn processing](source/game.asm#L9612) and [near events](source/game.asm#L9694) interpret the five-byte records.
* [Strip building](source/game.asm#L11426) uses [layout selection](source/game.asm#L11508) and [quadrant merging](source/game.asm#L11682) to prepare one tile row and matching attribute edits for the interrupt.
* [Voice processing](source/game.asm#L12077) reads a four-byte header, steps duration, separates pitches from commands and prioritizes register writes. [Player terrain checks](source/game.asm#L13574) compare probes before committing movement.

Baseline preparation verified identical. The first integration found duplicate labels, corrected before the first successful complete rebuild. Subsequent refinements and the final [verification](verification.json) passed. Source SHA256 32328f67f19017aee82b6828e7282c4cd366a326b79de7cd04d5260f8ccc8b77, ROM SHA256 da3e007e38d9895dcb76f87a760d4834536e91b8bdb4dafeb8d7cd5bfe14856c. All 9,337 instructions remain represented in the refreshed reading copy. [Toolkit report](../analysis/toolkit-issues.md) retains one confirmed input mismatch NES-1, with no blocker or new finding. The local analysis/c1 helpers record the initial editing pass. Source is maintained independently and later edits should preserve it.
