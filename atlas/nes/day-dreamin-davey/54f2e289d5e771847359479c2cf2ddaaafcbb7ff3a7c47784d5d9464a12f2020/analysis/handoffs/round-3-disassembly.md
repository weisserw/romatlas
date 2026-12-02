# Round 3 disassembly handoff

- Input pass-003 (345 unknown). Output checkpoint **pass-004** (maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json: ok, byte_identical, map sha256 252c0aed...ec5e6). maps/current.json = pass-004.json; analysis/state.json saved and validated.
- ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Leads consumed (leads.json, investigation.md "Round 3 disassembly"):
  - L022 verified: 137 B Code Static, fixed bank 31, regions StillTextNmi $F462-$F47C, Sprite0SplitTop $F496-$F4A9, ShopNmi $F4FE-$F526, DuelNmi $F566-$F590, CallB0D_8557 $F591-$F596. Installer immediates independently re-decoded; execution only in artificial scenarios (r2-a1 E4), natural reachability not claimed.
  - L023 verified: 197 B Code Static conf 0.85, reachability unknown: EndScriptClearRequest $87B6, DrawMetasprite2 $89AD, PointInHazardAtScreen $8C23 (bank 26), SlowPlayerMoveDown $A036 (27), DefeatRemoveSpecialClr0587 $8DEB (28), AttackNoDamageSpark $B687 (29), ClearAttrWork $D626 (30).
  - L024 verified: 3 B Data PalCycleColours_F3D6.
  - L025 verified (low confidence 0.5): 8 B duplicated terminators as Code Static ($A98D b13, $A8A9-$A8AB b27, $9B2B b28, $BF01 b29, $EFDE/$F03B b31); review recorded; reopen only if a reader covering one of them is found.
- No gameplay/emulator runs this pass; scenarios.json unchanged.
- Remaining for commentary: comment/label the 19 new regions (ids 1550-1568) in the readable source; editorial gates unchanged. Redirect: optional review of L025 low-confidence decision; no open classification leads.
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md, TK-001..TK-004 unchanged).
- Disk: ~1.7 GB free; scratch 1.2 MB (scratch/r2 retained: cited by state.json evidence).
