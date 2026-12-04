# Commentary uncertainties

Round-1 notes are preserved in analysis/round-1/commentary/uncertainties.md; the ones
still open are repeated here with round-2 changes.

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
  entries the static walk could not size; no consumer proves it.
- Unknown 361 bytes (L-014): each has a source note. Several are coherent but unreferenced
  routines (fixed $C78C, $F8F0 sound-effect player, $F985 square allocator, $F9FC delay,
  bank 12 $96FA "PRESS BUTTON TO RESTART", bank 14 $9C87 neighbour check); others are
  stale fragments, duplicate RTS bytes, a probable 21st PicSpriteBit entry ($D61C) and
  $FFF6-$FFF9. Classification is left to redirect/disassembly.
