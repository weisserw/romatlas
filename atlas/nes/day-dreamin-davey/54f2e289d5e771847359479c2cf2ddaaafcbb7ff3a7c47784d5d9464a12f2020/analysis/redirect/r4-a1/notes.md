# Redirect r4-a1 notes (round 4, input checkpoint pass-005)

Checkpoint: pass-005, 100.00% classified (393232/393232, 0 unknown), map sha256 aac23449...,
maps/current.json = analysis/state.json. Commentary round 4 complete (review.json 1570/1570).
Nothing in ROM/map/state/source/toolkit was modified. Attempt was interrupted once and resumed
from the saved frontier (scans + E1-E3 done); resume added E4, shopflags.py and this record.

## Static scans (new checks, not run in r3-a1)
All scripts run from the workspace root; outputs in this directory.
- tools/dic.py -> dic.txt
  - F (code region ending in a non-terminal insn): 1 hit, region 151 (bank 21 $B9C6-$B9E0) ends
    `LDA #$F8 / STA $0200,X / BNE` -> Z is always clear after LDA #$F8, so the BNE is always taken;
    the following $FF padding is not a fall-through target. No issue.
  - D (abs reads from code into code): none. I (inline-argument callees): none.
  - P (lda #lo/sta zp, lda #hi/sta zp+1): hits into Data are real table pointers (e.g. $B97D
    SpritePictureTable, $F3D6). Hits into Code ($D344/$D355/$D380, $B464, $A810, $F304) are
    coordinate pairs (SpriteX/SpriteY, PlayerX/PlayerY, OverlapBX/BY, ...), checked in source - not
    pointers. No data hidden in code.
- tools/xyptr.py -> xyptr.txt (LDX/LDY/LDA immediate pointer pairs). Real code pointers found are
  NMI-handler installs already documented: StillTextNmi $F462 (installed at $DF89, $E573), ShopNmi
  $F4FE ($CBEA), DuelNmi $F566 ($F5F5), $FE66 ($FE3B), $C042/$C7E9 (JT entries). Rest = coincidences or
  documented data pointers. No new code target.
- tools/orphans.py -> orphans.txt (Code regions without fall-through/branch/JSR/JMP/observed edge/
  word/word-1/split-table reference): 22 regions. All are already explained in source: unused
  jump-table slots ($8066.., $8203.., $8218 bank 28 `jmp B0E_ReturnNop`), NMI handlers installed via
  LDX/LDY (above), the L025 lone terminators ($9B2B, $BF01, $F03B; the listed "split candidates" are
  random lo/hi byte coincidences for 1-byte targets), L023 code, DrawSpritePicture (L027).
- DrawSpritePicture $B9FD (bank 29): raw PRG search for bytes FD B9 / FC B9 (JSR/JMP/word/RTS-word)
  -> none; the only `B9 FD` hits are LDA abs,Y opcodes. No caller anywhere: reachability unknown stands.

## ItemCount slot semantics (resolves commentary open questions; no classification effect)
tools/shopflags.py -> shopflags.txt (every abs / abs,X / abs,Y access to $0400-$0440).
- ItemSlotTable $C30F (bank 30, 57 B) maps item id -> ItemCount index; values reach $31, and
  PasswordScreen clears ItemCount,Y for Y=$31..0 (bank 25 password check, loop `ldy #$31 / sta ItemCount,y / dey / bpl`). So ItemCount is a
  50-byte array $040D-$043E, not 32 bytes; $042F-$043E are ordinary item-count slots:
  item $28->$042F (ShopFlag15), $29->$0430 (ShopFlag16), $2A->$0431 (ShopFlag17), $2B->$0432 (ShopFlag18),
  $2C->$0433 (ShopItem14Count), $2D->$0434 (RedeemPacked), $2E->$0435 ThrowChargesB, $2F->$0436
  ThrowCharges, $30->$0437 ShopUnlocked, $34->$043B, $36->$043C Money, $37->$043D, $38->$043E.
