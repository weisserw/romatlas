# Commentary uncertainties (round 1)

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
- Sound driver (bank 6): routine roles are structural (order list, pattern events, envelopes,
  DMC). Per-channel arrays $06DE-$07EE are named SndChXXXX (role unresolved). Order-list
  command handlers $F0-$F4 are identified; handlers for higher command values are not.
- Rope stage (bank 3) physics variables $03D6-$03DF and the swing math are only summarised.

## Static bank-context gaps (source keeps numeric operands)
- InitSectionMap `jsr $8000` (fixed bank $D200) calls into the caller's bank (bank 1 InitPlayer
  when called from RunPlatformSection); other callers not proven.
- TickClock/AnimateHudIcon read clock tiles at $B279/$B2B9 of the currently mapped bank.

## Known code quirk
- CheckObjectCollisions clears ObjShotHit without an index register (only slot 0 is cleared in
  the first loop). Behaviour preserved; noted in source.

## Unknown ranges referenced by code (redirect candidates)
54 phase-1 unknown chunks (843 bytes) are read by identified code through indexed loads
(e.g. HudTilePtrs $CAAD, LifeIconVramLo $CC79, ScoreDigitTilesTop $CD6F, AnimSlotOrder $D8E3,
DemoInputPtrs $F1BC, many small per-type tables in bank 4). They are labelled and described
from their consumers, but their classification was not changed here. Full list in
analysis/handoffs/round-01-commentary.md.
