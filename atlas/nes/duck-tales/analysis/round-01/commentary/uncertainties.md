# Commentary uncertainties (round 1)

- Game meaning of many object types (bank-6 handlers $01-$42 and fixed-bank $35-$41) is
  described mechanically; names like Cart, Spider, Jumper, Thief are behavioural guesses.
- Pickup kinds (8B21 PickupCollected): money/health/extra life/invincibility effects are
  mechanical; which sprite is which item is not confirmed at run time.
- HUD layout: $0320 record = money digits, $0330 record = second HUD line (its digits at +4 are
  used by SelectRefillHealth, TallyMoneyToTotal and the ending); exact on-screen meaning of the
  second line and $0361 (assumed lives digit) unconfirmed.
- Map system: LayoutWidth/LayoutHeight ($2A/$2B) naming inferred from use; screens = 72-byte
  records in bank 4; metatiles/blocks in LevelGfxBank at $B300/$BB00-$BFFF (inferred).
- Sub-maps 6-8 (EnterSubMap, SubMapRequest $78) and the final sequence/ending (FinalSequence,
  ShowEndingScreen, bank-5 ending scripts) not observed at run time; roles inferred.
- Sound driver channel-record fields (+$09, +$10, envelope details) partly unresolved.
- Unclassified code-like gaps (see handoff): C183, C24F, C2C8, D6CE, DC68, E1EC, E8DF, FD96, FF8D,
  bank-6 8893, bank-4 BE73 — decoded only for explanation; classification left to redirect.
