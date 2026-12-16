# Round 2 — disassembly handoff

- Scope: one disassembly pass applying the round-1 redirect proposal (analysis/redirect/r1-a1/
  proposal.json) after independent verification, plus L-004/L-005 evidence notes and a bounded
  later-track gameplay visit (S-010).
- Input checkpoint: **pass-001** (99.25%, 2962 B unknown). State restored from analysis/state.json.
- Output checkpoint: **pass-002** — maps/pass-002.json, generated/pass-002,
  analysis/pass-002-verification.json (ok=true, byte_identical=true, map sha256 5d84ecfc5587f579...).
  analysis/state.json saved; maps/current.json exported (== pass-002); map.validate ok.

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).
(Rounded; exactly 99.99975%. Pass outcome: completed; ROM incomplete — $B912 unknown.)

## Verification
- Toolkit `analysis.decode` with explicit prg_banks on every new Code range: exact tiling, official
  opcodes only, terminal or falls into claimed code. redirect verify_prop.py re-run clean.
- Data consumers re-found bank-aware (details: analysis/investigation.md, Round 2).
- Checkpoint rebuild byte-identical; map.validate (session + CLI) ok.

## Findings
- Bank 7 pit module now fully classified except $B912: crew handlers (PitObjectHandlers effective
  table $B33B-$B356), helpers, pit palettes $A9EB (2x32), DMC descriptors $B022/$B809, small tables.
  Code split into Observed runs (artificial pit scenario, conf 0.95) and Static runs (0.9/0.8).
- Bank 10: secret-page IRQ stage $ABC1, 9x32 secret palettes $ABDB, attract script tail/steps.
- Banks 3/5/8 data now Observed (race read streams). Later tracks reachable via $028D patch at
  race-over; bank 6 never sampled mapped.

## Leads
- Consumed/verified: L-001, L-002, L-003, L-004, L-005, L-008. Blocked: L-009 ($B912, re-checked:
  no branch/JSR/JMP/operand reference in any bank-7 code). Deferred: L-007 (time trial).
- Produced: none.

## Unresolved / deferred
- $B912 code-vs-data undecidable without a reference (only remaining unknown byte).
- Reachability-only questions: bank 10 attract steps/secret pages (static only); caller-less
  $BFB8/$B81E prologs, 10:$AB70, 12:$A253, 14:$8016/$8056/$806D/$80FC.
- Bank 6 runtime observation (map/cockpit screens) and time trial (S-011) — gameplay breadth only.
- Commentary: new regions need labels/comments (handler names, PitPalettes, SecretPagePalettes,
  DMC descriptors); commentary/notes.txt `unk` entries for the consumed gaps are now stale.

## Toolkit
- No toolkit issues found this pass (analysis/toolkit-issues.md).

## Replay
- Scripts: analysis/evidence/round2/tools/ (check.py, apply.py, notes.py, l005.py, talladega.py,
  drive.py; need `python3 tools/daemon.py &` and emulator.start). Scratch cleaned; daemon stopped.
