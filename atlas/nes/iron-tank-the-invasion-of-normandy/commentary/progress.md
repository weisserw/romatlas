# Commentary progress

The verified baseline was prepared before round 1 review. Final acceptance is recorded below.

## Round 1 handoff

Pass-001 reviewed across all 599 regions, 9,732 instructions and all data, text, fill and CHR regions. The [inventory](review.json) has 525 distinct named units in 830 physical pieces. Code pieces cover their enclosing regions and all review locations resolve. No deferred ranges, unknown bytes or redirect lead IDs. Editorial audit pending.

[Source](source/game.asm) now explains [cue dispatch](source/game.asm#L726), [template masks](source/game.asm#L3091), [signed sprite clipping](source/game.asm#L3710), [motion decoding](source/game.asm#L11272) and [NMI transfer ordering](source/game.asm#L13264), among other routines. RAM aliases distinguish shared scratch, object records, audio state and hardware. [Uncertainties](uncertainties.md) preserve the static-only epilogue and mixed-data limits. Helper scripts here record the initial annotation pass against the frozen baseline. Do not rerun them over subsequent edits.

[Fresh verification](verification.json) byte-identical, SHA-256 80765b085166240a2635a120ae6fc641011b44d49f2d3d96624ed3f507193f8c. [Reading copy](reading-after.asm) refreshed. This completes source readability independently of structural and editorial acceptance.

## Final editorial acceptance after r1-iron

Unchanged pass-001. Reused the full review and corrected bank selectors, slot and controller constants, shared temporary names, branch destinations, the terrain RAM page calculation and companion pool sizes. Added the confirmed [spawn chain](source/game.asm#L9814) and [password arithmetic](source/game.asm#L14543) from [redirect](../analysis/redirect/r1-iron/notes.md). The assisted encounter illustrates the dispatch path without settling boss identity. Source locations in the review and handoff now follow the edited listing. Earlier research line numbers refer to the pre-editorial copy.

[Final audit](audit.json) passed all 599 regions and 830 unit records. Byte-identical SHA-256 80765b085166240a2635a120ae6fc641011b44d49f2d3d96624ed3f507193f8c. The refreshed [reading copy](reading-after.asm) contains the full edited source. No deferred ranges or new leads.
