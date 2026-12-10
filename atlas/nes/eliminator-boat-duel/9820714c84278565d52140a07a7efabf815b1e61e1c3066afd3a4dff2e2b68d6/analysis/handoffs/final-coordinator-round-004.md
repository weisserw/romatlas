# Final coordinator handoff — round 4 (user-directed batch exception)

Date: 2026-12-09. Supersedes the round-3 terminal handoff for status purposes only; that record is preserved
unchanged at analysis/handoffs/final-coordinator.md together with its L-013 rejection review.

## Result

- Final checkpoint: **pass-004** (maps/pass-004.json == maps/current.json; generated/pass-004;
  analysis/pass-004-verification.json ok=true, byte_identical=true; analysis/state.json saved and store-validated).
- Map coverage: 262160 / 262160 bytes carry a non-Unknown kind (Code 19811, Data 111277, Image 131072, Unknown 0).
- **Evidence-backed classification: 262158 / 262160 bytes (99.9992%)** — Observed or Static provenance.
- **Manual fallback (reported separately, NOT evidence-backed): 2 bytes**, see below.

## User-directed manual fallback (exact record)

- Authorization: explicit user batch-only exception (2026-12-09) permitting, when at most 10 physical bytes remain
  unclassified after the terminal incomplete handoff, marking them as generic Data with unknown meaning and Manual
  provenance. This overrides the workspace structural-proof requirement for these residual bytes only.
- Verified complement before editing: exactly one range, physical offset 115156, length 2 (fixed bank CPU
  $C1C4-$C1C5, PRG 8K windows [-, -, 14, 15]).
- Applied: region id 1280, kind Data, provenance Manual, confidence 1.0, no label; evidence/comment state the fallback.
- Prior ambiguity preserved (L-013, blocked for evidence purposes): bytes decode as cli; rti between
  SetMmc1Control's rts and LoadNametable2400; no vector, pointer, indexed/indirect base or stream reader reaches
  them; no referenced twin; stale unvectored IRQ stub vs stray bytes is undiscriminated
  (analysis/handoffs/round-003-redirect.md, analysis/redirect/r003-a/, analysis/redirect/r002-a/). The fallback
  asserts no format, consumer or meaning and does not resolve L-013. ROM bytes unchanged.

## Commentary and audit

- Round-4 final commentary acceptance: analysis/handoffs/round-004-final-commentary.md. Round-3 commentary
  preserved at analysis/round-003/commentary/ (rounds 1-2 at analysis/round-00{1,2}/commentary/).
- Source commentary/source/game.asm; reading copy commentary/reading-after.asm refreshed.
- `commentary.py audit` (coordinator re-run): ok, byte_identical=true, 641 regions and 860 units reviewed,
  editorial_audit=true. `romatlas map validate maps/current.json` ok; `romatlas store validate` ok;
  input/game.nes sha256 matches workspace.json.

## Open (semantics only)

L-013 meaning; tentative RAM roles, sound-driver fields, bank-5 map formats, OppParam64/65, reachability of the four
unreferenced code fragments, L-002/L-004/L-007/L-009/L-010 — see commentary/uncertainties.md and analysis/leads.json.

## Toolkit / archive

analysis/toolkit-issues.md (TI-001..TI-008); toolkit not modified. archive-options.json written; archive not executed.
