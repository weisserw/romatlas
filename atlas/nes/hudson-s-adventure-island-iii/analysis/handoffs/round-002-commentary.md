# Round 2 commentary handoff (checkpoint pass-002)

- Status: current-source readability COMPLETE for pass-002. Map changed vs round-1 baseline, so the whole
  round-1 commentary was preserved at analysis/round-1/commentary/ and a fresh baseline prepared
  (commentary.py prepare; 1079 scaffold entries). Editorial audit intentionally pending (final acceptance).
- Carried: notes/*.txt (bank:address keyed, so all names/comments/review summaries carried by physical
  position), progress.md, uncertainties.md. Source diff vs round 1 is limited to the changed ranges and renames.
- Invalidated/rewritten: the 4 old unknown scaffold entries (98342+1, 114842+1, 117726+1, 131051+2).
  New Code labels BankTwelveNull, BankFourteenNull, FixedBankNull (null export RTS stubs) and
  AreaScrollUnusedNoHandler (orphan no-op). 15:$FFDC and 15:$F65E stay Unknown with honest notes.
- L-010 applied (lead done): mode 6 -> BossSkipRoom*, mode 8 -> StageSkipRoom*; door kinds 1/2/3/other
  documented; redirect r001-a facts added (natural ending trigger in GameplayIslandClear; modes 11/12 unused).
- Verification: commentary.py verify byte_identical=true (commentary/verification.json); reading-after.asm
  refreshed; review.json 1079/1079 reviewed, 925 units; cgaps.py: generic=0 cont_no_comment=0 numsuffix=0
  rawram=0 (autodata=1 = iNES_header). Remaining ranges: none.
- New redirect question: L-011 (low; mode-8 room objects and PlayerForm increment on EXIT from area $0B).
  Open leads otherwise unchanged (L-001, L-002b/d residual bytes, L-003/4/7). No toolkit issues.
