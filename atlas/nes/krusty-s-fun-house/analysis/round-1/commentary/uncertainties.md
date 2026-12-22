# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 redirect questions

* PRG21 $A00C/$A00F are called by PRG30 $9F45/$9F52 with music bank selected. Check entry jumps against the two pulse effect structures and the analogous noise loader at $AA6F. Bound the song directory by tracing song requests, and check pointer pairs and zero list terminators against the four music readers.
* PRG30 $858C dispatches by type through low/high tables and R7 bank, via PRG31 $FAC7. Inspect the domain against the adjacent animation and sprite tables. PRG12 $A3C8 also uses this trampoline with a saved state pointer, so treat its callers separately. Check post-call returns and embedded argument boundaries before extending either flow.
* PRG11 $DA44 reads a six-byte descriptor with three frame-indexed streams. Test dimensions against row strides and the short sprite special case before assigning extents to the switched records.

Round 1 physical anchors in source/game.asm (half-open file offsets)

* PRG21 $2A019–$2A022 precedes NoiseEntry at line 6672. Distinguish the three possible slots individually. StartSong at line 6677 gives the nine-byte directory stride.
* DispatchObject at line 9095 ($3C59C) calls JumpToHandler at line 13479 ($3FAD7). PRG30 $3C431–$3C581 contains several candidate parallel tables. Check whether every indexed kind needs a handler and which fields are shared before claiming any entire table.
* ReadSpriteDescriptor at line 4108 ($17A54). Compare the PRG11 directory with the PRG4 directory and repeated groups. PRG27 has long runs around $40 and a switch reference, but the playback format remains open. The room tail groups after verified grids have local pointers and repeated records, with no common subtable split established.
