# Commentary uncertainties (rounds 1-4)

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
  $0402 (PickupCounter0402), $033B (Bonus033B): producers known, full consumer meaning
  unresolved. Round 3 resolved $0563 (RopeGrabTimer, rope reach pose) and $057F (HurtAnimStep).
- Sound driver (bank 6, round 2): the command sets are complete ($80-$8B pattern, $F0-$F5
  order, $F0-$F3 DMC) and the per-channel arrays are named from their code (envelope,
  slide, arpeggio, pattern state). Remaining doubts: which sounds use InstrumentTableAlt
  (cmd $8B); exact extents of SfxChannelMap (probably 42 effects) and InstrumentTableAlt
  (probably 37 records). Bank 6 $A78D-$BF5F (pass-003: unused fill) is reached by no parse. Pattern
  commands $84/$87/$8A and StopSoundEffect(+Far) are unused by the songs / unreferenced.
  ApplyPitchSlide writes $4004+offset on low-byte wrap (probably a driver bug).
- Name-entry cheat (round 2): typing "derm" in HiScoreScreen mode 7 asks for a letter that
  sets both saved stages. Read statically from HiScoreScreen; not exercised at run time.
- ObjAuxA/ObjAuxB ($0386/$0390, round 2) are per-type work bytes; the old "home Y" names
  only fitted some types.
- Rope stage (bank 3, round 3): UpdateRopePhysics is now explained step by step and
  $03D6-$03DF are named (RopeSegX/Y, RopeSegIndex, RopeSlopeX, RopeBend, RopeDrop,
  RopeDropStep, RopeSegDepth) from the arithmetic. The game meaning of RopeAnchorX (helicopter
  position) and of collision class 2 under the player (grab pose that scores) is tentative;
  nothing was checked at run time.
- Hi-score table (round 3 correction): $04F1 holds 4x8 score digits and $0511 4x5 name letters;
  rounds 1-2 had names/scores (and TypeHiScoreName/Value, DefaultHiScoreNames/Scores) swapped.

## Static bank-context gaps (source keeps numeric operands)
- InitSectionMap `jsr $8000` (fixed bank $D200) calls into the caller's bank (bank 1 InitPlayer
  when called from RunPlatformSection); other callers not proven.
- TickClock/AnimateHudIcon read clock tiles at $B279/$B2B9 of the currently mapped bank.

## Known code quirk
- CheckObjectCollisions clears ObjShotHit without an index register (only slot 0 is cleared in
  the first loop). Behaviour preserved; noted in source.

## Formerly unknown ranges (history through pass-003; pass-004 fallback)
The round-1 list of consumer-referenced unknown chunks was resolved by pass-002 (L011: all now
data). pass-003 classified the bank-4 `jmp SoftReset` stubs $ADBF/$AE06 as static code with no
known entry (labels OrphanJmpSoftReset1/2). Through pass-003 only 3 bytes stayed unknown, each a
lone $60: $81DA (bank 0, 0x001EA), $84CC (bank 6, 0x184DC), $EF0D (bank 7, 0x1EF1D).
pass-004 (round 4): these 3 bytes are 1-byte generic Data regions (provenance Manual, confidence
0.1, no label) by an explicit user-directed fallback for this batch only. This is NOT proven
classification: they were neither observed nor statically proven to be data, nothing references
them, and each may equally be an unreferenced duplicate RTS. Their meaning stays unknown; source
notes say so. See analysis/progress.md "Round 4 user-authorized residual fallback". The map has
0 unknown bytes only because of this fallback.
Data roles of many L011 pieces are given from their bytes/neighbours (text, tile rows, table
tails); irregular pieces (bank 2 $AF6E/$BD47) stay unresolved. Bank 7 tail (pass-003): padding
$F643-$F67F, DpcmSample0 $F680, DpcmSample1 $F880-$FD90, probable unplayed sample continuation
$FD91-$FE2C (inferred from the bit patterns only) and fill $FE2D-$FF5F.
