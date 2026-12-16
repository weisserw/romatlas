# Commentary uncertainties (rounds 1-2)

Interpretations below are the best static reading; items marked tentative in source carry the
same caveat. None of them changes phase-1 classification.

## Game-meaning uncertainties
- Object types (bank 4) are named by type number. Behaviour is described mechanically (walkers,
  projectiles, platforms, fighting enemies with hit points, swinging ropes). Which in-game
  enemy/boss each type is was not confirmed in play. Types 49-52 (10/16 HP) are probably bosses.
- Player states (bank 1 PlayerStateTable) and control schemes (ControlSchemeTable by
  SectionInitArg) are named from their code (airborne, ledge hang, punch, kick, crouch, throw,
  lob, shoot, balance, lifted). Which buttons map to punch vs kick, and which scheme each
  section uses, is tentative.
- TimerSet ($049A): set by PhotoResults from the photo count, selects one of three start-timer
  tables. Interpreted as the photo reward; the manual's "better photo = more mask time" may be
  this or Bonus033B ($033B). Mask mechanics were not identified in code.
- HudMode ($053A) values: 1 normal bars, 2/3 balance meter; exact meaning of value 0 (set at
  section start) unresolved.
- Map events (CheckMapEventTrigger/RunMapEvent): kind 0 = structure that extends/retracts
  (bridge/platform?), kind 1 = lifting structure that ends by throwing the player (crusher?).
  Visual identity unconfirmed.
- $047A/$047C (PlayerHitFlag/Dir), $0479 (EnemyBlockContact), $0327 (DefeatCounter0327),
  $0402 (PickupCounter0402), $033B (Bonus033B), $0563, $057F: producers known, full
  consumer meaning unresolved.
- Sound driver (bank 6, round 2): the command sets are complete ($80-$8B pattern, $F0-$F5
  order, $F0-$F3 DMC) and the per-channel arrays are named from their code (envelope,
  slide, arpeggio, pattern state). Remaining doubts: which sounds use InstrumentTableAlt
  (cmd $8B); exact extents of SfxChannelMap (probably 42 effects) and InstrumentTableAlt
  (probably 37 records); $A6FB-$BF5F in bank 6 is not covered by the song parse. Pattern
  commands $84/$87/$8A and StopSoundEffect(+Far) are unused by the songs / unreferenced.
  ApplyPitchSlide writes $4004+offset on low-byte wrap (probably a driver bug).
- Name-entry cheat (round 2): typing "derm" in HiScoreScreen mode 7 asks for a letter that
  sets both saved stages. Read statically from HiScoreScreen; not exercised at run time.
- ObjAuxA/ObjAuxB ($0386/$0390, round 2) are per-type work bytes; the old "home Y" names
  only fitted some types.
- Rope stage (bank 3) physics variables $03D6-$03DF and the swing math are only summarised.

## Static bank-context gaps (source keeps numeric operands)
- InitSectionMap `jsr $8000` (fixed bank $D200) calls into the caller's bank (bank 1 InitPlayer
  when called from RunPlatformSection); other callers not proven.
- TickClock/AnimateHudIcon read clock tiles at $B279/$B2B9 of the currently mapped bank.

## Known code quirk
- CheckObjectCollisions clears ObjShotHit without an index register (only slot 0 is cleared in
  the first loop). Behaviour preserved; noted in source.

## Unknown ranges (pass-002)
The round-1 list of consumer-referenced unknown chunks was resolved by pass-002 (L011: all now
data). Only 9 bytes stay unknown, each with a source note: $81DA (bank 0), $ADBF-$ADC1 and
$AE06-$AE08 (bank 4, `jmp SoftReset` stubs), $84CC (bank 6), $EF0D (bank 7). Data roles of
many L011 pieces are given from their bytes/neighbours (text, tile rows, table tails, DPCM
samples); irregular pieces (bank 2 $AF6E/$BD47, bank 7 $FD95) stay unresolved.
