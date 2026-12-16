# Commentary uncertainties

- Bank-4 state names (`ObjKindNN_Sk_Patrol`, `..._Fly`, `..._JumpArc`, ...) are mechanical
  labels derived from which helpers a state calls (tools/cmt/b4tables.py). They
  describe movement mechanics only; the in-game enemy identities per kind are unknown.
- Kind $18 (sprite set $19) is called the boss body because its death sets
  BossDefeated; kinds $19-$1D as boss parts is a guess from their explosion sounds.
- PlayerForm meaning relies on scene-record byte 6 and the round-1 observation that
  scene 1 is on foot and scene 2 is a dino section; not re-run in this pass.
- TransformSequence (Select in scenes 2, 6, ..., 26) is interpreted as Rick boarding /
  powering up the dino; only the mechanics (flash, TransformDone) are certain.
- StageIntroScreen / SectionScreen / ending screens: what the pictures show is unknown.
- BannerTiles ($C238) text not decoded; HudMeterTable ($D022), FireTables $DA01-$DA02,
  UnusedF665 and ShotSpriteData's exact record layout have no confirmed consumer/format.
- The demo scripts (DemoScriptPtrs) are walk-in sequences for fixed-screen scenes; script 3
  is the one armed by the code, the other three were not traced.
- Sound command semantics for $F4-$F6 and $FD are unknown because their handlers lie in
  phase-1 unknown bytes (RQ-1).
- DebugMode effect is limited to the pause-time weapon-power cycling found in GameFrame;
  other readers were not found.
