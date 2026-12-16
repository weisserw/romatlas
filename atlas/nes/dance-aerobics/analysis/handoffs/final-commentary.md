# Final commentary handoff (final editorial review + audit)

- Status: complete. Current-source readability complete; final editorial review done; strict audit PASSED.
- Input checkpoint: pass-004 (maps/current.json == analysis/state.json, sha256 31e92671...; ROM sha256
  76d5d11f... unchanged). Map changed vs the round-3 baseline (two 1-byte Data/Manual fallback regions),
  so the entire round-3 commentary was preserved at analysis/round-3/commentary/ (generators in
  analysis/round-3/tools/, handoff copy analysis/round-3/round-003-commentary.md) and a fresh baseline was
  prepared (`commentary.py prepare`: ok, byte_identical true, 244 regions). Rounds 1-2 copies untouched.
- Carried: source regenerated from analysis/tools/cm_notes.txt by cm_build.py (warn: no warnings); all 244
  scaffold ranges identical to round 3; review credit reused by physical range (round-3 vs final review.json
  differed only in line numbers outside the changed entries). Re-reviewed: region-243 (file 0x6EB2) and
  region-244 (file 0xF868) plus their neighbours (PadMarkerSprite, FrontEndTask region, PlayDmcSample,
  DelayLoop region).
- Fallback bytes in source (game.asm:4457 and :6387): each emitted as `.org $AEA2` / `.org $F858` plus a
  1-byte data directive, inline "value $60; fallback data, unknown meaning", no label, and a block note:
  generic data of unknown meaning, marked only by the explicit user-authorized fallback (not evidence),
  no reference/read/fetch, may equally be a leftover RTS or a stray byte. review.json summaries say
  "Data by user-directed Manual fallback (not evidence-backed); meaning unknown".
- Editorial fixes (details in commentary/progress.md and review.json editorial_audit notes): BlinkStep
  mode error; ColdStart RAM-clear range ($0000-$07BF); headers for 15 previously unheaded data structures
  (iNES header, CHR ROM, vectors, front-end/banks 4/5 tables, DPCM samples; MenuSprites X offsets vs
  phase-1 "tiles" misreading); headers for ~20 entry points; cm_review.py fixed so headerless labels cite
  the right shared comment / enclosing routine. Source diff vs round 3 is comment/directive-only.
- Review: 244/244 entries and 484/484 units reviewed with summary and source locations;
  editorial_audit status reviewed with findings.
- Audit: `python3 /root/romatlas/scripts/commentary.py --json audit <workspace>` -> exit 0,
  {"ok": true, "byte_identical": true, "reviewed_regions": 244, "reviewed_units": 484,
  "editorial_audit": true} (commentary/audit.json).
- Fresh verify (inside audit, and verification.json after it): byte_identical true. Reading copy refreshed
  (audit and a subsequent `commentary.py read`): commentary/reading-after.asm.
- Classification (reported separately): 98320/98320 bytes have a region; 98318 evidence-backed, 2 bytes
  user-directed Manual fallback (not proven). Audit acceptance does not change that distinction.
- Remaining uncertainties: commentary/uncertainties.md (fallback bytes, L004 caller-less routines, L005
  sub-structure, tentative game-meaning names, $07C0-$07FF, IRQ vector).
- Remaining gaps: none for current-source readability or editorial acceptance.
