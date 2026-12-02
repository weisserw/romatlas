# Round 4 redirect handoff (attempt r4-a1)

- Status: **finished** (resumed once after an interruption, from the saved frontier; completed
  scans and E1-E3 were not replayed). Recommendation: **terminal: proceed to final acceptance
  (editorial audit + verification)**.
- Input checkpoint **pass-005**: 100.00% classified (393232/393232, 0 unknown), map sha256
  aac23449..., maps/current.json = analysis/state.json. ROM, map, state, commentary source and
  configured binary unchanged; only research/lead/scenario records written.
- Attempt dir: analysis/redirect/r4-a1/ (notes.md = full record; dic.txt, orphans.txt, xyptr.txt,
  shopflags.txt; tools/; evidence/). r1-a1..r3-a1 untouched.
- leads.json pass "redirect r4-a1": added **L028** (ready, commentary-only, 0 bytes); attempts
  appended to L023/L025/L027 (status unchanged). No classification lead.

## Findings
- Static whole-map scans new this round (fall-through into non-code, abs reads from code into code,
  inline-argument callees, LDA/STA immediate pointer pairs, LDX/LDY pointer pairs, orphan code entries
  without any fall/branch/JSR/JMP/edge/word/word-1/split reference): **no contradiction**. The one
  fall-through hit (bank 21 $B9DF BNE after LDA #$F8) is always taken; pointer-pair hits into code are
  coordinate pairs; orphan code regions are documented unused JT slots, NMI handlers installed via
  LDX/LDY, L023/L025/L027.
- **L028** (commentary): ItemCount is 50 bytes ($040D-$043E; ItemSlotTable values up to $31, password
  clear loop Y=$31). ShopFlag15/16/17/18 = item slots $28/$29/$2A/$2B read by StartMiniGame (gun ->
  MiniGameShots 1/6/2/7) and the item screen; ShopItem14Count = item $2C slot (item-screen count,
  password gift); RedeemPacked = item $2D slot, written by CollectOverlayItems (+4 per pickup).
- Gameplay: **final duel won -> script $53 -> ending credits -> new-game restart observed** (artificial:
  Zapper hit simulated by RAM, E3/E4). Script-$4E injection (E1) and pad-only duels (E2*) did not end the
  game. scenarios.json: new milestone `final-duel-ending` (visited).

## Compact soundness/rejection review (for terminal recommendation)
- Premises: every byte is classified; remaining doubts are (a) L025 8 B conf 0.5 lone terminators,
  (b) L023 197 B and L027 133 B static code without caller, (c) semantic commentary questions.
- (a) Competing reading (1-byte data) has no consumer: table bases start exactly after these bytes
  ($9B2C, $BF02, $EFDF) or the next byte is code; no word/word-1/split/LDX-LDY reference (orphans.txt,
  xyptr.txt). Counterexample scope: one byte each, no effect on neighbours. No discriminating test
  exists (no reader or edge can be produced). Stands.
- (b) Structure proven by closed decodes (r2/r3); raw PRG search finds no FD B9/FC B9 reference to
  DrawSpritePicture and no reference to L023. Reachability stays "unknown"; classification does not
  depend on it (goal.md "Structural evidence and reachability").
- (c) Resolved statically where evidence exists (L028). Deferred, with reasons: enemy->ObjState map and
  $07C1/$0782/$0623/$07A7 meanings (commentary-only, no concrete method beyond source reading, no
  structural impact); natural walk to shop/duel rects (route known statically, ending now observed;
  diminishing prospects); real Zapper input (TK-001, standard controllers only).
- Decisive artifacts: analysis/redirect/r4-a1/{dic,orphans,xyptr,shopflags}.txt, notes.md;
  analysis/redirect/r3-a1/review.txt; leads L023/L025/L027 records.

## Next
- Final acceptance: apply L028 in the editorial audit (rename/describe RAM symbols, comment $BB73/$BB77
  in StartMiniGame), then commentary verify + byte-identical verification. No new disassembly round.
- Toolkit: no new issues (TK-001..TK-004 unchanged).
- Disk: ~1.7 GB free; scratch 1.2 MB (r4 snapshots removed; the cited duel-won snapshot promoted to
  analysis/redirect/r4-a1/evidence/final_duel_won.json, ~6 MB).
