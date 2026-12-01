# Commentary uncertainties (round 1)

Investigated limitations, not skipped work. Source locations are in commentary/source/game.asm.

- Unknown bytes (lead L001): $92E0-$92E2, $9E88, $FC1E-$FC1F are unreferenced $60 bytes. Boundary notes
  are in the source; code vs. fill remains unresolved.
- $F2A7-$F2B2 (lead L005): phase-1 data that decodes as two tiny "print string 19/20" routines
  (MUSIC / SOUND EFFECTS). Labelled UnusedSoundMenuCode; classification left unchanged.
- $FFB7-$FFBA and $D418-$D46C (lead L006): no consumer found.
- Room/level data formats (lead L002): placement lists, block graphics, object headers, formation
  records and hazard scripts are explained from their consumers (DrawRoomStep, InitRoom, LoadFormation,
  LoadHazardScript, UpdateHazardObjects). Individual record boundaries inside the large regions
  $BE76-$C5DC, $CA65-$D68E, $D8D5-$DDEA and $DE83-$EC1F are bounded only by pointer tables.
  Several header fields (EnemyList +2, hazard script bytes, $0611-$061C meaning per field) are
  mechanical only.
- Music format (lead L003): event/command format is documented at SoundUpdate; stream boundaries in
  $F8CC-$FB68 are not mapped. Commands $61-$63 store values with no other reader found (SndToggle,
  SndParamB6/B7); command $63 also writes to ROM $D418 (no effect).
- QuitToTitleRequest $0730 is never set nonzero (lead L007), so MainLoop_QuitCheck looks inert.
- Gameplay meanings that stay tentative: AttractScreen 2 = game-over/high-score screen, CargoDigits
  as the cargo value, RearGunFlag as a rear gun, RoomTimeLimit killing the ship at 5, the purpose of
  Reg6000 writes, NmiSeenA/B ($0C/$0E), $22, $2B, $0460, $0681, $066F, $0732 and $072C-$072E
  (left as raw addresses where nothing reads them meaningfully).
- Zero-page reuse: EnemySlotTile ($87-$8B) is scratch for BuildRoomAttributes; HitBoxSize/MathTmp
  hold bullet slot ranges in UpdateGunPair; NmiFrameDone ($03) holds X in DrawPlayerShots;
  JoyHeld/Joy2Held are the JMP pointer of the bonus dispatch; HitSourceX is the ending scroll and
  BlockPtr the ending ship Y; Ptr0+1 ($01) is the gun animation index. These are documented at the uses.
