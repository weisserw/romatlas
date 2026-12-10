# Commentary uncertainties

- Bank-4 state names (`ObjKindNN_Sk_Patrol`, `..._Fly`, `..._JumpArc`, ...) are mechanical
  labels derived from which helpers a state calls (tools/cmt/b4tables.py); round 2 renamed
  the clearly misleading ones and commented every handler from its code. They describe
  movement mechanics only; the in-game enemy identities per kind are unknown.
- Kind $18 (sprite set $19) is called the boss body because its death sets
  BossDefeated; kinds $19-$1D as boss parts is a guess from their explosion sounds.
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
  now decoded (round 2). $F6 has not been observed executing; its effect on note timing is
  read from the code only. SndChanFlags bit meanings are from the code paths that set/test them.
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
- $8FCA-$9027 and $A590-$A5B2 in the bank-2 sound data were not reached by the stream walk
  and may be unused streams.
- OBJ_AUX ($08) is a kind-specific counter; its use in ObjKind03_S4_BackOff is unclear.
- 8K PRG bank 1 (B0_UpperData, 16K bank 0 $A000-$BFFF) has no consumer and no recognised format.
