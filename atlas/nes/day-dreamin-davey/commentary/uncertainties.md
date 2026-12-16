# Commentary uncertainties

Phase-1 classification (pass-005) has no unknown bytes.  The former L020 ranges are
classified (L022-L025), and pass-005 split the shop handlers (L026) and the sprite picture
routine (L027) out of former data; reachability of several of them is still open:
- L022 NMI handlers (StillTextNmi, Sprite0SplitTop, ShopNmi, DuelNmi, CallB0D_8557) are
  installed by classified code; they ran only in artificial scenarios (redirect r2-a1).
- L023 entries (EndScriptClearNumber, DrawMetasprite2B0D, PointInHazardAtScreen,
  SlowPlayerMoveDown, DefeatRemoveSpecialResetLimit, AttackNoDamageSpark, ClearAttrWork)
  have no known caller; the source says so rather than calling them dead.
- L025 lone RTS / duplicate JMP (JumpPtr) bytes are low-confidence code classifications;
  nothing is known to reach them.  The same idiom appears at $B5E7 inside the shop handlers.
- L026 shop item handlers (ShopItemHandlers, bank 27 $B54B-$B616) ran only in artificial
  purchases (redirect r3-a1 E2).  L027 DrawSpritePicture / SpritePictureTable (bank 29
  $B97D-$BA81) has no caller, pointer or observed execution; which screen it served is unknown.

Interpretation uncertainties recorded in source as "tentative" / "probably":
- Object behaviours (bank $0D ObjBehaviourTable $946A, 69 states): handler names (ObjAI_*)
  describe the mechanics read from code; which enemy uses which state is not mapped
  (needs the per-type spawn state, ObjSpawnQueue+3).  ObjEngaged ($0540) role is inferred.
- Defeat reactions ($8CD0 classes) and contact handlers ($91E5): mechanics are exact; the
  game meaning of $07C1, $0782, $0623, $07A7 counters/flags is not established.  $043E
  (Class16Defeats) is now known to be paid out at the shop (2 money per defeat).
- Shop screen (bank $0D $B2EB, ShopIndex/Money): command $61 showed the "BUY" price screen
  (ShopNmi) in an artificial run and artificial purchases ran all 18 item handlers.  Item
  effects are mechanically exact (energy refills, throw charges, drain cure, invulnerability
  item, money redemptions); the item names/pictures were not identified.  Final acceptance
  (L028): ItemCount is 50 bytes ($040D-$043E).  Shop items $15-$18 give items $28/$29/$2A/$2B
  (GunItem1Shot/6Shots/2Shots/7Shots), which StartMiniGame turns into 1/6/2/7 duel shots
  ("gun" is an interpretation); item $2C (Item2CCount) is only shown on the item screen,
  effect not established; PickupTally2D (item $2D) gains 4 per overlay pickup and is paid
  out by shop item 7.  ShopBuyEnergyCap10 lowers energy to $10 (purpose unknown).
  Natural route (static only): event rectangles in areas $10/$11/$12/$15 issue command $61,
  which needs ShopUnlocked (command $64 via script $45).
- Mini-game ($8557, MiniGame*, DuelNmi): an artificial command-$62 run showed a cowboy
  quick-draw close-up, so it is probably a duel.  The port-2 reads match the NES Zapper
  (bit 4 trigger, bit 3 light sensor), and the trigger also acts as A in ReadJoypad; a
  d-pad cross-hair also exists.  Not testable here (the debugger emulates standard
  controllers only).  Zero-page $03-$05 are left unnamed because other
  code uses them as temporaries.
- Special-scene phases 1-3 (SpecialScenePhases $F1F5) and the warp beam (UseItem16 ->
  PlayState $0F) are read from code only.
- Item effects 1-11 ($9829): mechanics documented (ItemEffect*); item identities unknown.
- Several command handlers (CommandDispatch) are named by mechanism (entrance numbers,
  flags $0438/$0439, $07BE/$07C1) without the in-game event they belong to.
- Script opcode meanings ($E2/$E3/$F0-$F8) are named from their effects only.
- $4025 write in MainInit (FDS register) has no effect on this board; kept as documented oddity.
- Unreferenced fixed-bank trampolines (TrampolineB0D_*) and bank-$0D/$0E service slots
  without callers are kept as code because the map classifies them so; they may be dead.
- Data blocks in banks 0-11 carry provisional structural labels (Kind_Bnn_cpu) from the
  map; formats are described once per bank, individual records are not named.
- Ending (redirect r4-a1, artificial): with the Zapper hit simulated through RAM, winning
  the last duel (MiniGameIndex 7 -> 8) started script $53 -> closing scenes -> credits ->
  new-game restart.  Real Zapper input stays untested (standard controllers only).
- Raw RAM operands: about 150 CPU-RAM addresses are still written as numbers in operands
  (e.g. $0782, $07A7, $07C1, $0623, $012F, $07B2/$07B5-$07B7, zero-page temporaries
  $03-$05/$0E/$29/$36).  They are either shared scratch bytes with several local roles or
  flags whose game meaning is unresolved; the local comments describe the mechanics.
  Final acceptance named only roles that were unambiguous from all uses (still-screen
  slide/walker/palette bytes $07C3/$07C7/$07D5-$07D7 and ScriptWaitMode $07E3).
