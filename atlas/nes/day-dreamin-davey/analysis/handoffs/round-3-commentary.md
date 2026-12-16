# Round 3 commentary handoff

- Status: **completed** (current-source readability scope).  ROM classification (separate):
  100.00% (393232/393232, 0 unknown; pass-004, maps/current.json = analysis/state.json,
  sha256 252c0aed...).
- Round-2 commentary preserved in full at analysis/round-2/commentary/ (+ analysis/round-2/
  tools/, round-2-commentary.md); round 1 untouched at analysis/round-1/.  Fresh baseline
  prepared (1568 scaffold entries, byte-identical).
- Verification: `python3 /root/romatlas/scripts/commentary.py verify <ws>` -> ok,
  byte_identical (commentary/verification.json).  Reading copy refreshed
  (commentary/reading-after.asm).  editorial_audit pending (final acceptance only).
- review.json: 1568/1568 reviewed, 2271 units; 1549 carried from round 2 by physical range,
  11 marked revised_in round-3, 19 new entries.

## Scope
- All round-2 annotations re-applied by physical offset (no instruction boundary changed).
- New: L022 NMI handlers (StillTextNmi, Sprite0SplitTop, ShopNmi, DuelNmi, CallB0D_8557);
  L024 PalCycleColours; L023 static code (EndScriptClearNumber, DrawMetasprite2B0D,
  PointInHazardAtScreen, SlowPlayerMoveDown, DefeatRemoveSpecialResetLimit,
  AttackNoDamageSpark, ClearAttrWork) described with "no caller found"; L025 lone RTS /
  duplicate JMP bytes noted as low-confidence, unreached code.
- Former L020 "unclassified" notes no longer appear in source or uncertainties.md.
- Corrections to carried prose: $07BD = StillSplitY (sprite-0 split line, not a timer);
  Command_CBDD -> Cmd61_ShopScreen; slot $8557 now has a caller (DuelNmi); ShopFrame
  trampoline called by ShopNmi.  Details: commentary/progress.md.

## Unresolved / for redirect
- Reachability of L023/L025 entries (no caller known); L022 handlers ran only in artificial
  scenarios.  An Execute trace over long natural play could confirm.
- Duel/mini-game input (light gun vs d-pad), enemy -> ObjState mapping, mechanical-only
  counters ($043E, $07C1, $0782, $0623, $07A7, ...) unchanged from round 2.

## Remaining gaps
- None in current-source readability.  Final editorial acceptance (audit) still to do.
- Toolkit: no new issues.
