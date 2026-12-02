# Final acceptance (commentary editorial audit) — DONE

- Input: checkpoint **pass-005**, 100.00% classified (393232/393232, 0 unknown), map sha256
  aac23449fedea787fdfe746b27d13e275226c8c49dbda2f3b01aacb55f9d8bd6 (maps/current.json unchanged).
  Not modified: input/game.nes, maps, analysis/state.json, commentary/manifest.json,
  phase1-state.json, baseline.json, before/, toolkit. No archive/cleanup run.
- Scope: L028 application plus a targeted editorial audit over the whole current
  commentary/source/game.asm, reusing round-4 review credit (no whole-source reread).

## L028 (verified, applied)
- ROM re-checked: ItemSlotTable (phys $3C31F, 57 B) max value $31; password check clears
  ItemCount,Y for Y=$31..0; phys $37B83 = `28 2A 29 2B 01 02 06 07`; CollectOverlayItems
  gives +4 for item $2D (cap $8B93[$2D] = $14); ItemSlotTable[$28..$2D] = $22..$27.
- Source: ItemCount = [50 bytes] $040D-$043E. Renamed ShopFlag15/16/17/18 ->
  GunItem1Shot/GunItem6Shots/GunItem2Shots/GunItem7Shots ($042F-$0432, items $28/$29/$2A/$2B),
  ShopItem14Count -> Item2CCount ($0433), RedeemPacked -> PickupTally2D ($0434); handlers
  ShopBuyGun1Shot/6Shots/2Shots/7Shots, ShopBuyItem2C, ShopRedeemPickupTally. New constants
  MiniGameGunItems $BB73 / MiniGameGunShots $BB77 used by StartMiniGame (priority $2B=7,
  $29=6, $2A=2, $28=1, none=0). DefeatObject's $2A->$2E reward swap explained (label
  DefeatObject_Gun2NotOwned). "Gun" is an interpretation (duel + Zapper shots).
- Gameplay finding folded in at MiniGameFrame and uncertainties.md: final duel won
  (artificial, Zapper simulated) -> script $53 -> credits -> new-game restart.

## Editorial scans and fixes
- Address-only labels: 21 B0C/B0D jump-table slots and 43 CallB0x trampolines renamed after
  their targets (map in scratch/final-acceptance/label-renames.json was used, then removed;
  the full rename list is reflected in review.json unit names).
- 18 raw `jmp/jsr $xxxx` into banked entries replaced by existing labels after checking the
  selected bank (B0C_JT_OpenText/PrintTextLine, B0A_JT_*, B0E_JT_DamagePlayer, SfxEntry_*,
  LoadAreaSpritePaletteEntry, ResetPlayerAnimation, RecentreAfterLanding, B0C_JT_AddScore,
  B0D_JT_UseItem16/ClearCommand/GiveItem3, SpriteOffsetClip); related labels renamed
  (CallB0A_ResetScore, Cmd20_UseItem16, Cmd1F_ClearCommand, Cmd0D_GiveItem3, ...).
- Stale/contradicted comments fixed: bank-$0D slots $8500/$8503/$8506 do have callers
  (commands $20/$1F/$0D); $8FDD/$B34B/$07C5 references; misleading DefeatEndSpecial ->
  DefeatMoveOverlay_StoreY/AddX/Done; EnterBank01_8D03 -> CallB01_DrawItemIcons.
- 11 top-level labels without any explanation got short comments.
- RAM: named unambiguous roles StillSpritePal $07C3, WalkerX $07C7, StillSlideDir/Steps/X
  $07D5-$07D7, ScriptWaitMode $07E3. ~150 raw RAM addresses remain numeric (shared scratch
  or unresolved flags; mechanics commented locally; listed in commentary/uncertainties.md).
- No TODO/FIXME left; remaining "no caller" notes were re-checked as still accurate
  ($8518, TrampolineB0D_*, $07DB has only writers in PRG).
- review.json: unit names/summaries updated for renames; source line refs remapped by
  diff (all label-named units point within 12 lines of their label); new unit
  MiniGameGunItems (phys 228227, 8 B) in region-1519; editorial_audit = reviewed.

## Results
- `commentary.py audit`: ok, byte_identical, reviewed_regions 1570, reviewed_units 2310,
  editorial_audit true (commentary/audit.json).
- `commentary.py verify`: ok, byte_identical; game.asm sha256
  53fc8b7f69467d789138886e4628ec1ead909a9eedaca8c41275eb10d54f735e.
- reading copy commentary/reading-after.asm refreshed by audit.

## Residual uncertainties (explicit in source/uncertainties.md)
- Enemy -> ObjState mapping; meanings of $07C1/$0782/$0623/$07A7 and other raw RAM bytes.
- DrawSpritePicture (L027) and L023 code reachability unknown; L025 conf-0.5 lone terminators.
- Item/gun identities and Item2CCount effect; real Zapper input untested (TK-001).

## Readability status
- All classified source is labeled and commented to the commentary standard with explicit
  uncertainty where meaning is unresolved; editorial gate passed. Note: commentary/notes/*.txt
  (inputs of the workspace tool tools/cm.py) do not contain these final-acceptance edits;
  commentary/source/game.asm is authoritative and must not be re-emitted from notes.
