# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2, pass-002b

Both baselines changed. The complete previous commentary is preserved in [round 1](../analysis/round-1/commentary/). Checked all 5,472 earlier instructions against matching physical offsets and CPU views before carrying names, prose and reviews forward. All 269 previous unit names remain represented. Updated their dependencies and source locations against the fresh baseline.

Reviewed all 790 entries, including 705 code ranges with 10,439 instructions, 84 classified non-code ranges and one unknown byte with a boundary note. The inventory has 662 distinct named units. Direct control flow and ten word tables now use named destinations, including the 196 actor entries. Examples include RequestObjectSlot, TickPairPause, DrawSceneRectangle, DrawSoundActors and BeginNoteRepeat. Separated overlapping title, actor, audio and scene fields. See [uncertainties](uncertainties.md) for remaining meanings and the open byte. No classified ranges deferred. Final editorial acceptance is pending.

The first rebuild caught a scratch alias reused at two offsets. After separating it and checking alias values, fresh verification matched the input SHA-256 289cc703bdd1b26c4bb2d28e50f3e526427e90fea16344230942cf2595eaf9a6. [Verification](../analysis/pass-002b-commentary-verification.json) and [reading copy](reading-after.asm) refreshed. The source in source/game.asm is authoritative. Local helper scripts and inventories are historical pass-specific working files.

## Final editorial acceptance after r2a

[Final review](editorial-audit.md) and [audit](audit.json) completed for unchanged pass-002b. Corrected the two actor-state references to the shared return at $FB61, the discarded sound title read at $DDA2 and overlapping menu and audio names. Added eleven shared routine entries. All 790 regions and 1,109 unit slices across 673 names reviewed. No editorial items pending. The fresh rebuild matched input SHA-256 289cc703bdd1b26c4bb2d28e50f3e526427e90fea16344230942cf2595eaf9a6. Confirmed the refreshed reading copy contains the exact source between its wrapper lines. The earlier commentary verification describes the prior source version. Use audit.json for the accepted version. Physical $1DDB2 remains unknown.
