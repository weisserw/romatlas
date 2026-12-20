# Round 2 disassembly handoff (pass-002)
- Input pass-001 (6 unknown). Output checkpoint pass-002: validated, byte-identical (analysis/pass-002-verification.json).
- ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
- Applied (analysis/tools/apply_l002.py, map ids 1074-1077, Code/Static, no reachability claim):
  12:$A016, 14:$C08A, 15:$FFDB (L-002a, bank export-block null RTS stubs, conf 0.85); 14:$CBCE (L-002c, orphan
  AreaScrollHandlers no-op RTS, conf 0.75).
- Kept unknown: 15:$FFDC (L-002b, phys 131052) and 15:$F65E (L-002d, phys 128622): lone unreferenced $60 without an
  independent structural constraint; code vs 1-byte data materially ambiguous. Retry only with new evidence.
- Commentary: game.asm "Unknown; unclassified" blocks at 12:$A016, 14:$C08A, 14:$CBCE, 15:$FFDB now Code (need labels,
  e.g. BankTwelveNull/BankFourteenNull/FixedBankNull/AreaScrollNoHandlerOrphan); L-010 (mode 6/8 names) still pending.
- No gameplay this pass; no new toolkit issues (TK-001 unchanged, analysis/toolkit-issues.md).
- Recommendation: commentary for new stubs + L-010; residual 2 bytes need new evidence (likely terminal residuals).
