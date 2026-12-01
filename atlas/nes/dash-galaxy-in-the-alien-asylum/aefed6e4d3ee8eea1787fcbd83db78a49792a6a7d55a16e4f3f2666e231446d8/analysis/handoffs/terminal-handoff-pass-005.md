# Terminal handoff (coordinator) - pass-005, with user-authorized Manual fallback

This record supersedes analysis/handoffs/terminal-handoff.md (pass-004, terminal incomplete) for
the current state. The older record is kept unchanged as history.

## Classification (proven vs manual, reported separately)
- **Evidence-backed classification: 65550 / 65552 bytes** (Observed/Static code and Static data,
  the same as pass-004).
- **Manual fallback: 2 bytes.** Physical 7171-7172, PRG0 CPU $9bf3-$9bf4 (between QueueHexByte and
  HexDigitTiles), region 590 `ResidualBytes_9BF3`, kind Data, provenance Manual, confidence 0.0.
  This is generic Data with unknown meaning, marked under the user's explicit batch-only exception
  for at most 10 residual bytes. It is **not** an observed or statically proven data role. Prior
  ambiguity: code (two duplicate RTS) versus orphan non-code leftover, with no positive constraint
  either way (L-001 rejected in pass-004; r4-a1 rejection review accepted). The exception was
  applied only after the exact complement was verified as these 2 bytes.
- Map totals: ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown). This
  figure includes the 2 Manual-fallback bytes, so whole-ROM *evidence-backed* classification is
  still not complete.

## Checkpoint / verification
- pass-005: maps/pass-005.json == maps/current.json (583 regions, sha256 4af27ccc...3f70);
  analysis/state.json saved; map.validate ok; generated/pass-005 byte_identical
  (analysis/pass-005-verification.json). input/game.nes unchanged.

## Commentary
- Round 5 commentary (analysis/handoffs/round-5-commentary.md): 583/583 entries, 684 units
  reviewed. The $9bf3 block is labelled ResidualBytes_9BF3 with a fallback disclosure. Round-4
  commentary is preserved in analysis/round-4/.
- Final review and strict editorial audit (analysis/handoffs/final-acceptance-pass-005.md,
  commentary/editorial-audit.md): editorial_audit reviewed; `commentary.py audit` ok,
  byte_identical true, editorial_audit true. Coordinator re-ran a fresh `commentary.py verify`
  (byte_identical) before handoff.

## Open (non-structural) questions
- The meaning of $9bf3-$9bf4. Reachability of the unreferenced Code/Static bytes $964f, $e7c0,
  $b345 and $b495. No-reader data tails. Tentative names. See commentary/uncertainties.md.
- Toolkit issues TI-001 and TI-002 (analysis/toolkit-issues.md) are non-blocking. No archive run;
  no cleanup.
