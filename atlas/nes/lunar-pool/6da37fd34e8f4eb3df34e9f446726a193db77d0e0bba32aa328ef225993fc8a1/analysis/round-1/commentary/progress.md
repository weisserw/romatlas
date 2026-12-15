# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary handoff

Prepared once from pass-001c and preserved the frozen baseline. Reviewed all 157 regions, 5,478 instructions and all non-code blocks. There are no deferred ranges or unknown gaps. [Review inventory](review.json) has 391 reviewed units, including interrupt paths, stream handlers, geometry and programs, CHR structures and the CPU helpers. Physical unit intervals cover all 24,592 bytes and each unit source line was checked against its label. Editorial acceptance remains pending for the coordinator.

[Buildable source](source/game.asm) uses upper NROM aliases, separate CHR origins, named branch destinations, phase-specific RAM fields and hardware and gameplay constants. The two RTS dispatch tables and interrupt vectors refer directly to their handlers. The board directory names all thirty layouts with record counts checked against adjacent starts. Sound requests point to sixteen labeled programs. See [uncertainties](uncertainties.md) for the isolated collision call, sound commands, rack tail, mask helper and static options and round-skip checks.

An initial local rebuild caught incorrect offsets for the second through fourth OAM entries. Corrected the field offsets, reverified and refreshed the [reading copy](reading-after.asm). [Final verification](verification.json) is byte-identical, ROM SHA-256 6da37fd34e8f4eb3df34e9f446726a193db77d0e0bba32aa328ef225993fc8a1. No edits to input, classification or toolkit. No toolkit issues found.
