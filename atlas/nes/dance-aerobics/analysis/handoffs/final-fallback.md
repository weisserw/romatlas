# Final handoff: user-authorized residual fallback and final acceptance (2026-11-30)

Supersedes the *status* in final-coordinator.md (kept unchanged as the round-3 terminal-incomplete
record and its rejection-review assessment). Nothing in that record is withdrawn.

## Explicit user authorization
The batch user explicitly authorized a batch-only exception: when at most 10 physical ROM bytes remain
unclassified, mark them as generic Data with unknown meaning, Manual provenance. This overrides, for these
residual bytes only, the workspace rule that further structural proof is required. It is a user-directed
fallback, not an observed or statically proven data role.

## Fallback record (exact)
| File offset | Length | CPU / bank | Byte | Kind / provenance | Prior status |
|---|---|---|---|---|---|
| 0x6EB2 (28338) | 1 | $AEA2, PRG bank 3 | $60 | Data / Manual, no label | unknown; lead L002b blocked |
| 0xF868 (63592) | 1 | $F858, fixed PRG bank 7 | $60 | Data / Manual, no label | unknown; lead L003 blocked |

Complement verified before editing: exactly these 2 bytes were unknown in pass-003 (2 <= 10).
Prior ambiguity: no reference, read or fetch found (round-1/2/3 redirect rejection reviews; r1-a1 run5.out,
r2-a1 refscan.out and survey60.out, r3-a1 notes.md). A leftover RTS and a stray data byte predict identical
observations, so code vs data remained materially ambiguous. The fallback does not resolve that ambiguity.
Applied by analysis/tools/fallback_residual.py (specs in fallback_residual_specs.py, included by regions_data.py).
ROM bytes were not modified.

## Result
- Map pass-004: maps/current.json == analysis/state.json (sha256 31e92671...), validates; checkpoint
  byte_identical true (analysis/pass-004-verification.json, generated/pass-004).
- Bytes with a region: 98320 / 98320 (0 unknown). **Proven classification (evidence-backed Observed/Static):
  98318 / 98320 (99.998%)**: Code 9442 (Observed 7840, Static 1602), Data 34127, Padding 21981, Image 32768.
  **Manual user-directed fallback: 2 bytes**, meaning unknown, not evidence-backed.
- Commentary: commentary/source/game.asm; round-3 commentary preserved at analysis/round-3/. The 2 bytes
  are emitted as unlabeled data with an explicit fallback note. Final review and strict editorial audit
  passed: `commentary.py audit` ok, byte_identical true, 244 regions / 484 units reviewed, editorial_audit
  true (commentary/audit.json). Re-run independently by the coordinator after the worker: same result.
  Reading copy commentary/reading-after.asm refreshed. Details: analysis/handoffs/final-commentary.md.
- Open semantics: commentary/uncertainties.md. Leads: analysis/leads.json (L002b/L003 evidence status unchanged).
- Toolkit issues TK-001..TK-004 (analysis/toolkit-issues.md), none blocking; toolkit not modified.
- Archive: archive-options.json prepared; no archive, cleanup or publication was run.
