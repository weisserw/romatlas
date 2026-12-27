# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed on pass 001

Reviewed all 457 physical regions, including the three isolated unknowns. The 548 unit records cover 278 distinct named routines, blocks and structures split at the baseline boundaries. No current-source range remains pending. Editorial audit is reserved for final acceptance.

The source now names all direct branch and call destinations, hardware and RAM operands, course and object fields, controller masks and sound commands. The listing explains the race NMI, projection and movement, sprite clipping, script events, display updates, audio sequencer, banked menus and ending. The two RAM pages are shown as assembly at their destinations with the copied zero tail intact. Their mapped ROM role remains upload data. See [uncertainties](uncertainties.md) for the outstanding meanings and redirect IDs.

The first rebuild found that a reused symbolic value changed the initial race control byte. Distinct constants corrected the mismatch. Subsequent rebuilds including the [handoff verification](verification.json) passed byte-for-byte for all 131088 bytes, SHA-256 2a871d3205d176c810d57f8b3eab65842f53f73c296c57d010fd591a3a25ab58. The [reading copy](reading-after.asm) was refreshed after verification. The current source hash starts f4f6eb797dc9. Pass-specific transcription inputs in analysis/commentary1 are historical and should not be replayed over later source edits.
