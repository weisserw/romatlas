# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001

No incoming leads. Validated iNES dimensions, reset $8000 initialization, NMI $86CB register frame and IRQ $8764 RTI. NROM [0,1,0,1], lower CPU window minus $7FF0 = physical file offset. Static discovery budget 9000, pages 1000. Initial 4070 candidates grew to 5231 via checked LE tables $9237 (40 commands), $AC35 (three rings), $9F2B (16 direction masks). Handler semantics include script cursor returns, paired coordinate arithmetic and PPU attribute transfers. Only indirect diagnostics $9B05 and $AC32, no budget exhaustion. Rejected $ACBD LDA and $ACBF KIL because DEX/BNE exit guarantees BEQ $ACA1 and indexed tile reads span this table. No conflicting accepted fetches. Verified four isolated contracts via paired hardware shadows, 16-bit pointer arithmetic, repeated high-nibble extraction and demo guard into sound, respectively $8644..865C, $9CAD..9CBA, $ABF7..ABFB and $AF37..AF3A. Callers unproven. No observed provenance assigned to static ranges.

Reviewed indexed references, repeated formats and endpoints. See map evidence for individual extents. Generic FF intervals CPU $B91B..B96F and $BFF0..BFF9 abut initialization, tile layouts and vectors. No independent fill purpose assumed. Script selection and unused cells unresolved semantically. Artificial progression established ring and results behavior only. See scenarios.json and pass-001-fetches.json. No unknown complement or retry lead. Header 16 data, PRG0 6565 code + 1627 data, PRG1 4073 code + 4119 data, CHR0 8192 image, all zero unknown. [Verification](pass-001-verification.json) confirmed byte identity. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 1 redirect — pass-001

[Investigation and evidence](redirect/r1-roster/result.md) confirmed the round shortcut, resolved the shifted portrait extent and matched pose-seven script operands to the two strides without lookup tables. Direct transfers, vectors and saved fetch samples agree with source. No classification changes or open leads.
