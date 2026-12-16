# Round 2 commentary complete

The map and internal state changed together. Preserved the [entire first round](../analysis/round-1/commentary/) before preparing pass-002. [Refresh](refresh2.py) compared physical boundaries, classifications, views, evidence and generated instructions or data before carrying forward prose and relocating source references. Thirty entries were reassessed directly, including the unknown. The [inventory check](check2.py) confirms 300 reviewed entries covering 131088 bytes, 410 unit records, 6840 instructions and 776 distinct named direct destinations. No current-source range deferred. Final editorial audit remains pending.

The [listing](source/game.asm) and [symbols](source/symbols.inc) now distinguish the four spare returns and SkipResultCue, shared music curves and event tails, effect record fields, board palettes, logo dimensions and tile indices, paired shape threshold and checkpoint levels. Corrected ApplyPositiveAward because CMP tests A even after X loads GameType. The comparison with two cannot exclude Game C. Exit masks and score pointers now use existing symbols.

The configured verifier [rebuilt byte-identically](verification.json) with SHA-256 4ba0e34844b780a354b53495205832565402b6e9a9be6e6564d6e5191ba93ab2. [Reading copy](reading-after.asm) refreshed. Both frozen inputs match their current counterparts. [Uncertainties](uncertainties.md) remain separate from readability. The refresh helper records this transition only and would overwrite subsequent source edits.

## Final editorial acceptance after redirect 2

The unchanged pass-002 map and internal state match the frozen copies. The [rejection review](../analysis/redirect/r002-boundary/results.md) leaves physical $11951 unknown. Classification is incomplete at 131087 of 131088 bytes. All currently classified source and the explanatory boundary note are accepted.

Checked direct calls against unit names, code coverage within each region, source locations, scratch aliases, non-immediate operands and the edited tables against their readers. Replaced repeated text descriptions with the layouts and uses of each group. Clarified table formats, record lengths and editor bounds. The initials editor starts with symbol $1C, which maps to visible tile $28. The blank is $1A. The removal mask can read $07 again at CPU $EE4A when X wraps. No outstanding editorial findings.

[Final audit](audit.json) passed for 300 entries and 410 unit records. Its [fresh rebuild](verification.json) matched all 131088 bytes and it refreshed the [reading copy](reading-after.asm). The earlier transition script predates this final edit and must not be rerun over accepted source.
