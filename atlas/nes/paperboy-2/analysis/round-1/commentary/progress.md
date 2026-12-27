# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · current-source review complete

Reviewed the iNES header and all 32 physical PRG banks of pass-001. The [assembly](source/game.asm) names 350 routine and major control entries and the branch destinations throughout 18,940 instructions. The [inventory](review.json) covers 906 scaffold entries with 1,077 unit fragments split at evidence and storage boundaries. No classified ranges deferred. The three unknown bytes retain individual boundary notes. Final editorial review remains pending.

- Directory slots share map blocks. LoadMapDirectoryEntry sets up the counted pattern list, FlushVideo uses tile IDs for 16-byte pattern transfers and LocateMapTile skips the list to reach the cell grid.
- Type-indexed task and reaction vectors, banked inline records and CPU vectors use symbolic targets. Task fields distinguish the scheduler links, embedded sprite, private parameters and saved stack. ReadController, ThrowPaper, CheckRouteCodes and the report routines document control and progression.
- [Uncertainties and redirect checks](uncertainties.md) cover actor identity, shared storage, resource boundaries and the three isolated return-shaped bytes. The analysis editor scripts and tables are historical round-one working material. They are specific to this frozen baseline and should not be replayed over maintained source.

Repeated verified rebuilds during editing. The [handoff rebuild](verification.json) matched all 262,160 bytes with SHA-256 e3b4f8da2a2296d55f35dc8f75e84696345a0ef94e5413a92e3355f8e0713b6e. Refreshed [reading copy](reading-after.asm). No final audit or structural change.

### Scheduler editorial follow-up

Corrected StartStandardTask and its review summary. The wrapper supplies a result pointer and CreateTask requests 36 bytes. Named result destinations at the task creation sites, the resume frame and stack-size fields, delay and list arguments, task ring traversal and the paper flight continuation. Checked the associated path and rider setup aliases. Preserved all source label lines and review locations. Fresh verification matched the entire input and the reading copy was refreshed. The maintained assembly includes direct corrections after the historical editing scripts.

## Final acceptance

The [editorial review](editorial-audit.md) and [audit](audit.json) passed for 906 regions and 1,077 unit fragments. The audit rebuilt the source byte-identically and refreshed the reading copy. Three explained unknowns remain.
