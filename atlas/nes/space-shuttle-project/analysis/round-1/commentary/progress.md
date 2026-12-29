# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current source reviewed

The frozen map and state both match the live checkpoint (c544b05606b10593bf16663388a3e801fe0c465962eeacd561ba51598a84efc4). All 342 physical regions in [review.json](review.json) have source locations and summaries. The 684 unit records split at region boundaries and cover 262160 bytes without a gap. Every classified byte was included, comprising 33060 code and 229097 other bytes. The one unresolved three-byte interval has an explanation in [source](source/game.asm#L1784). No deferred readability ranges. Editorial acceptance remains pending.

The [listing](source/game.asm) names direct control transfers, all memory operands, mapper and PPU ports, phase overlays, action masks and transfer modes. Small literal counts, coordinates, colors, tile choices and timing values often remain numeric. Examples include [score dispatch](source/game.asm#L1086), [preset priority](source/game.asm#L3458), [station geometry](source/game.asm#L7296), [boarding](source/game.asm#L9958), [continuation generation](source/game.asm#L14332), [procedure entry](source/game.asm#L14711) and [half-page uploads](source/game.asm#L15967). The [working notes and editing helpers](../analysis/c1/) index the frozen baseline only. Use the maintained source and inventory as authoritative on subsequent rounds. No new emulator routes or structural edits.

The first assembly check identified duplicate definitions for storage labels and CPU aliases. Separating those namespaces produced a byte-identical build. Further checks corrected accidental immediate-name matches and refined task-specific RAM names. [Fresh verification](verification.json) rebuilt source 27bc1d357d428ee0972984f7d16af6818459e3d54f89caa4011792c81a4efccb to the exact original 0201456de72cc611d9143557b75e6a584336cb34d12be8dbe37301d4f2752b20. [Reading copy](reading-after.asm) refreshed afterward. See [remaining questions](uncertainties.md) and [toolkit report](../analysis/toolkit-issues.md). No toolkit issues found.
