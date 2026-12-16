# Coordinator terminal handoff (goal.md orchestration) — 2026-11-30

Outcome: **terminal incomplete** (workflow termination; NOT whole-ROM completion).
Game: Cross Fire (Kyugo, 1990), NES MMC3 (mapper 4), 128 KiB PRG + 128 KiB CHR.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
(Rounded figure; one byte remains unknown, so ROM classification is not complete.)

## Final state
- Final checkpoint: **pass-005** (maps/pass-005.json == maps/current.json == analysis/state.json export,
  map sha256 5a370167…63b9); analysis/pass-005-verification.json: ok, byte_identical=true.
- Per bank: header 16/0; PRG banks 0, 1, 3–15 8192/0 each; PRG bank 2 8191/1; CHR 131072/0.
  Kinds: Code 43991 B, Data 87096 B, Image (CHR) 131072 B.
- Exact residual: bank 2 CPU $8E6E, physical offset 20094, 1 byte (lone duplicate RTS, no reference/fetch).
- Execution coverage (separate metric): many code regions Observed, a subset only in artificial
  RAM-edit scenarios (tagged r2a_/r3a_; natural reachability not claimed); see round-003/004 disassembly handoffs.

## Commentary / readability
- Current-source commentary complete on pass-005: all 1349 review entries reviewed; fresh verify byte-identical
  (commentary/verification.json); reading copy commentary/reading-after.asm; uncertainties in
  commentary/uncertainties.md. Source generated from commentary/annotations via commentary/tools/annot.py
  (see commentary/RESUME.md).
- Final editorial audit (commentary.py audit / commentary/editorial-audit.md) NOT yet run — reserved for
  final acceptance/archive per the prompts.
- Prior commentary rounds preserved at analysis/round-1/, round-2/, round-3/.

## Terminal rejection review (coordinator inspection)
- Candidate: L-RD4-001, classify $8E6E as Static Code (analysis/handoffs/round-004-redirect.md).
- Decisive artifacts: analysis/redirect/r2-a/refscan-8e6e.out (no reference of any form incl. RTS-trick words),
  analysis/redirect/r4-a/padcheck.out and hiconst-8e.out (no $60 fill, no computed vector),
  analysis/observed/roots.json (no fetch), analysis/round-5/rtspair-branch.out (all four other RTS-RTS pairs
  have a branch to the second RTS; here BNE $8E5F and fall-through end at the first RTS).
- Assessment: r4-a corrected r2-a's "filler equally likely" premise (sound), but its positive support (RTS-RTS
  idiom) is contradicted by the measured round-5 comparison. The remaining constraints only exclude
  competitors; the claim falls under evidence-policy.md:77. Generic data is also unsupported (single
  instruction-decodable byte, no pattern). Review is sound; no corrected inference or new evidence class remains.
  Reopen only with an observed fetch at 20094, a real reference/consumer, or positive control-flow structure.
- Round-5 redirect not launched: premises unchanged since r4-a, which pre-declared terminal on rejection;
  goal.md forbids relaunching planning on an unchanged sound terminal assessment.

## Gameplay
All six round clears, all seven bosses, game over/continue and the ending visited (S01–S28,
analysis/scenarios.json), several via documented RAM-edit recipes. Deferred (reachability only):
natural round-4 train-gap traversal (L-R2-002), natural round-3 end, 8 static-only routines (L-C2-001).
Two-player mode unavailable (pad 2 never read).

## Toolkit
analysis/toolkit-issues.md: TK-001..003 missing features (static discovery stops at JSR on MMC3; trace
slowdown; no data-read coverage), TK-004 suspected minor bug/doc gap. None blocking.

## Archive readiness
archive-options.json lists documents to preserve and scratch to omit (scripts/archive.py contract:
--document / --omit-document). Archive was NOT executed; no cleanup performed.
