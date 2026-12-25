# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001b complete for current source

The baseline and frozen phase-one state match the workspace map and state. The new [assembly](source/game.asm) covers reset and NMI, task switching, page calls, PPU queues and graphics, controls and clocks, team records and menus, play selection, roster placement, scrolling, motion, pass targeting, contact, scoring, animation and APU streams. CallTickPose and StreamField distinguish different page entries at the same CPU address. ReadPlayChord combines directions with A and B. YardsToGo measures six field units per yard. Local aliases distinguish overlapping scratch work in these subsystems.

[Review](review.json) contains 99 scaffold entries and 504 contiguous reviewed units including 395 code units and six explained unknowns. A local check validated each source line against the start of its summary and each unit boundary against the full physical partition. No current-source ranges deferred. See [uncertainties](uncertainties.md) for semantic limits and redirect questions. No new runtime inputs or map annotations. Final editorial acceptance remains pending.

The first edit batch [rebuilt identically](../analysis/commentary-r1-initial-verification.json). A second pass refined wrappers, scene pointers, palette subdivisions and shared RAM names. [Final verification](verification.json) produced SHA256 ea7a2542ae3abfae08453eeb602c25a9d57f92f1ca5360d49d7db88bf6853231. [Reading copy](reading-after.asm) refreshed. The analysis/c* commentary authoring scripts and lists are pass-specific working records. Do not replay over later edits.