- Readers of $042F/$0430/$0432: StartMiniGame (bank 27 $BB7B) loops X=3..0 over items $BB73 =
  [$28,$2A,$29,$2B] -> ItemCount[ItemSlotTable[item]]; the highest owned sets MiniGameShots from
  $BB77 = [1,2,6,7]. So shop items $15/$17/$16/$18 are mini-game guns giving 1/2/6/7 shots.
  Also generic readers: DrawItemCounts/DrawItemScreen (bank 29, per-area item lists $BB90: set at +$0C =
  $2C,$2A,$2B,$38; +$1E = $27,$28,$29; +$30 = $2D,$2E,$2F,$36), ContactThief_Loop, PasswordScreen_GiveItems.
- ShopItem14Count $0433 (item $2C): read by the item-screen count display; given 1 by a password
  record ($B237 pairs include $2C:1). Effect beyond display not established.
- RedeemPacked $0434 (item $2D) writer: CollectOverlayItems (bank 28 $8B3x-$8B7x): picking overlay item
  $2D does `cpy #$2d -> 3x INC + 1x INC ItemCount,X` = +4 per pickup (cap $8B93[$2D] = $14); shop item 7
  pays out count/4 (bits 2-7) = one money unit per pickup. Password records also give $2D:4.
- Commentary correction: rename/re-describe these RAM symbols and widen ItemCount to [50 bytes]. -> L028.

## Gameplay experiments (all ARTIFICIAL, untraced)
- E1/E1b (tools/e1_s4e.py): traces/snaps/final.json + ScriptNumber $000F=$4E, A every 60 f, 3000/3600 f.
  Result: back to Dentist gameplay (frames e1_*, e1b_*); no ending. Negative.
- E2 / E2aim / E2gun (tools/e2_finalduel.py; start evidence/final_area12_play.json = area $12 play):
  $07BF=7, $07BE=1, $65=6, $34=$62 (Cmd62 duel), tap A; aim variant writes CursorX $0592=$28,
  MenuCursor $0536=$BE before each tap; gun variant sets $0432=1 (7 shots). Duel ran but no win:
  standard pad gives no Zapper hit; E2 returned to the Dentist screen, E2aim/E2gun ended on a Greek-
  temple area screen (frames e2*_*; meaning of that transition not established). Negative.
- E3 (tools/e3_zapsim.py, log evidence/e3.log): same duel start; at f70 write MiniGameShots $07BB=7,
  $07BA=0 (target 0, the only $BE52 entry with nonzero end timer), $04=1 (trigger pending) and
  Joy2TriggerOff $0799=2 (argv[4]; address inferred from the script's documented role), so ZapperPoll
  reads the $4017 light bit as 0 = light seen -> hit. Result: round won, MiniGameIndex 7->8, ScriptActive
  $53 (bank 12 script S53 @ $BBF7), NMI $C042 still scenes: cowboy portrait, then classroom (Davey wakes).
  End snapshot promoted: evidence/final_duel_won.json.
- E4 (tools/e4_continue.py, log evidence/e4.log, frames e4_*): import final_duel_won.json, 3600 f, A every
  60 f. Result: music $15, credits text over the school image (e4_1800 "JOE BUFFINGTON / LANCE
  THORNBLAD", e4_2400 "AND SCULPTURED SOFTWARE."), then at ~f2580 PlayState 1 / stage 1 / script $51 =
  game restarts with the new-game intro. => final duel win -> script $53 -> credits -> restart chain
  observed. Artificial (Zapper outcome simulated by RAM; Zapper itself untestable, TK-001).

## Dispositions of remaining open questions
- Readers ShopFlag15/16/18, ShopItem14Count, writer RedeemPacked: RESOLVED statically (above), L028.
- DrawSpritePicture reachability: no reference of any kind in PRG; stays "unknown" (structure is
  independently proven, L027). No further method (no selector/pointer exists to trace).
- Natural shop/duel visits: route is static (r3-a1); walking to the event rects failed in r2-a1
  (terrain). The duel/credits chain is now observed artificially; a natural walk adds no structural
  or commentary fact. Deferred: diminishing prospects.
- Zapper: toolkit standard controllers only (TK-001); outcome simulated via RAM instead (E3).
- Enemy->ObjState map, $07C1/$0782/$0623/$07A7: commentary-level semantics; no classification
  impact, no concrete cheap method beyond the per-object handler reading already in source. Deferred.
- L025 (8 B, conf 0.5) and L023 (197 B): orphans/word/xy-pair scans found no reference, consistent with
  the prior review; no discriminating test exists. Stand.
