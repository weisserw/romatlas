# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 pass-001 prepared and verified. Address-keyed notes under analysis/c1 cover page 0 code and all fixed code. Pending page 5 and 6, RAM and constant integration, data review, assembly edits and final verification. D1-Returns remains open as detailed in analysis/investigation.md.

Round 1 notes now span the remaining executable pages 5 and 6, individual data structures and all five gaps in analysis/c1. Pending integration into source, review inventory and verification.

## Round 1 handoff, pass-001

All 876 scaffold regions reviewed, including five explained single-byte ambiguities. [Inventory](review.json) retains the original scaffold and 1,067 unit fragments across structural and provenance boundaries. Review includes all 21,220 code bytes and all 109,863 data bytes including the header and fill. The listing identifies 391 routine, handler and alternate entry starts and resolves the branches using page-specific labels. Branch destinations and direct memory references use symbols, with scene-specific aliases, named masks and numeric tuning values. Inline tables now use handler words. Larger pools retain local binary references with directory, format and consumer notes. Editorial audit remains pending for the coordinator.

[Buildable listing](source/game.asm) and [reading copy](reading-after.asm) were checked after integration. The reading copy adds two header lines. Representative reading-copy lines follow.

- 418 and 560, BuildMissionSprites and EmitSpriteGroup. Mission bias, nested directories, OAM capacity, packed signed Y, omitted attributes, merge and horizontal rejection.
- 1689, 2471 and 3371, ProjectActor, RunMotionScript and LookupHeading. Depth multiplication, bank correction and clipping, four-byte command flow, scaled angle lookup and quadrant reflection.
- 4612 and 4757, ReadWaveRecord and InitActorFields. Carry through page selection, special tags, placement coordinates and durability.
- 5766, 7024 and 9567, RunTanker, RunApproach and FlyApproach. Timed dispatch, forced controls, phase-driven transfer and runway packet count, trajectory and landing grade.
- 8256, 8367, 8762 and 9233, TickVoice, ReadAudioToken, DecodeNoteLength and SelectCueVoice. Voice selection, phrase cursor, loop and duration, envelope and timer writes.
- 13083, 13194, 13300 and 13317, QueueTransfers, BufferPpuRuns, DeferBufferedRun and StartTransferStream. Reverse stream index, atomic run budget, patched length and destination, resumption and redirect.
- 15697 and 15803, VerticalBlank and RestoreNestedPage. DMA, video list ownership, rendering delay and split, page-zero sprite call and nested audio restoration.

Reading-copy repairs included distinguishing homing turn step from motion cursor, landing and ending aliases from docking controls, gun fractions from target parameters, APU hardware groups from pulse-specific writes, and explaining four mission preset tails. [Uncertainties](uncertainties.md) tracks D1-Returns and narrower semantic limits. Static review of the common page-five indicator preset identified six bytes at CPU $8F0C through $8F11 loaded for slot 23, consistent with the existing data region. No reclassification. No additional gameplay run required.

The frozen map and state still match their live inputs, SHA-256 ff878c12aadb61bb555112a2a0c259db568c3830c23703797295381548ae4c0f. [Fresh verification](verification.json) succeeded byte-identically, ROM SHA-256 2b13af6da7b28566166b5ddd94dca39ce763c28ce7686b9eac25d3b721cb8cc1, source SHA-256 3858d280baff854b8cb577e27419ff294edcb86410a9a87257b25f02893c13ad. Reading copy refreshed. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.

The files under analysis/c1 are local working records tied to this exact frozen baseline. Do not replay their one-time integration over later edits. Continue from the maintained source and review inventory.

## Final acceptance, pass-001

[Editorial review](editorial-audit.md) and [final audit](audit.json) passed for 876 entries and 1,067 units. The refreshed reading copy matches the verified listing. Five structural gaps remain as documented.
