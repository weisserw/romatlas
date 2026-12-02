# Commentary progress

## Round 4 commentary (2026-12-01) — prepared from checkpoint pass-005

- Map changed since round 3 (pass-004 -> pass-005: regions 1514 and 1539 trimmed, new code
  regions 1569 $3755B-$37626 and 1570 $3BA0D-$3BA91; 100.00% classified).  The whole
  round-3 commentary tree was moved to analysis/round-3/commentary/ (plus copies of
  tools/cm.py, cmreview.py, cmsum.py and the round-3 handoff) before `commentary.py prepare`
  built a fresh verified baseline (1570 scaffold entries).  analysis/round-1/, round-2/ untouched.
- Carry-over: notes/*.txt and uncertainties.md copied and re-applied with `tools/cm.py emit`.
  Check: all 17,695 round-3 instruction starts are still instruction starts with identical
  mnemonic/operand; the only new instructions (167) are the two new code regions.  No spec
  entry fell inside a changed range, so no carried label/comment was invalidated.
  review.json: 1566 entries carried (`carried_from: round-3`, same physical range/kind); 18
  of them `revised_in: round-4` (region source text changed: renamed symbols / revised prose,
  detected by tools/cmreview.py diffing per-region text against the round-3 source).
- New commentary (notes/r4.txt):
  * Shop tables (bank 27 $B4D7-$B54A): ShopFirstItem, ShopItemList, ItemPrice,
    ItemHandlerTable with a format note; ShopBuy now uses these symbols.
  * ShopItemHandlers ($B54B-$B616): 18 handlers named by effect (ShopBuyEnergy20/40/50/64 +
    ShopAddEnergy, ShopBuyThrowCharges(B), ShopBuyCureDrain, ShopBuyInvulnerabilityItem,
    ShopBuyEnergyCap10, ShopBuySetFlag15-18, ShopBuyItem14, ShopRedeem* money trades,
    ShopRefuseTrade, ShopAddMoneyCapped); lone RTS $B5E7 noted (L025 idiom).
  * SpritePictureTable / DrawSpritePicture (bank 29 $B97D-$BA81): grid format and drawing
    algorithm; no caller known (stated).
  * New RAM symbols: DrainTimer $07AD, ShopBoughtIndex $07DD, Shop07DB, ShopFlag15-18
    $042F-$0432, ShopItem14Count $0433, RedeemPacked $0434, RedeemStock25 $043B,
    RedeemStock5 $043D, Class16Defeats $043E, ShopUnlocked $0437.
  * workspace tool tools/cm.py: new `Z <phys>` directive suppresses the auto map-evidence
    note of a region (used for the two split data regions, whose evidence text was truncated).
- Revised carried records: ContactStun -> ContactStartDrain (energy drain, curable at the
  shop); DefeatCount043E -> DefeatCountClass16; Cmd65_SetFlag043B -> Cmd65_GiveRedeemStock25;
  Cmd72_Add1E_043C -> Cmd72_AddMoney30; Cmd64_SetFlags0437 -> Cmd64_UnlockShop;
  AddCapped043C -> AddMoneyIfRoom; ShopBuy/ShopDrawItems/ShopDrawCounter/SceneRectCheck prose
  uses the symbols; Cmd61 notes the static natural route (event rects in areas
  $10/$11/$12/$15; ShopUnlocked from script $45); ZapperPoll/ReadJoypad now say NES Zapper
  on port 2 ($4017 bit 4 trigger also acts as A; bit 3 light sensor) instead of "expansion
  port"/"light-gun style".  uncertainties.md updated accordingly.
- Verification: `commentary.py verify` ok, byte_identical (source sha256 9df189c3...);
  reading copy refreshed.  editorial_audit pending (final acceptance only).

## Final acceptance (editorial audit) — DONE
- L028 applied: ItemCount [50 bytes]; ShopFlag15-18 -> GunItem1Shot/GunItem6Shots/GunItem2Shots/
  GunItem7Shots; ShopItem14Count -> Item2CCount; RedeemPacked -> PickupTally2D; handlers
  ShopBuyGun*/ShopBuyItem2C/ShopRedeemPickupTally; MiniGameGunItems/MiniGameGunShots constants
  in StartMiniGame; DefeatObject reward swap explained.  Ending observation noted at MiniGameFrame.
- Editorial: 64 address-only JT/trampoline labels renamed after targets; 18 raw banked JMP/JSR
  operands symbolised; stale comments fixed (bank-$0D slots $8500-$8506 have callers, etc.);
  11 uncommented entry labels commented; RAM $07C3/$07C7/$07D5-$07D7/$07E3 named.
- review.json: names/summaries/line refs updated, unit MiniGameGunItems added, editorial_audit
  reviewed.  audit ok (1570 regions, 2310 units); verify byte-identical, game.asm sha256 53fc8b7f...
- notes/*.txt are NOT updated with these edits; source/game.asm is authoritative.
  Details: analysis/handoffs/final-acceptance.md.

## Round 3 commentary — see analysis/round-3/commentary/progress.md
## Round 2 commentary — see analysis/round-2/commentary/progress.md
## Round 1 commentary — see analysis/round-1/commentary/progress.md
