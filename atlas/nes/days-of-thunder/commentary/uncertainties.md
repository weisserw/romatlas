# Commentary uncertainties

- RAM reuse: $048B-$058A and zero page $AB-$FC are reused by every screen module. Global
  names follow the race meaning; aliases (alias lines in notes.txt) rename them per module.
  Unaliased uses in modules are RAM-clear loops.
- $028F CutsceneSelect values (1 champion, 2 win, 3 normal, 4/5 engine failure) are inferred
  from GameMain's selection logic, not from viewing each scene.
- $02B0/$02B1 PerformanceA/B and $02B3 TimeTrialStage: mechanics clear, game meaning tentative.
- Sound instrument fields (Instruments) are inferred from NoteOn/TickChannel use.
- CheatCodeLetters "DAZE": the detector and the secret pages it opens (SecretPagesMain) are
  established statically; the in-game effect has not been observed in a trace.
- DrawDashboard reads DashAttributes ($A31F) from whatever bank is at $A000; in the race path
  this is not bank 13 and the bytes are overwritten later by InitRaceView (inferred).
- PitObjectInit copy runs 6 bytes into the code of PitDrawAllCrew (harmless, inferred).
- Pit crew (round 2): $0587 PitObjDir, $058C PitObjCounter, $0596 PitWheelState, $0598 PitObjParam,
  $05A4 PitObjRoute and $05AB PitSpareTyreLevel are named from their mechanics in the newly classified
  handlers. Game roles (jacks = objects 9/10, wheels 5-8, mechanic 3, fuel man 4, object 11 = the
  mechanic's item) follow the manual's pit description plus code; individual actions were not
  traced, and the automatic return-walk route rules (PitStateCrewWalk auto_walk, PitAutoWalkStuck)
  are described mechanically only. $0593-$0595 have no reader.
- Round 1 names corrected in round 2: PitJackOffsetX/Y -> PitDirStepX/Y (direction step tables),
  PitAdjustObject3 -> PitPositionMechanicItem, PitStartObjectAction -> PitStartReturnWalk,
  PitHandlerB7DF -> wrench_done label inside PitStateWrench (not a table entry).
- Lone RTS bytes 7:$B912 (local label duplicate_rts inside PitStateCrewWalk) and 12:$A253
  (IntroLoneRts): code classification is Static, confidence 0.5. No reference was found, so
  reachability is unknown (not claimed used or unused); an unread pad/data byte is not disproved
  (L-009, L-011; round 4 renamed unreachable_rts/IntroNmiUnused to neutral names).
- 15:$F3A9-$F3BA (18 B) classified generic data; purpose unresolved (no reference found).
- Caller-less code kept by structural contract only: MapBankA000Direct (7:$BFB8),
  MapBankA000Direct10 (10:$B81E); the bank-10 attract steps and secret-page IRQ split are static
  (not traced). AttractCaptionText wording was not decoded.
- Round 4: SceneParamA/B/C are now SceneScreenBank/Hi/Lo (bank and pointer of each post-race scene's
  bank-6 RLE screen, read by InitPostRaceScene -> DrawRleScreenPair). The scene meanings attached to
  Bank06_SceneScreen1-5 and the PCM clips (champion/win/finish/engine failure) inherit the inferred
  CutsceneSelect values above. Bank06_MapScreen0-6 track names come from TrackNameTable order by
  TrackId, not from viewing every screen.
- PCM format (closed in round 5): the pass-005 map now describes banks 0/1 as packed 4-bit PCM, matching
  PlayScenePcm (two nibbles per byte through PcmLevels). The scene assignments remain inferred.
- Several bank-wide data roles (banks 3, 4, 5, 8, 9) come from bank-selection code, not from
  decoding their formats.
- Final acceptance (editorial audit, 2026-12-02): corrected names, none of which changes classification.
  DamageBlink ($0471-$0472) -> DamageLight6Level ($0472; $0471 is DamageLevel+5, engine). DashSpriteY/Tile
  ($F492/$F4A0) were swapped (OAM byte order proves $F4A0 = Y). ProjTemp split: ViewRecordPtr ($CB), ShapeTablePtr
  ($CD), ShapeRowNear/Far ($CF/$D0). Menu VRAM ring fields aliased in bank 14 (VramReqType/ArgHi/ArgLo, AttrShadow);
  the "unaliased uses are RAM-clear loops" note above now holds there too. DrawTitleBackdrop -> DrawMessageBackdrop
  (only caller InitMessageScreen). Stale "no static caller" notes removed for Mul16x8, Div16, QueueBlank3 and
  DrawRleScreenAndClear (called through FarCall_A000 from DrawDashboard). Still open: game content of
  Bank10_DashboardScreen and Bank12_MessageBackdrop (decoded lengths only), why QueueBlank3 clears three bytes, the
  bank holding VramReqAttrRow's $A1ED source, and whether RaceSpritePalettes
  (15:$EF6E) has a 10th entry (its high byte would be CurveStartTable's first byte, $EF81).
