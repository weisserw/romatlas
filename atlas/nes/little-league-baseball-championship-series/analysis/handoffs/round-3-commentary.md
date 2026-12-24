# Handoff: round 3 commentary and editorial audit

## Done
- D-01 to D-10 (L-006, L-007) applied through `commentary/notes`; U-01 and U-02 moved to the settled part of `commentary/uncertainties.md`.
- Editorial audit: scope, defects and limits in `commentary/editorial-audit.md`.
- `commentary/tools/units.py` makes the review units after each render; `v.sh` runs it. `cm.py` names more operands (see the audit file).

## Renamed
DrawAttractPictureA/B DrawPledgePicture/DrawEmblemPicture; AttractFirst/SecondLayout PledgeLayout/EmblemLayout; Tiles_AttractFirst/SecondBackground
Tiles_PledgeBackground/Tiles_EmblemBackground; StepBatterHitPose_walk/_strike CallFourBalls/CallStrike; ClearRunnerTimer_still_running/_reached_home
KeepRunning/RunnerReachesHome; CameraColumn_moving_right StageColumnMovingRight; MarkBallLanded_over_fence MarkBallOverFence;
DeclareFoul_over_fair_ground JudgeOverFairGround; StartHalfInning_game_over LeaveGame; SeriesMap_Answer_leave/_start_series LeaveTeamMap/BeginSeries;
CountPitcherChange_direct_change RequestBenchPitcher; PutLargeGlyph_two_digits PutTwoNarrowDigits; StartDemoGame_open_menu OpenModeMenu;
LineupPlayerAtCursor_row_both RedrawFirstRowFully; ShowChangedRows_erase EraseChangedRows; EraseRowPosition_first_row EraseFirstRowPosition;
RowIsRunner_accept_row AcceptRunnerRow; Colour* Color*; *Neighbours *Neighbors; PLAY_DEAD PLAY_ENDED (the audit takes "DEAD" for an address, TI-005).

## Verification
`sh commentary/tools/v.sh` byte-identical; `cm.py gaps` all zero; `commentary.py audit` ok (commentary/audit.json). Reading copy refreshed.
Frozen files, map, state, ROM and toolkit unchanged. Backup of the round-2 notes: `analysis/scratch/r3/notes-before/`.

## Remaining
- No range is left. Not done here: archive-options.json and archive.py (coordinator).
- Limits: data at format level, no new emulator run, generic Tmp names.
