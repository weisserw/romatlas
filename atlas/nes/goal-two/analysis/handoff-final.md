# Final handoff

Game: Goal! Two (NES, NES-GT-USA, Jaleco, 1992). Workflow ended as whole-ROM complete after two rounds and a final editorial pass.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: pass-003 (maps/pass-003.json, same as maps/current.json; state in analysis/state.json), byte-identical. 3,222 regions, 2,092 of them code.
- Commentary: commentary/source/game.asm, rendered from commentary/notes; reading copy commentary/reading-after.asm.
- Coordinator check: `commentary.py audit` ok and byte-identical, 3,222 regions and 2,258 units reviewed. ROM hash unchanged.
- Leads R1-L01 to R1-L07 and R2-L01 to R2-L04 are closed. The rejection reviews in both redirect handoffs were inspected and are sound.

## Limits

- Classification is structural. No caller was located for about 1,460 bytes of code (confidence 0.9), so nothing is claimed about whether it runs.
- Much later-game evidence comes from runs with patched RAM; each record says which. This is no claim of full hardware or game compatibility.
- Commentary can still hold errors: the last reading found about one per 570 instructions, and the 13,776 instructions last read in round 2
  may hold some 20 to 25. Bulk data was checked by structure and consumer, and CHR pages by eye.
- Not run: match type 3 (no located selector), a cup shoot-out decided by buttons alone, a foul or offside caused by buttons alone, and the possible
  endless loop in CoverVacatedZones.
- Open meanings: commentary/uncertainties.md. Toolkit findings TK-001 to TK-006, none blocking: analysis/toolkit-issues.md.

## Reading order

commentary/editorial-audit.md, commentary/uncertainties.md, analysis/gameplay.md, then the phase handoffs and analysis/redirect/*/plan-and-results.md.
