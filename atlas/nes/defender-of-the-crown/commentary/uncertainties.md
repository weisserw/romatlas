# Commentary uncertainties

Round-1 and round-2 notes are preserved under analysis/round-1/commentary/ and
analysis/round-2/commentary/; the ones still open are repeated here with later changes.

## Still open from round 1
- Var3E, Var49B and FrameLoopExit: mechanical roles only (IdleFrameLoop); no game meaning.
- LordRelations: indexed lord*8 + lord; used as attack/robbery bias and safe-passage
  check (entry 0 = asks for passage). Exact value semantics not established.
- Object-script opcode semantics come from the handlers; scripts are now classified and
  their byte format documented, but individual script programs are not annotated per opcode.
- IdleFrameLoop after GameFlow is unreachable in practice (GameFlow never returns).
- $D4F2 `lda $C286` reads a code byte; probably a JSR typo, harmless.

## Round 2
- Tactic names for BattleHitChance rows (fierce attack, hold ground, bombard, outflank,
  retreat) follow the battle-screen menu order; zone numbers were not traced at runtime.
- JoustRerideThreshold "near miss" reading comes from Tournament's handling of result 4
  (Text_NearMiss, ride again); the threshold's intent (opponent skill) is inferred.
- ResolveSwordStroke parry: matching bit 0 of the guard object's ObjUserFlags with the
  stroke height is mechanical; "shield position" is a guess.
- SkirmishBonusP/E ($0682/$0683) are written by BattleSkirmish but read by no classified
  code (perhaps by nothing at all).
- TERR bit 6 interpreted as "a lord's own castle" from DrawCampaignMap (castle shape of the
  owner's character) and Raid (only these can be raided).
- PlayerTurn event preconditions (catapults + a Norman holding plain land) are mechanical;
  why the game requires them is unclear.
- Scene-package residue: small generic blocks between scene parts are probably frame-table
  entries the static walk could not size; no consumer proves it. Round 3: where the static
  max-frame analysis (analysis/redirect/r2-a1/q6-frametables.txt) covers such a block it is
  now described as the rest of a labelled frame table (SceneNFrames_XXXX); the remaining
  uncovered bytes keep the "probably more frame entries or script bytes" note. Extents are
  lower bounds (bank 14 Scene2Frames_9598 was read up to $95A3 at runtime).
  Final acceptance: superseded by L-021 (analysis/redirect/r3-a1/q9-findings.json). Every
  frame-table byte is now described as part of a labelled table; the siege-shot tables are
  16 entries, $9636/$963E 8 entries, the scene-0 tables 11-entry copies of scene 1's,
  $AEAE 10 entries, and Scene0Frames_A1F2 3 entries (bounded by Scene7Package; the static
  walk's max frame 8 is taken as an over-approximation, only frames 0-2 seen at runtime).

## Round 3
- The former 361 unknown bytes are now classified (pass-005). Notes describe mechanics only
  and do not claim reachability. Interpretations that remain guesses:
  - SndPlayEffect + SndEffectTable: "blanked sound-effect player" is inferred from the
    all-zero table and ObjOp79_Sound calling ReturnOnly; no older build was compared.
  - SndOldSquareAlloc: its priority comparison runs opposite to the live triangle/noise
    cases; whether that was a bug or a different priority convention is unknown.
  - Text_PressButtonToRestart / Unused_ShowPicture10: "removed game-over prompt" and "older
    ending step" are guesses from their text and neighbours.
  - GatherBattleArmies_NeighbourArmy: "neighbouring army defends its castle" is read from
    the code; nothing shows why the block is bypassed.
  - Stale_* blocks: the older addresses they call ($D386, $D3A7, $CDF6, $A265, $0667) are
    only interpreted by analogy with the live copies.
  - Lone $00 bytes ($B49F, $A2CF, $A2F2, $A2F7) and $D61C, $FFF6-$FFF9, $A2F8-$A31F remain
    generic data with no established role.
- Battle-screen icons: SoldierIcon*/KnightIcon* names, frame meanings (standing/fallen/
  empty) and the side split (slot 0-3 = YOU column) come from FieldBattleScreen,
  DrawBattleIcons and the shape lists; the drawn shapes were not inspected visually.
- Character ids 0-3 = Saxons, 4-8 = Normans (FIRST_NORMAN) follows the round-1 LordCharacter
  note and SetupLords' home-castle split; LordRelations values are 0 (same side) or 5
  (opposite side) at setup; later changes are not traced.

## Final acceptance (editorial audit)
- Stale copies identified by byte comparison only (no consumer, classification unchanged):
  bank 10 $832C/$865F/$8724 (bank-3 picture screens at a $1430 shift), bank 12 $87ED (bank
  11 bytes at the same address), $9B34 and $9C6C-$9C80 (ShapeSet17Gfx at +$180), bank 13
  $8464 (bank 12 song bytes at the same address), bank 14 $AFC0 (Picture00Chr bytes). How
  the build left them is inferred; "older bank image" is a guess. Bank 11 $8368 and $8994
  match bank 3 at the same address only weakly (8 and 26/28 mostly-zero bytes): "possibly".
- Unused_TextWho (bank 13 $889B, " WHO " + terminator): leftover text fragment, guessed.
- Remaining generic blocks with no consumer and no convincing match elsewhere in the ROM (banks 11-14
  $821B, $868D, $8C00, $B4AF, $B778, $8297, $86C3, $A480, $BFFE etc.) stay "role not
  established".
- PIC_* picture names follow their callers; the pictures were not inspected visually.
- TerritoryValue was renamed TerritoryVassals (the read-map reports print it as VASSALS and
  OccupyTerritory adds it to the army); what "vassals" means in game terms is not traced.
- MoodPortrait / PortraitSet readings (three Fame-dependent portraits per Saxon character)
  come from the table values and ShowPlayerPortrait; the portraits were not viewed.
