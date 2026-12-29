
## Pass 001 · verified, incomplete

ROM classification: 99.99% (262127 / 262160 bytes classified; 33 bytes unknown).

44,695 code bytes (35,187 Static and 9,508 Observed), 217,432 non-code (126,212 Data, 90,112 Image, 1,108 Text). Unique physical instruction starts sampled 4,583. No incoming leads or prior rejections. [Evidence](pass1/evidence.md) and [scenarios](scenarios.json) cover natural Astro-Grover, all menus, late arithmetic and shapes, letter wheel and terminal duck/tub sequence using RAM edits. Natural completion of those shortcuts remains untested.

Classified/unknown by physical 8 KiB PRG bank

0 8192/0, 1 8189/3, 2 8192/0, 3 8185/7, 4 8192/0, 5 8188/4, 6 8186/6, 7 8188/4, 8 8192/0, 9 8189/3, 10 8192/0, 11 8189/3, 12 8192/0, 13 8189/3, 14 8192/0, 15 8192/0. Header 16/0. CHR 0–15 each 8192/0.

Remaining file offsets inclusive and redirect questions

- 04007–04009, 08007–08009, 0C007–0C009, 10007–10009, 14007–14009, 18007–18009, 1C007–1C009. Seven identical JMP $FFF0 forms after reset stores. Ordinary MMC1 reset forces the final bank before this fetch. Evaluate the **structural** restart contract of these copies against literal filler using the shared reset template, vectors and X preservation, separately from execution.
- 07C2A–07C2D at $FC1A in [0,1,2,3]. LDA $5D then zero-displacement BEQ into $FC1E, preceded by JMP $FC1E. Compare related object state handlers for a timing or alternate-entry contract.
- In [4,5,6,7], 0B210 and 0E0BD are isolated RTS values at $B200 and $E0AD. Check return conventions and possible shared tails around the former and a three-byte palette just before the latter. 0C6CC–0C6D0 at $C6BC has PLA PLA LDA #$FF RTS, suggesting stack escape near $C63B, but distinguish an intended unwind from an orphan fragment by comparison with callers. 0E00E at $DFFE is FF before marker $83 between exhaustive branches and $E000. Test half-bank alignment against $9FFF and neighboring tag layouts. These need comparative reasoning beyond direct-flow discovery. No repeated gameplay indicated.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. map.validate, map.save and map.export successful. [Checkpoint map](../maps/pass-001.json) SHA-256 bf2d32d00c34200a9a87b5908ea33320df2ffdeaba49e92641f11c6578891dc9 equals current export. Input SHA-256 unchanged. [Assembly](../generated/pass-001/game.asm) awaits full commentary. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.
