# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Frozen pass-001 prepared and verified. Inspected the instruction list and data consumers across all banks. Routine notes in analysis/c1/notes are keyed by physical start. Structural questions in uncertainties.md. Still pending application, inventory and verification for [0,262160).

## Round 1 current-source handoff

Completed physical [0,262160) against pass-001. All 711 original entries reviewed including 45 explained unknown intervals. The 827 unit slices represent 440 named routines and structures across scaffold boundaries. All 9628 classified instructions (21910 bytes) and 236017 classified non-code bytes covered. No readability ranges deferred. Classification stays at 257927 bytes with 4233 unresolved. Editorial audit pending for final acceptance.

* [0,0x12010) Header, sample and map spans and screen descriptor readback. Distinguish CPU and PPU sources.
* [0x12010,0x1a010) Puzzle pools, packet expansion, movement and gravity, player and camera, area nodes, title and arithmetic modes. Node and contact overlays use distinct names.
* [0x1a010,0x1c010) Audio sequencer, modulation and APU registers, encoded text, scripted scenes and ending.
* [0x1c010,0x20010) Stage streaming, IRQ splits, actor arrays and collisions, DAC timing, animation, mapper guard, modes and script handlers. CPU aliases follow execution origins. The numeric puzzle call is left explicit pending resolution.
* [0x20010,0x40010) CHR storage including possible nonvisual payloads. Individual assets and detailed formats remain uncertain.

See uncertainties.md for bounded structural questions and ../analysis/d1/gaps.json for the exact residual intervals. Changes reside in source/game.asm and source/symbols.inc. review.json locations are relative to source/. ../analysis/c1 contains local first pass editing aids, not a regeneration path for later rounds. Preserve this reviewed source and its dependencies on baseline changes.

Fresh verified byte identical after symbol and inventory revisions, SHA256 d59b3a0f87643d55878e232a1981455a9a039328bdb9a29ac4e848c5187f9dac. See ../analysis/c1/verification.json. Reading copy refreshed via commentary.py read. Disk 22 GiB free and no scratch directory. No toolkit issues encountered.
