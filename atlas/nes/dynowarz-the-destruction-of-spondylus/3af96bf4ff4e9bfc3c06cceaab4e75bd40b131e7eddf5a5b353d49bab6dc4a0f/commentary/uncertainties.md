# Commentary uncertainties

- Bank-4 state names (`ObjKindNN_Sk_Patrol`, `..._Fly`, `..._JumpArc`, ...) are mechanical
  labels derived from which helpers a state calls (tools/cmt/b4tables.py); round 2 renamed
  the clearly misleading ones and commented every handler from its code. They describe
  movement mechanics only; the in-game enemy identities per kind are unknown.
- Kind $18 (sprite set $19) is the boss core: its death sets BossDefeated, and the
  round-2/3 RAM-patched boss runs found it in the last room of scenes 5 and 29. Kinds
  $19-$1D as boss parts is still a guess from their explosion sounds.
- PlayerForm meaning relies on scene-record byte 6; the round-1 redirect confirmed with
  natural inputs that passwords 5431 (scene 6) and 6425 (scene 26) start as the dino,
  matching PlayerForm 0 in those records.
- TransformSequence (Select in scenes 2, 6, ..., 26) is interpreted as Rick boarding /
  powering up the dino; only the mechanics (flash, TransformDone) are certain.
- StageIntroScreen / SectionScreen / ending screens: what the pictures show is unknown.
- BannerTiles ($C238) text not decoded; HudMeterTable ($D022), FireTables $DA01-$DA02,
  UnusedF665 and ShotSpriteData's exact record layout have no confirmed consumer/format.
- The demo scripts (DemoScriptPtrs) are walk-in sequences for fixed-screen scenes; script 3
  is the one armed by the code, the other three were not traced.
- Sound commands $F4/$F5 (explicit period), $F6 (direct timer) and $FD (pitch slide) are
  decoded. $F6 was observed executing in round 3 (music track 1 in the sound test, with
  SndChanFlags bit 2 set as the code reads). Its audible effect on note timing was not
  measured. SndChanFlags bit meanings are from the code paths that set/test them.
- DebugMode effect is limited to the pause-time weapon-power cycling found in GameFrame;
  other readers were not found.

## Round 2 additions

- Stale duplicate images (StaleCopy_Bank1/3/5/7/11) are build leftovers by byte comparison;
  their original purpose is not a meaning question, but "unreferenced" is a static result
  (no operand, pointer or observed fetch), not proof that no indirect path exists.
- Unreferenced fragments (ObjBlinkWarpAbovePlayer, ObjBlinkInPlace, ObjKind13_StateAlt /
  ObjKind13_MoveRightToEdge, ObjMoveDown1, SaveObjTemps/RestoreObjTemps, DivideBy10,
  ShiftLeft6, lone RTS/JMP bytes) are described mechanically; whether any is reachable via an
  unknown indirect path is unresolved (no caller found by xref or the round-1 runs).
- ObjKind0F's patrol state never enters its blink states 6-8 as written (it advances to
  state 2); kind $10 starts there instead. Whether kind $0F was meant to blink is unknown.
- ObjKind01_S3_JumpArc's kind-6/$12 landing test cannot reach its timer setup as written
  (cmp #$06 / bne / cmp #$12 / bne); intent unknown.
- HitboxLists box fields and the weapon-icon record internals were not decoded beyond the
  list/record framing used by the consumers.
- UnrefSndSub1-3 ($8FCA-$9027, three $FB-terminated noise sub-streams) and UnrefSndStream
  ($A590-$A5B2, one $FF-terminated channel stream) parse as complete streams, but no
  header, $FA call or $FC loop points at them. Which track (if any) they once belonged
  to is unknown.
- OBJ_AUX ($08) is a kind-specific counter; its use in ObjKind03_S4_BackOff is unclear.
- (Corrected in round 3) 16K bank 0 is an older build of bank 1 (one 7-byte difference at
  bank 1 $82D3) and its $84F1-$BFFF is a stale copy of CHR ROM ($84F1-$BFFF), now
  StaleCopy_Bank0/StaleCopy_Bank0Hi. The round-2 notes calling it "stage data" that
  "does not match any other bank" were wrong and have been replaced.

## Round 3 additions

- Observed provenance for much of the boss, stage-clear and ending code comes from
  RAM-patched runs (analysis/gameplay.md, scenarios S-007/S-014). It shows these paths
  execute; it does not show how often a player reaches them. The Static pieces left inside
  those routines are paths the bounded runs did not take or reach (for example
  DinoSectionEnd, or the final RTS of StageClearScreen), not suspected dead code.
- (Closed in round 4, lead L-020.) SceneEndHandlers / boss hand-off: traced on artificial
  (RAM-patched) routes (analysis/redirect/r03-a/scene_end_s5.json, traces/round03-cover-s29.json).
  The bit-7 warp in CheckWarpZones calls StageIntroEnd ($E700) and decrements SceneIndex
  (5 -> 4); the dino-scene exit with BossDefeated set uses a separate ExitZones rectangle and
  increments SceneIndex in CheckExitZone ($E8E8), then CheckSceneExit increments again
  (4 -> 6, 28 -> 30) while dispatching on the dino scene's BossSceneEnd entry. BossSceneEnd's
  SceneIndex == $1E test is true only on the final-boss exit ($EA83 fetched, StageClearScreen
  skipped, ending runs); after stages 1-6 $EA86 (StageClearScreen) runs. The entries for
  scenes 5, 9, ..., 29 cannot be selected by this dispatch per static analysis; that is not
  proof that they are unused. The stage-clear password after stage 1 is 5431 (nametable
  read); the earlier "5481" was a glyph misreading.
