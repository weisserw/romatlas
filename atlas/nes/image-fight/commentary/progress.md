# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round one, first assembly batch. Converted all direct calls, jumps, branches, inline handler tables and vectors to symbols. Added RAM, hardware and bank-specific constants and documented stage progression, video updates, object pools, collision and audio. Byte-identical verification passed. Reviewing shorter handlers and data boundaries before the inventory update.

## Round one handoff

Completed the pass-001 readability pass over 744 regions including 40,704 code bytes and 221,456 data bytes. The 18,564 instruction starts have 2,364 routine and control-flow labels. Review contains 1,208 physical unit records split at scaffold boundaries for 687 named code entries and 165 data regions. The structural map and frozen source are unchanged. No unknown range remained in this input.

The second pass replaced terse descriptions, distinguished branch paths, added named display and bank constants, and revised individual data explanations. See DrawHull, ReadMusicToken, DispatchReport, RunStageSelector, ResolveSpriteList, ExpandStageBlocks and VerticalBlank in source/game.asm with source/symbols.inc. Physical and CPU contexts stay in review.json. Review covered all classified regions. Final editorial acceptance remains pending. See uncertainties.md for redirect checks and remaining semantic limits.

The intermediate and final commentary.py verify rebuilds were byte-identical. The final ROM SHA-256 is 316f5d957e0f672929570bd7f2f2a04eb9f39b11f587ca53b3c1a780c7252ce4. commentary.py read refreshed reading-after.asm. No toolkit issues found. The local Python editing aids target the first baseline only and are not a migration tool. Preserve source edits directly on later passes.

## Final editorial acceptance after r1-bank

[Editorial audit](editorial-audit.md) and [remaining uncertainties](uncertainties.md) supersede the first handoff. Corrected grade and movement aliases, table and branch names, stream words, object and motion records, controller bank aliases, stage two dictionary tail, bank seam and ending descriptions. No map or toolkit edits. The scaffold and all 1,242 source units independently cover the 262,160 bytes without a gap or overlap.

The toolkit commentary.py audit returned ok, editorial_audit and byte_identical true for 744 reviewed regions and 1,242 reviewed unit records, and refreshed reading-after.asm. Final game.asm SHA-256 cab809370823a79114bc5bac2e0f29405df6fbd46424a56fc39b82bd08f313cf and symbols.inc SHA-256 8a31e039a172aef037a395cbfcdac865ea1fee3438dd83b89401bb2219693614. ROM identity unchanged. No toolkit issues found.
