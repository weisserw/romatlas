# Round 1 disassembly handoff

Scope: fresh workspace. Set up the verified baseline, then took easy gains: traced gameplay, a
static code pass (local tracer, because the toolkit cannot do MMC1 static discovery), structural
data, and RAM shortcuts for later rounds.

- Checkpoint: **pass-001c** (maps/pass-001c.json, generated/pass-001c,
  analysis/pass-001c-verification.json). Verification: ok, byte_identical true; map.validate ok.
  analysis/state.json and maps/current.json match pass-001c. pass-001 and pass-001b are superseded
  intermediate checkpoints from the same pass.
- Baseline: maps/baseline.json, generated/baseline (byte-identical).
- ROM classification: 63.49% (166440 / 262160 bytes classified; 95720 bytes unknown).
  Per-bank counts are in analysis/progress.md (round 1 section). The 128 KiB of CHR is all Image.
  PRG: code 27,610 (Observed 16,013 / Static 11,597), data 7,742, unknown 95,720.
- Status: incomplete.

## Findings
- Game: Ferrari Grand Prix Challenge (Acclaim/System 3, 1992), MMC1 PRG mode 3, CHR 4 KiB mode.
- Reset/mapper helpers at $C000-$C094 (copies at the start of every 16 KiB bank). The NMI and IRQ
  vectors point at RAM trampolines installed at $F040: $0104 is JMP $C19D and $0314 is JMP $C4C7
  (the IRQ handler is a single RTI).
- Main loop and GameStateHandlerTable $C163 (states 1-24), plus the bank rule. $1C is the screen
  state; per-frame logic runs in the NMI (JMP ($000E) at $C20C).
- RAM: $17/$18 hold the joypads, $0358 is the round index (useful shortcut), $0518/$0519/$0739 are
  the option flags.
- Zero-page code image: $F7A6-$F813 is copied to $80-$ED and executes there. It stays unknown
  (L-009, TK-005).
- Banks 8/9 are almost a byte-shifted copy of fixed banks 14/15 (L-001, about 16 KiB).

## Leads
- Consumed: none (no leads existed).
- Produced: L-001 to L-009 (analysis/leads.json): bank 8/9 duplicate, race finish/ending RAM,
  password entry, indirect-jump tables, screen data in banks 2/3/6/7, tables in banks 10/11/13,
  practice mode, review of static-only code, and the ZP code image.

## Unresolved questions
- How a race finishes and how the results, standings and ending are reached (L-002). Writing
  $0370=1 did nothing visible.
- Whether banks 8/9 should be classified as code or data, and whether they are reachable.
- Static-only code relies on tracer assumptions: JSR returns, and exit banks taken from immediate
  values. It needs a spot review (L-008).

## Deferred work
- Ending/credits, the standings screen, manual-transmission driving, practice races, and entering
  a password.
- The large unknown PRG areas: banks 0, 1, 2, 5, 7, 10, 11 and 13 each hold more than 5.8 KiB.

## Artifacts
- Scenarios and progression checklist: analysis/scenarios.json. Game notes: analysis/gameplay.md.
- Method, corrections and residuals: analysis/investigation.md. Progress: analysis/progress.md.
- Toolkit issues (2 confirmed bugs, 3 missing features, no blockers): analysis/toolkit-issues.md.
- Evidence: analysis/evidence/ (observed roots/edges, tracer proposals, counted tables, frames,
  stats). Snapshots: analysis/snapshots/r1-*.json. Tools: analysis/tools/round1/.
