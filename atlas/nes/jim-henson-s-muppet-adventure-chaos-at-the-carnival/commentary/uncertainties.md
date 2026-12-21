# Commentary uncertainties

Round 2 (pass-002). Investigated limitations are recorded per area in notes/*.md
("Unresolved meanings" / open questions): fixed.md, menu.md, car.md, river.md, maze.md,
space.md, cave.md. Round-1 versions are archived in analysis/round-1/commentary/.

Cross-cutting:
- Object/type role names in every stage are inferred from handler code and stay tentative
  unless the source says otherwise.
- "Unreferenced" code/data means no JSR/JMP operand, list word, indexed read or immediate
  pointer pair was found in the pair + fixed banks; it is static-only, not proven dead.
- Lone $60 bytes after a terminator are Code (unreachable RTS, medium confidence, lead
  L014 rule); between data objects they are Data. Both are noted in place.
- Settled by redirect r2-a (lead L018, applied at final acceptance):
  - stageIndex 6 is written by the cave ending (Cave_PlayerEndingWait).
  - Start ends the NEWS FLASH crawl (runtime-confirmed; round-1 note was a TK-005 artifact).
  - unreadParamA/B and nmiFlags bits 4/5 have no reader in any addressing mode
    (absolute, zero page, indexed, indirect); every nmiFlags read tests bit 0, 1, 3, 6 or 7.
  - Push boss: nudge first on the 256th strike, then every strike; the defeat is the
    post-strike slide past world X $C0 (seen after a forced strike).
  - Maze final level: Maze_CtrlWaitClear is the level link; level $1E item cells and the
    final-key path were observed from an edited start.
  - Space charger hover is 256 frames via $0258 (runtime-confirmed); the goal init uses
    the same pattern (static).
  - DPCM records 0, 4 and 6 are never selected (record 6 overlaps code at $D000); music ids
    7, 9 and 13-19 have no starter; SFX type 9 is never started; slots 0 and 2 unused.
  - Cave sprite layouts $AAF6 and $AAE3 are referenced; 11 records stay unreferenced.
- Still static-only: Space_GoalJitterPosition writes $0410; SfxLoadEnvelope takes the
  frame count from the first record only; only 6 of 7 type-15 SFX records play;
  SfxType12/13 INC of write-only SQ2_HI (hardware open-bus effect uncertain).
- Not observed: a natural (unedited) push-boss or final-boss strike; reaching the maze
  final level and space chargers without edits. Reachability only; no claim depends on it.
