# Round 3 redirect handoff (attempt r3-a1)

- Status: **finished, correction leads ready -> new round recommended** (not final acceptance yet).
  Input checkpoint **pass-004** (100.00% classified, 0 unknown, map sha256 252c0aed...). ROM, map,
  state, commentary source and configured binary unchanged; only research/lead records written.
  Attempt dir: analysis/redirect/r3-a1/ (review.txt, scan outputs, tools/, evidence/). r1-a1, r2-a1 untouched.
- leads.json pass "redirect r3-a1": added **L026, L027** (ready), updated L025 (history only).

## Ready correction leads (reclassification; classified % unchanged at 100%)
- **L026 (high)** bank 27, region 1514 (phys $374E7-$37626, generic Data 0.85) contains the shop
  item-purchase handlers. ShopBuy (classified) jumps via ItemHandlerTable $B519 (25 words; item ids
  0-$18 from ShopItemList $B4DD) through JMP (JumpPtr) $B4D4. Split:
  Data $374E7-$3755A ($B4D7-$B54A, 116 B: ShopFirstItem $B4D7, ShopItemList $B4DD, ItemPrice $B500,
  ItemHandlerTable $B519) and **Code $3755B-$37626 ($B54B-$B616, 204 B)**. Recursive decode from the 18
  distinct entries: 98 insns, 0 unofficial, 203/204 covered; $B5E7 = unreached RTS after JMP $B605 (L025
  idiom). Artificial purchases (E1/E2): all 18 distinct handlers dispatched, 71 instruction starts in $B54B-$B616 fetched (analysis/redirect/r3-a1/e2_shopall.txt); natural reachability not claimed.
- **L027 (medium)** bank 29, region 1539 (phys $3B98D-$3BA91, generic Data 0.85) = 128-byte 8x8
  (tile,attr) sprite picture table $B97D-$B9FC + **Code $3BA0D-$3BA91 ($B9FD-$BA81, 133 B)** that points
  $8E at $B97D and draws the 48 non-empty cells as OAM sprites around PlayerX/PlayerY-$18. 68 insns,
  133/133, closed branches, RTS before ItemScreen $BA82. No caller found (Static, like L023); not executed.
- Recipes: `python3 analysis/redirect/r3-a1/tools/trav.py 27 B54B B617 <entries>` and
  `... trav.py 29 B9FD BA82 B9FD`; split regions as listed; commentary then documents the shop item
  effects (Money/AddMoneyCapped $B605, $0433/$0435/$0436 capped 99, flags $042F-$0432, $041E, $67).

## Classification soundness review (premises, scope, decisive artifacts)
Whole-map scans (r3-a1/review.txt): control-flow targets from code into non-code 0; misaligned targets 0;
unofficial/BRK in code 0; observed fetches outside code 0; indirect-dispatch tables pointing into data
only the shop table; clean code-like runs in data only regions 1514/1539 (other hits = text/records).
- L025 (8 B, conf 0.5): stands. No reader/edge covers any byte; new in-ROM corroboration of the idiom
  ($B5E7 in proven code). Competitor (1-byte data) has no support either; no discriminating test remains.
- L023 (197 B static, no caller): stands; no contradicting reference found.
- Other generic data: no contradiction beyond L026/L027.

## Commentary/behaviour findings (no classification effect)
- L022 natural route (static): event rects issue C61 shop (areas $10/$11/$12/$15) and C62 duel; Cmd61
  needs $0437 (Cmd64 via script S45). Shop <-> item screen via $07EA. Runtime natural proof deferred:
  value is commentary-only; prior attempt could not walk to the rects (r2-a1 area10 terrain stop).
- Mini-game input: $4017 bit 4 trigger merged into A; ZapperPoll reads light bits -> Zapper on port 2
  (static). Runtime check unavailable (toolkit standard controllers only).
- Enemy->behaviour map and mechanical counters: deferred, no credible cheap method, no structural impact.

## Gameplay (scenarios.json)
All major milestones visited previously; added artificial shop purchases. Natural final-stage clear ->
credits not visited: deferred (credits reached via the game's password route; no structure question).

## Next
Disassembly round 4: apply L026/L027 (verify recipes), then commentary for the 337 changed bytes, then
redirect/final acceptance. Toolkit: no new issues.
- Disk: ~1.7 GB free; scratch 1.2 MB (r3 scratch removed; cited evidence in analysis/redirect/r3-a1/).
