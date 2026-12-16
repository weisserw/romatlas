# Commentary uncertainties (round 2, pass-002; updated round 3 final acceptance)

Investigated limitations, not skipped work. Source locations are in commentary/source/game.asm.
Round-1 file preserved at analysis/round-1/commentary/uncertainties.md.

- Orphan rts stubs (lead L001, closed for classification): $92E0-$92E2 (OrphanRts_92E0), $9E88
  (OrphanRts_9E88), $FC1E-$FC1F (OrphanRts_FC1E) are Static code at confidence 0.6. No caller,
  branch, pointer or data reader is known; reachability is unresolved and stated in the source.
- PrintMusicLabel $F2A7 / PrintSoundEffectsLabel $F2AD (lead L005, applied): print text entries 19/20.
  No caller known; probably leftovers of a music/sound-effects option screen.
- $FFB7-$FFBA (lead L006): generic data, no consumer found.
- $D418-$D46C (lead L006, resolved): body of room placement list 32 (starts $D416); the region split
  only reflects sound command $63's stray `sta $D418` (StrayRomStore_D418).
- Level-end rooms (lead L007, resolved round-2 redirect F1/F3; applied in round 3): visible room N
  uses RoomPtr/RoomObjPtr/RoomExitDir entry N-1 because the next room is pre-drawn; the shared layout
  $D658 (entries 15/39/74/75) is rooms 16, 40, 75 and 76. A level is left through the teleporter
  (block 52, tiles $D0-$D3, rooms 15/39/74) -> LevelWarpTimer warp -> LevelTallyFlag time tally ->
  A (StartNextLevel). These symbols were formerly misnamed ShipDeathTimer/ShipDestroyedFlag/
  ShipDeathEnd/ShipRespawn/RespawnIndex. Residual: all runtime evidence comes from RAM-warped states;
  the natural routes through rooms 1-15 and 17-39 were not replayed. Rooms 75/76 do not set
  LevelEndRoomFlag (code only tests 16/40; observed 0 in room 76 in the round-3 pre-check), so at
  level 3 A is accepted as soon as LevelTallyFlag is set.
- Block data (round-2 redirect C5/C6): $C6DC-$C6DD is block 70's header (Block70Header) and block
  70's tiles alias FormationPtrLo; small gaps/overlaps near $BFB1, $C06C, $C1DC-$C1EE, $C428,
  $C5DC-$C5DE and the BlockRedrawId domain (whether never-placed block ids are used by
  RedrawDestroyedBlock) were not investigated. LevelEndQuadOffset indices 1-3 are never read.
- QuitToTitleRequest $0730 (lead L007): both writers store 0; forcing 1 was observed to reach
  QuitToTitle -> Reset. The path is inert in normal play.
- Write-only RAM (named WriteOnly_XXXX): $04, $22, $2B, $03F1/$03F2 (ending ship X/Y copies),
  $0460-$0467 (= EnemyList+$40), $0480, $0508, $0509, $05FA (BonusX copy), $0665, $066F, $0681,
  $072C-$072E, $0732, $07FD. A direct-operand scan found stores only; indirect access through a
  pointer is not excluded. Game roles unknown.
- Room/level data formats (lead L002): placement lists, block graphics, object headers, formation
  records and hazard scripts are explained from their consumers (DrawRoomStep, InitRoom,
  LoadFormation, LoadHazardScript, UpdateHazardObjects). Record boundaries inside $BE76-$C5DC,
  $CA65-$D68E, $D8D5-$DDEA and $DE83-$EC1F are bounded only by pointer tables. Several header
  fields (EnemyList +2, hazard script bytes, $0611-$061C per field) are mechanical only.
- Music format (lead L003): event/command format documented at SoundUpdate; stream boundaries in
  $F8CC-$FB68 are not mapped. Commands $61-$63 store values with no other reader (SndToggle,
  SndParamB6/B7).
- Map provenance (lead L008, deferred-optional): 25 Static code regions were fetched in the
  round-2 level-end runs; some phase-1 evidence strings (e.g. region $8EB5 "no static caller/branch")
  predate the LevelWarpArrived/StartNextLevel branches. Map metadata only; commentary unaffected.
- Tentative gameplay meanings: AttractScreen 2 = game-over/high-score screen, CargoDigits as cargo
  value, RearGunFlag as a rear gun, RoomTimeLimit killing the ship at 5, Reg6000 writes, NmiSeenA/B
  ($0C/$0E).
- Zero-page reuse: EnemySlotTile ($87-$8B) is scratch for BuildRoomAttributes; HitBoxSize/MathTmp
  hold bullet slot ranges in UpdateGunPair; NmiFrameDone ($03) holds X in DrawPlayerShots;
  JoyHeld/Joy2Held are the JMP pointer of the bonus dispatch; HitSourceX is the ending scroll and
  BlockPtr the ending ship Y; Ptr0+1 ($01) is the gun animation index. Documented at the uses.
