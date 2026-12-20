# Round 3 disassembly handoff (pass-003)

- Input pass-002 -> output checkpoint `pass-003` (maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json):
  validated, byte-identical, map sha256 1c48f0e1d812f05ada57894c1e27fd6b954f07448ef3b7c829e9cfedf05c99b9.
- ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). Incomplete: 15:$F65E (128622), 15:$FFDC (131052).
- Totals: Code 32,982 (9,703 Observed / 23,279 Static), Data 96,102, Padding 1,986, Text 16, Image 131,072. Only PRG 15 changed
  (Code 7211, Data 960, Text 16, Padding 3, Unknown 2).

## Leads
- L-012 VERIFIED/APPLIED: map id 834, phys 123605..123608, 15:$E2C5 `ldx #$05 / bne $E2CB` -> Code/Static conf 0.85,
  label ApplyChrBankRegisters (context prg_banks [-,-,14,15]). Joins ApplyBankRegisters loop at $E2CB (instruction start)
  and returns via its RTS; writes MMC3 R5..R0 (CHR). No reference/consumer; reachability unknown (not claimed).
  Generated source emits `bne $e2cb` as a raw address (byte-identical); commentary may label the target.
- Sweep: 10 fallback Data regions in banks 10-15 screened; none other code-shaped (analysis/disasm/r003/sweep.txt).
- L-002b/L-002d: kept unknown, r002-a rejection review still applies (no new evidence).
- Ready for commentary: L-011, L-012 (describe CHR-only entry), L-013 (internal header field labels).

## Recommendation
Commentary for L-011/L-012/L-013. The 2 residual bytes are expected terminal unknowns unless new evidence appears.
No toolkit issues found this pass (TK-001 unchanged).
