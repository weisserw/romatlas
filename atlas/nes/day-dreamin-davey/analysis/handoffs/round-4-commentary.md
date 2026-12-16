# Round 4 commentary handoff

- Status: **completed** (current-source readability scope).  ROM classification (separate):
  100.00% (393232/393232, 0 unknown; pass-005, maps/current.json = analysis/state.json,
  sha256 aac23449...).
- Round-3 commentary preserved in full at analysis/round-3/commentary/ (+ analysis/round-3/
  tools/, round-3-commentary.md); round-1/round-2 copies untouched.  Fresh baseline prepared
  (1570 scaffold entries, byte-identical).
- Verification: `python3 /root/romatlas/scripts/commentary.py verify <ws>` -> ok,
  byte_identical (source sha256 9df189c3...).  Reading copy refreshed
  (commentary/reading-after.asm).  editorial_audit pending (final acceptance only).
- review.json: 1570/1570 reviewed, 2309 units; 1566 carried from round 3 by physical range
  (18 revised_in round-4), 4 new entries (the split data/code regions).

## Scope
- All round-3 annotations re-applied by physical offset (17,695 instruction starts unchanged).
- New: shop tables + 18 item handlers (bank 27 $B4D7-$B616) named by effect; SpritePictureTable
  + DrawSpritePicture (bank 29 $B97D-$BA81, no caller known).  New RAM symbols for the shop
  counters/flags (DrainTimer, ShopBoughtIndex, ShopUnlocked, Redeem*, ShopFlag15-18, ...).
- Redirect r3-a1 findings folded in: Zapper on port 2 (ZapperPoll/ReadJoypad/uncertainties),
  shop natural route via event rects + ShopUnlocked/script $45 (Cmd61, Cmd64, handler header).
- Details: commentary/progress.md.

## Unresolved / for redirect
- Readers of ShopFlag15/16/18 and ShopItem14Count, writer of RedeemPacked: none found in code
  (maybe script-driven or unused).  ShopBuyEnergyCap10 lowers energy (purpose unknown).
- DrawSpritePicture reachability; natural shop/duel visits; Zapper not testable (standard
  controllers only).  Older open items (enemy -> ObjState map, $07C1/$0782/$0623/$07A7) unchanged.

## Remaining gaps
- None in current-source readability.  Final editorial acceptance (audit) still to do.
- Toolkit: no new issues.  Scratch: nothing left from this pass.
