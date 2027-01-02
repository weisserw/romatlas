# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · current-source review complete

Started from verified pass-001 with no inherited review. [Source](source/game.asm) covers all 5,481 decoded instructions (11,957 bytes), 53,594 classified non-code bytes and one explained unknown. The unchanged 113-region scaffold now holds 310 reviewed units with physical ranges and checked source locations. Header, four fixed PRG banks and four latch-selected CHR pages are included. All 65,552 bytes are represented. No current-source work deferred. Editorial acceptance remains pending.

Reviewed control flow, data consumers and shared scratch lifetimes against the instruction ledger and local image. The reading-copy check caught shared numeric values with different roles, including image offset versus page gap, and refined the RAM sprite headers, controller filtering, audio channel indices and score addends. The assembly labels the former AnimationFields range by its actual score lookup. No structural changes were made.

* [ScheduleTask](source/game.asm#L721) builds a status and RTS frame. [RunTasks](source/game.asm#L873) selects runnable slots, and [TickSleepers](source/game.asm#L630) handles underflow before wakeup.
* [QueueTerrainRow](source/game.asm#L2700) stages a split 32-tile run. [ResolveMapPage](source/game.asm#L2858) computes the 240-byte stride and [PaintAttribute](source/game.asm#L2977) updates the selected quadrant.
* [SpawnObjects](source/game.asm#L4664) converts the record index to a pointer, compares scroll, searches ten slots and distinguishes retry from consumption. [RunPattern](source/game.asm#L7962) explains subsequent movement and [AwardTypeScore](source/game.asm#L8452) traces decimal awards.
* [DrawHud](source/game.asm#L4820) builds three RAM definitions. [ExpandSprites](source/game.asm#L5111) follows image, geometry and mask pointers, clips signed offsets and advances OAM only for accepted parts.
* [LoadVoiceHeader](source/game.asm#L5466) sets up timed notes and commands. [AssignChannels](source/game.asm#L5678) prioritizes six voices over four outputs.

[Unknown and semantic limitations](uncertainties.md) include the redirect question for file [$5E03,$5E04). Classification remains 65,551 of 65,552. No extra replay or state edits. [Toolkit report](../analysis/toolkit-issues.md) retains one confirmed controller input schema issue with a workaround, no new issues or blockers.

[Verification](verification.json) returned byte_identical true for the edited source and after reading-copy repairs. Final game.asm SHA-256 5fc1e4d853304a5270a61379490a3f3ebf354baafba601a5ee9f37281e15df22, ROM 8daa50b1b717e5bee196c28f5f4c91962c5823c0239de3f32a1c92ec63090b5f. [Reading copy](reading-after.asm) refreshed. Baseline map and phase-one state compare equal to their workspace counterparts. Historical editing notes and retired recipe are local evidence only. Maintain the assembly directly.
