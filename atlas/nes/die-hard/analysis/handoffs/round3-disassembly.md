# Round 3 disassembly handoff — TERMINAL INCOMPLETE (1 unknown byte)

- Input pass-003; output checkpoint pass-004: maps/pass-004.json, generated/pass-004,
  analysis/pass-004-verification.json (ok, byte_identical true, map sha256 b9306eca...9731 = pass-003; no map change).
- analysis/state.json restored/validated/saved (backup scratch/r3/state.pass-003.backup.json); maps/current.json exported.
- input/game.nes unchanged (sha256 8afa89ff...da08); toolkit untouched.

## L2-001 ($C7D0 / 0x1C7E0, 1 B) — REJECTED
Recipe re-run (rtspairs.py) plus independent operand scan reproduce all facts. Rejected because the five constraints do
not discriminate an unreachable rts from a stray $60 byte: bounds / no consumer / no fill are symmetric exclusions; the
census precedent rests on jump-table references that $C7D0 lacks; the sliver precedent rests on 16-bit operand consistency
that a 1-byte rts cannot provide. What remains is decoding of an unreferenced return opcode, which evidence-policy.md
names as insufficient on its own. Not classified as data (no data-role evidence). Details: analysis/investigation.md,
analysis/leads.json (L2-001 status rejected, attempt round 3).
Reopen only with a reference/fetch or an independent discriminating structural constraint.

## Status
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
Per bank (code/data/unknown): header 0/16/0; b0 9/16375/0; b1 9/16375/0; b2 10569/5815/0; b3 6511/9873/0;
b4 4173/12211/0; b5 12172/4212/0; b6 6318/10066/0; b7 15270/1113/1; CHR 0/131072/0.
Gameplay: no new runs (all checklist milestones visited). Toolkit: no new issues (analysis/toolkit-issues.md).
Recommendation: stop terminally incomplete at 1 byte (rejection review here and in round2-redirect.md); commentary
already documents $C7D0 as Unknown, so no commentary change is needed; proceed to final editorial audit if desired.
