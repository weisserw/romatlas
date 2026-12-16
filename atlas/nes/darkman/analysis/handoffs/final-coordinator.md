# Final coordinator handoff (goal.md workflow)

Outcome: **workflow terminal — justified INCOMPLETE** (not whole-ROM completion).
ROM classification completion is NOT claimed complete.

- Game: Darkman (NES USA), MMC1, 128 KiB PRG / 128 KiB CHR.
- Rounds run: 3 (disassembly -> commentary -> redirect each), plus a round-3b commentary editorial resume.
- Final checkpoint: pass-003 (maps/pass-003.json == maps/current.json == analysis/state.json);
  verification analysis/pass-003-verification.json: ok=true, byte_identical=true.
- ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown) — exact 99.998856%.
  Code 44828, Data 217268, Padding 61, Unknown 3.
- Unknown residuals (exact): 0x001EA (bank 0 $81DA), 0x184DC (bank 6 $84CC), 0x1EF1D (bank 7 $EF0D);
  each a lone $60 directly after a terminal instruction, unreferenced.
- Rejection review: analysis/handoffs/round-02-redirect.md and analysis/handoffs/round-03-redirect.md
  (decisive artifacts analysis/redirect/r02/residual-refs.json, convention.json, analysis/redirect/r03/avenues.json).
  Coordinator inspection: sound — branch/jump/indirect/RTS-trick (addr-1)/pha-push/table/RAM-copy entries and
  copy correspondence all negative; the only positive observation is the opcode value ($60 is also the blank
  tile value), so code vs data remains materially ambiguous. No corrected inference or discriminating test remains.
- Commentary: current-source readability complete across all classified source; latest verify
  commentary/verification-round03b.json ok, byte_identical (source sha256 ca72858e...); reading copy
  commentary/reading-after.asm. Handoffs round-0{1,2,3}-commentary.md, round-03b-commentary.md.
  Final editorial audit is reserved for final acceptance/archive (not run here).
- Gameplay coverage: analysis/scenarios.json, analysis/gameplay.md (all stages via RAM $0499 patch, credits,
  CONTINUE, 2P start, derm stage-select cheat confirmed, boss types spawned; natural boss fight not completed —
  arena floor collision obstacle after artificial pit bridge, S-r03-boss49-pitbridge).
- Leads: analysis/leads.json (L001-L015 consumed/resolved; L004/L005 non-classification notes; no ready leads).
- Toolkit findings: analysis/toolkit-issues.md — NES-001 confirmed bug (emulator.input ignores button/pressed),
  NES-002 missing feature (MMC1 static discovery conservative), NES-003 missing feature (trace slowdown). None blocking.
- Workspace helper scripts: tools/ (walker, plausibility rule, tools/cm.py commentary generator).
- Archive selection: archive-options.json (no archive executed; no cleanup).

## Round 4 addendum (2026-12-01) - user-authorized residual fallback and final acceptance

The text above is the historical terminal-incomplete handoff and is preserved unchanged. Afterwards the user
explicitly authorized a batch-only fallback for the <= 10 residual bytes (record: analysis/handoffs/residual-fallback.md).
- Checkpoint pass-004 (maps/pass-004.json == maps/current.json == analysis/state.json, sha256 c198ddeb...):
  ok=true, byte_identical=true (analysis/pass-004-verification.json).
- Map classification: 262160 / 262160 bytes classified, 0 unknown (Code 44828, Data 217271, Padding 61).
  **Proven classification: 262157 bytes** (Observed/Static). **Manual user-directed fallback: 3 bytes**
  (0x001EA, 0x184DC, 0x1EF1D; generic Data, unknown meaning, confidence 0.1). The fallback is not evidence;
  the code-vs-data ambiguity of these three lone $60 bytes remains unresolved.
- Commentary round 4: re-prepared on pass-004; round-3b commentary preserved in analysis/round-3b/ (checksums
  analysis/round-3b.sha256). 1085/1085 regions and 1196 units reviewed; final editorial audit commentary/editorial-audit.md;
  `commentary.py audit` ok=true, byte_identical=true, editorial_audit=true (commentary/audit.json, source sha256 2e98bfa0...).
  Handoff analysis/handoffs/round-04-commentary.md.
- Remaining explained uncertainties: commentary/uncertainties.md. Toolkit findings unchanged (NES-001 bug; NES-002, NES-003
  missing features; none blocking). Archive selection: archive-options.json. No archive, cleanup or publication executed.
