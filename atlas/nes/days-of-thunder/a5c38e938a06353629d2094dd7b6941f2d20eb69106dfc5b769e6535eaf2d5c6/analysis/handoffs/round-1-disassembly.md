# Round 1 — disassembly handoff

- Scope: first pass on fresh workspace (Days of Thunder, NES USA, MMC3, 128 KiB PRG / 256 KiB CHR).
- Input checkpoint: none (baseline created: maps/baseline.json, generated/baseline, verified byte-identical).
- Output checkpoint: **pass-001** — maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json (ok=true, byte_identical=true, map sha256 605116459eb3c5c9...).
  analysis/state.json saved; maps/current.json exported; map.validate ok.
- ROM classification: 99.25% (390270 / 393232 bytes classified; 2962 bytes unknown).
  Per-bank table: analysis/progress.md (Round 1 section). Pass outcome: completed; ROM incomplete.

## Findings
- MMC3 always in PRG mode 1; banks 14/15 fixed at $8000/$E000; modules at $A000 via far-call $8000.
- Banks with code: 2, 7 (pit stop), 10 (title/menus), 12, 13, 14, 15. Banks 0,1,3,4,5,6,8,9,11 are data
  (0/1 sample-like; 4/9/11 read during racing; 3/5/6/8 presumably later-track data, Static).
- RAM contract for progression (analysis/gameplay.md): lap $0463, race number $028D, track id $028E,
  pit flag $0222, per-car laps $005A/$0261. Ending reached artificially (scenario S-009).
- Methods/tools: tools/cli.py, tools/static.py, tools/build_map.py (regenerates the map from
  analysis/evidence/round1/observed.json + reads.json), tools/route.py, tools/experiments/*.py.
  Snapshots: analysis/evidence/round1/snapshots/ (same-build only).

## Leads
- Consumed: none (fresh workspace).
- Produced: L-001 (bank 7 pit module residual, ~2.5 KiB, ready), L-002 (bank 10 residual, ready),
  L-003 (small table fragments, ready), L-004 (confirm whole-bank data roles via later tracks),
  L-005 (review static-only tiled/carved routines), L-006 (unknown-bank JSR targets from bank 14),
  L-007 (time trial; deferred). Details: analysis/leads.json.

## Verification
- toolkit `map validate` on candidate and pass-001 map: ok; checkpoint rebuild byte-identical.
- All Code regions decode under the toolkit decoder with explicit prg_banks views; no unofficial opcodes claimed.

## Unresolved questions
- Exact pit-stop entry contract (speed threshold) to exercise crew actions (L-001).
- Formats of banks 0/1 (likely PCM/DMC samples) and 3/5/6/8 (unread; Static data claims at 0.75).
- Callers of statically-inferred routines (tiled/carved, confidence 0.8).

## Deferred work
- Later tracks (S-010) and time trial (S-011); natural (unpatched) race finish.
- Commentary: labels are minimal (Reset, trampolines, far-call, joypad, dispatchers, CHR/Bank data).

## Toolkit
- 3 findings: TI-001 confirmed bug (NES emulator.input ignores documented button/pressed),
  TI-002 missing feature (static discovery stops at every JSR on MMC3), TI-003 missing feature
  (trace aggregation cost). Non-blocking. analysis/toolkit-issues.md.
