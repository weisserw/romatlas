# Commentary uncertainties (round 1)

- Object-script opcodes: 256 primary + 54 extended handlers decoded from ObjOpTableLo/Hi and
  ObjOpXTableLo/Hi (bank 15). ~45 have a stated purpose; the rest are mechanical summaries
  or lie in unknown bytes (analysis/commentary-table-targets.json).
- Main states $0A-$0F, $13-$22: screen roles (area end, ending, credits, game over) are
  inferred from the layouts/objects they set up, not from runtime observation.
- PlayerPower ($4C), PlayerSpeedOfs ($4F), PlayerShotBoost ($52), ContinueCount ($4E),
  AreaVariant ($1B), AreaRow/AreaSubIndex ($48/$49), Split* ($0323-$0329), ObjFlags ($07B9)
  and several object arrays ($06C9, $06DD, $0769, $077D, $07A5) are tentative or unknown.
- DragonHP ($53) nibble interpretation (max/current) is from Player_RefillHP and the damage
  path in bank 13; consistent but not runtime-checked.
- ResetStub/PRG mode: assumes the MMC3 powers up with bank 15 at $E000; the stub writes 0 to
  $8000 before jumping to $C000.
- Bank 1 text/layout records are read through the $8000 window at $8990 (= bank offset $0990);
  their format is unresolved (lead L001).
- Unknown code-like gaps reached by tail jumps from classified code (e.g. $C521 arctangent,
  $F25E spawn exit, $BAD6 collision tail, $AE09 score sprites) are named only by reference.

# Round 2 additions / revisions

- Round-1 items resolved by pass-003: the arctangent code ($C521 Atan_Octant), spawn exit
  ($F25E ObjSpawn_Abort), $BAD6 (Col_DeleteObject), $AE09 (DrawScoreSprites) and all opcode
  handlers are now classified and documented.
- PlayerEffect 1-32 (bank 11): mechanics exact; 'power-up item' role inferred from the effects
  and the drop chain (Obj_PickDrop -> SpawnDrop sets ObjLink -> op $95), scripts not traced.
  Player_StateEvent event numbers 0-7 have no established game meaning.
- PlayerState values: $80 hit recoil, $84 death animation, $88/$A0/$A4 post-death, $90-$9C and
  $A8-$B0 scripted flights, $B4-$BC area-end fade are from static reading; which dragon forms
  the normal states ($04-$30, $18 special-cased) represent is unknown.
- Object type $1D as a common start-up script for spawned bullets/spreads (SpawnAllocSlot
  stores the type script as return pointer) is a static hypothesis.
- PPU command $16 (digit ruler) and the debug routine Debug_Pad2Controls look like
  development leftovers; reachability of the debug routine is unknown (no reference).
- Probable original bugs (documented, not changed): op $31 adds a stale Temp0 ($54) to
  ObjYHi; ops $E7/$E8 read their operand via (ScriptOffset),y; sound command $F8 spins
  forever on operands other than $FF/$FE.
- Unattributed data: $D2DE-$D308 (43 B) and $D4C9-$D4DE (22 B) have no identified reader;
  parts of bank-13 $AF63-$B38C between labelled tables are reached only through immediate
  bases ($B017, $B0B7, $B215, $B2CD) and are not split per record.
- L012 (4 B Unknown) unchanged: bank 13 $B618-$B61A and bank 14 $C15C.

# Round 3 additions / revisions (input pass-004)

- Resolved: the round-2 item "unattributed data $D2DE/$D4C9" (lead L013). Both are
  length-prefixed PPU-buffer blocks read by PpuBuf_AppendBlock (PictureScreenPpuBlock from
  MS0E, TextScreenPpuBlock from MS1F); their commands copy picture nametables from PRG banks
  5 and 7 (R6 values $35/$37 - bank 5/7 assumes MMC3 ignores the unused high bits).
- Resolved: L012 bytes are now Code/Static (pass-004). Player_FireSpecial_OrphanTail
  (bank 13 $B618, `stx ShotSlotCursor; rts`) and NtAddr_StepA (bank 14 $C15C, `tay`) have
  no known caller; the source makes no reachability claim. NtAddr_StepA is the weaker one
  (single byte, idiom argument only).
- Revised from runtime (round-2 redirect r2-a1): AreaIndex 9-13 are Dark Castle sub-stages
  (Area_Advance/NextAreaBlue; EndingMusic -> CastleStageMusic); the type-$8B stone-room object
  is a player-contact warp (op $96 Col_PlayerOnly); the area-end maiden scene (MS0C) advances
  only on alternating A/B; the ending is MS19 (setup, from Gameplay_CheckEnd after AreaIndex
  12) followed by state $1A (MS14_RunScreen with objects $F2-$F4).
- Renamed: MS19_DragonLayout -> MS19_EndingInit (static: Gameplay_CheckEnd sets $19 after
  AreaIndex 12; runtime: state $1A with objects $F2-$F4 afterwards). MS0E_EndingInit ->
  MS0E_PictureScreenInit and MS20_Credits -> MS20_SplitChrZero (the observed ending never
  entered them; their scenes are not identified). EndingChrBanks -> PictureScreenChrBanks.
- Still open: which screens use MS0E (static: after the scores screen via the type-$F9
  script) and MS1F/MS20 (MS1F follows the prologue text when a new game starts); the
  r2-a1 ending run was not traced, so no new Observed provenance.
- Bank-13 shot code reuses $0F/$10 (ScriptPtr) as ShotSlotCursor/ShotSpawnHP and
  ShotPrevY/ShotPrevX; both alias pairs are documented constants with the same values.

# Final acceptance additions / revisions (L014, round-3 redirect r3-a1)

- Resolved: "which screens use MS0E". MS0E_PictureScreenInit is the new-game picture screen
  ($18 -> $21/$22 scores -> $0E -> $0F -> area card), observed on an unpatched route. It is
  not an ending state.
- Resolved: NextAreaGold has 7 entries. Entry 6 ($0C) is the byte also labelled
  CastleStageMusic[0]. The gold route is AreaIndex 0 -> 2 -> 3 -> 6 -> 12, runtime-confirmed
  with artificial patches (scenario S13). The incbin split is unchanged (byte identity) and the
  overlap is documented in comments. NextAreaGold entries 1, 4 and 5 and CastleStageMusic
  entries 1-8 have no known reader.
- MS19 layout $68 is the gold ending (picture, "I'm scared of the dark..." text, held 'The End',
  no credits). This was observed only under an artificial BlueDragon/area patch, so it is a
  patched-scenario observation, not natural reachability.
- Still open: the MS1F/MS20 scenes (MS20 is not entered by either ending), PlayerState and
  opcode game meanings, Player_StateEvent events, and the tentative RAM names listed above.
  The sound test and continue screen were not visited.
- Labels: 141 generic `_Skip/_Loop/_Join` labels in short routines were renamed by role
  (e.g. Player_TakeHit_HeadsLeft, Col_Bombs_OnScreen, ObjOp_68_ScaleDX). The `_Return` (RTS),
  `_Done` and `_Next` labels remain on purpose.
