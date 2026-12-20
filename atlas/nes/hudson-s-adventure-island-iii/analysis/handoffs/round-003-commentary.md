# Round 3 commentary handoff (checkpoint pass-003)

- Status: current-source readability COMPLETE for pass-003. Map changed vs round-2 baseline (L-012), so the whole
  round-2 commentary was preserved at analysis/round-2/commentary/ (round 1 stays in analysis/round-1/) and a fresh
  baseline prepared (commentary.py prepare; 1079 scaffold entries). Editorial audit intentionally pending (final acceptance).
- Carried: notes/*.txt (bank:address keyed), progress.md, uncertainties.md. Diff vs round-2 source is limited to
  15:$E2C5-$E2D7, the internal header, StageSkipRoomFrame, GameplayIslandClear and two RAM notes.
- Invalidated/rewritten: entry 123605+4 (15:$E2C5) Data note -> Code ApplyChrBankRegisters (L-012); shared loop head
  labelled ApplyBankRegistersFromX. No caller known; reachability not claimed.
- Applied: L-013 (field labels $FFE0-$FFF9; checksums verified, size/board/licensee meanings tentative), L-011
  (area-$0B-only PlayerForm increment on EXIT), boss facts (areas $18-$1F, HP 20, axe -4, BossState $FE -> sub-state 10).
  leads.json: L-011, L-013 -> done (backup analysis/round-2/leads.before-round3-commentary.json).
- Verification: commentary.py verify byte_identical=true (commentary/verification.json); reading-after.asm refreshed;
  review.json 1079/1079 reviewed, 926 units; cgaps.py: generic=0 cont_no_comment=0 numsuffix=0 rawram=0
  (autodata=1 = iNES_header). Remaining ranges: none.
- Open questions for redirect: why EXIT from area $0B alone changes PlayerForm (movement mode 1; which form/item
  does the player get?); placed-object identities in the stage-skip room; any caller of ApplyChrBankRegisters
  (expected none). Residual unknown bytes 15:$F65E/15:$FFDC unchanged. No toolkit issues.
