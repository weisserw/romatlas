# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

### C1 · Final boss extra spawn

In fixed bank 15, [RequestPhaseActor](source/game.asm#L15332) at CPU $E810 checks the transformed-player counter in the second phase. At $E816 it constructs $E864 in $7E/$7F and calls [SpawnActor](source/game.asm#L14629). This split pointer was invisible to the contiguous-word search. The free-slot branch [DecodeActorSpawn](source/game.asm#L14653) reads offsets 0, 1 and 2 only, with optional camera adjustment to the first value. The [unknown interval](source/game.asm#L15391) at physical $1E874–77 begins with a plausible triple ($78,$48,$20). In arena mode type $20 doubles to $40, indexing [BossDirectory](source/game.asm#L15565) at CPU $EF63, where the word is $F0E9. Verify that template and its nested script pointers against the 18-byte template consumer and compare with adjacent types. A bounded alternative is to branch the existing second-phase replay with a transformed player, a free record and a fresh ordinal, then check the actual reads and record writes. A duplicate ordinal or full pool would skip the reads.

The fourth byte is zero. [SeedBossRoster](source/game.asm#L12748) in fixed bank 14 checks the next X after advancing three bytes and could explain this format, although the direct call from $E810 never walks a list. Compare single-entry rosters, the adjacent routine boundaries and any other split references. Consider the triple separately from the possible terminator.

### Other limitations

[Three equal bytes](source/game.asm#L15478) at physical $1E904–06 remain between a carry-set return and the stage flags. No direct entry was evident. Check biased indices and split pointers separately from the extra spawn. Background and audio bank tails include recurring or sparse rows whose individual uses remain uncertain after checking references, repeated formats and transfer loops. Form numbers describe control paths without assigning unsupported animal names. Static routines such as the linked trail drawer and alternate continue screen have matching field and control contracts but no demonstrated ordinary caller here. Source labels are CPU aliases in the indicated windows, including direction vectors split between banks 12 and 13. The two fixed code pages read for burst scatter remain code.
