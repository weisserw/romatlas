# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 in progress
Frozen pass-001. First coherent batch verified byte-identically with commentary.py verify (source 9224e32e). Source has notes on data, unknown gaps and PRG 0,2,4,7,8,30,31. Still to cover all Code entries in banks 9,10,13,16,25,26,27,28,29. Also check aliases and local branch wording, reading, review records and fresh verification across all banks before handoff. Editing inputs under scratch/annot.py, render.py, names, notes reconstruct edits on the fixed before/ only, so incorporate any further manual source changes into these before re-running. No review credit claimed yet.
Second batch 20802b14 verified byte-identically. Added banks 10,13 and 16 with packed dialogue, raster panel and audio sequence stages. Remaining Code in banks 9,25–29 plus the cross-cutting checks above.
Bank 9 bridge NMI, display transfers, cross-window calls, resource decoding and speaker logic added, verified c00c3891. Code remaining in banks 25–29 plus cross-cutting checks.
Verified 4fbf3376 after banks 25 and 26. Remaining Code in banks 27–29 plus cross-cutting checks.
Verified 73138bbd after banks 27 and 28. Remaining Code bank 29 plus cross-cutting checks.
All banks covered in initial naming and local explanation pass, 5c0ae7ac verified. Remaining named constants, control-flow check, reading and units.

## Round 1 current-source handoff

All pass-001 regions received current-source review. The source covers 50,743 code bytes (24,826 instructions) and 393,078 classified non-code bytes including the header and CHR. All 169 unclassified intervals have local boundary or lookup notes. Their 80,483 bytes remain unclassified. No map or state changes. The review scaffold retains each original execution view and physical offset. The 1,507 unit records split spanning code at physical scaffold boundaries. Some names recur across consecutive portions of the same routine.

The assembly uses named CPU operands and banked targets, RAM aliases for the two modes, object fields and packed-stream constants. In particular page seven supplies sprite DMA on the bridge and page two during away play. Each borrowed mapper window depends on its calling convention. A name for a lookup address identifies how it is used, without claiming that an entire adjacent range is a table. See uncertainties.md for open questions. The buildable source and included symbols are authoritative. Scratch scripts were editing aids for this frozen pass and must not be applied to a changed baseline or over later edits.

Fresh commentary.py verify passed with byte_identical true, source hashes d59d2449… and 39896e52… in verification.json. The ROM matched 62b471c69c2f18e5a20b5cbf51a77126c96986316781a790cff376ebf463a03c. Refreshed reading-after.asm with commentary.py read. The final editorial audit remains pending. No known current-source readability backlog remains. No new emulation or gameplay claims.

### Representative reading checks

| Buildable game.asm | reading-after.asm | Input, processing and effect |
|---|---|---|
| 1839 | 2767 | CallLowerPrg saves the bank, pushes a synthetic return, dispatches through the RAM word and restores the caller's mapping and results. |
| 2830, 2859 | 3758, 3787 | DecodeBridgeText consumes five-bit tokens across byte boundaries, handles alphabet prefixes and terminates page-two output on decoded zero. |
| 3601 | 4529 | ExpandResourceSlice separates the expanded skip distance from compressed run length, with distinct repeated and literal paths and a counted output bound. |
| 7810, 7886, 7905 | 8738, 8814, 8833 | MeasureDialogueLine preserves the bank and bit cursor for lookahead. DecodeDialogueGlyph reads four bits and extends the escape with five more. |
| 8260, 8316 | 9188, 9244 | DecodeTrack distinguishes waits from commands and notes. RepeatTrack applies the count before deciding whether to use the relative branch. |
| 10676 | 11604 | PlanetDistance compares two wrapped arcs and adds separately weighted sector components. |
| 14401, 17187, 17303 | 15329, 18115, 18231 | MaterializeParty alternates pages and beam parity. ChooseLandingParty prevents duplicate crew or two specialists and returns the decision in carry. |
| 22262, 22316, 22358 | 23190, 23244, 23286 | DecodeAccessInput collects five-bit alphabet ordinals and checks the six fields before committing the planet and progress flags. |
| 23118, 24196 | 24046, 25124 | DrawPicturePieces follows a frame directory into five-byte piece records. DrawPanelRectangle splits at the horizontal page boundary and packs each span independently. |
| 26566, 26887 | 27494, 27815 | ScrollRight moves the camera and schedules terrain updates. ReadMapColumn separates tile groups and palettes at a 128-byte map stride. |
| 29055, 29661, 29722 | 29983, 30589, 30650 | InterpretSpriteStream distinguishes literal lists, deltas and group filters, then integrates motion and commits the animation cursor. |
| 30082, 30103 | 31010, 31031 | MoveSpriteRows carries a Y comparison from bank 30 into TestReservedRow in bank 31, distinguishing reserved OAM slots from visible pieces. |
| 30845, 30884, 31141 | 31773, 31812, 32069 | ChooseContactSide minimizes penetration. DispatchContact installs the response word and tests the reciprocal contact. ReadActorOpcode chooses one of two word tables and patches the RAM jump. |

The expanded reading check led to corrections in keyboard row wrapping, scratch aliases for picture and dialogue decoding, the fixed-bank seam and several branch names. The pass covers the full current classification. It does not establish natural reachability of every handler or verify a complete playthrough.

Coordinator review identified a multi-entry exit miss whose old name implied carry clear. Both carry outcomes can miss a half-open bound. Replaced condition-derived names throughout with effect names, including SkipMissedExit at game.asm:31541 and reading-after.asm:32469. Added exit-coordinate and record aliases and refreshed unit references. Fresh verification and reading locations above reflect these corrections.
