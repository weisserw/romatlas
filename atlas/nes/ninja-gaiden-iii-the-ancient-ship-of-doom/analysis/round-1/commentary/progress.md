# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round one review complete on pass-001

The initial pending status above is superseded. All 762 scaffold records reviewed, including notes on both unknown bytes. [Review inventory](review.json) has 603 named units in 1,076 physical segments so spanning routines retain the scaffold's execution contexts. [Source](source/game.asm) covers 25,330 code bytes in 11,642 instructions and 236,828 classified non-code bytes. No deferred current-source ranges. Final editorial acceptance remains pending.

Gameplay, stage and collision logic, animation and OAM, cinema, sound, mapper changes, interrupts, handler state machines and all data extents were read against the [pass evidence](../analysis/investigation.md). Examples include QueueMapColumns caching indices before changing windows, CallSceneCommand manufacturing a return address, and DispatchObject using carry for the upper table page. Eleven tables now directly encode named destinations including vectors and the split-byte table. All direct branches and calls are symbolic. The only raw memory operands preserve the five BIT overlaps.

[Limitations and redirect checks](uncertainties.md) distinguish mechanical names from uncertain game meanings. No supported classification change. Current-source readability is complete independently of the two remaining unknowns. [Verification](verification.json) freshly rebuilt byte-identical to input SHA-256 49846b57fee22ae0e3ad86db5b9220f5f78b94317316135cbd71f12de4fb6458. Source SHA-256 7ae16dfdfa637790b6eaa3c5b99fc0c92ff97c361ec9804cc34764d3bd145342. [Reading copy](reading-after.asm) refreshed after verification. Preserve this directory before a new baseline. The local analysis/r1 editor scripts are pass-specific working records, not a migration procedure.
