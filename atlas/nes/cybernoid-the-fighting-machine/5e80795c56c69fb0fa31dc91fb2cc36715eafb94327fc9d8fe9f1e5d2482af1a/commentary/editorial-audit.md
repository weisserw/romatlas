# Final editorial audit (round 3, final acceptance)

Baseline: pass-002 (maps/current.json = analysis/state.json, unchanged since round-2 commentary), so
commentary/source was resumed, not re-prepared. Whole-ROM classification (100.00%, 0 unknown) is a
separate gate and is not asserted by this audit.

## Scope
- All 500 scaffold entries and 600 units in review.json (599 carried + Block70Header). Per prompt.md,
  valid round-2 reviews were reused; no whole-source reread. Material was revisited where the round-2
  redirect (analysis/handoffs/round-02-redirect.md, F1-F5, notes C1-C7) changed the evidence, plus a
  targeted scan for stale names, unresolved-lead wording, generic labels and TODO markers.
- Pre-check (analysis/redirect/r02-a01-followup/): 4132 executed PRG opcode addresses from title,
  gameplay, room transition, level-3 teleporter/level end and ending replays; 0 in non-Code regions,
  0 mid-instruction.

## Findings fixed
1. Contradictory/misleading names (C2): the "ship death" symbols drove the level-exit teleport, not
   player death (ordinary death is ShipBreakupFlag/UpdateShipBreakup). Renamed consistently in all
   uses: LevelWarpTimer, LevelTallyFlag, LevelWarpArrived, LevelWarpEnterEndRoom, StartNextLevel,
   LevelWarp_ContinueMove, SfxWarpNoise, LevelIndex, NextLevelStartX/Y and local labels; 15 headers and
   4 RAM comments rewritten (death/respawn/alive wording removed where it referred to the warp).
2. Stale uncertainty (C1): "off-by-one not resolved (L007)" and "how a level-end room is left is
   unresolved" replaced by the resolved indexing rule (entry N-1 = visible room N, next room pre-drawn)
   at DrawRoomStep, RoomPtrLo, RoomObjPtrLo, InitRoom, RoomExitDir and the $D418 region note.
3. Missing structure (C3/C6): teleporter block 52 / trigger tiles $D0-$D3, block 67 level-end text,
   placement overwrite rule, block contiguity and unplaced block ids documented.
4. Wrong boundary granularity (C5): TilePaletteBits now 256 entries; new label Block70Header for
   $C6DC-$C6DD (bytes and region unchanged; rebuild byte-identical).
5. Misleading certainty (C4): LevelEndQuadOffset quadrant correction stated as never effective
   (indices 1-3 unread). Room-1 drawing (C7) explained at StartNewGame/DrawRoomStep.
6. Overclaim avoided: StartNextLevel distinguishes observed transitions (16->17, 76->77) from the
   unreplayed 40->41 path.

## Residual uncertainties (see commentary/uncertainties.md)
- Runtime evidence for the level-end sequence comes from RAM-warped states; natural routes through
  rooms 1-15/17-39 were not replayed.
- Block gaps/overlaps near $BFB1, $C06C, $C1DC-$C1EE, $C428, $C5DC-$C5DE and the BlockRedrawId domain
  not investigated (semantics only, L002).
- Orphan rts stubs (conf 0.6), PrintMusicLabel/PrintSoundEffectsLabel, $FFB7-$FFBA, music stream
  boundaries (L003), write-only RAM roles and the tentative meanings listed in uncertainties.md.
- Map provenance refresh (L008) is outside commentary; some phase-1 evidence strings are older than the
  understanding of the warp branches.
- The audit tool checks inventory, review status and byte identity only; prose quality rests on this
  editorial review.
