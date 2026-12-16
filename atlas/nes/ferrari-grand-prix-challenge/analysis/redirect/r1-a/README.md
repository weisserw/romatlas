# Redirect attempt r1-a (round 1)

Phase: redirect, round 1. Input checkpoint: pass-001c (maps/pass-001c.json = maps/current.json =
analysis/state.json, sha256 8136d16b...), 63.49% classified (166440/262160; 95720 unknown, all PRG).
Commentary handoff: analysis/handoffs/round-001-commentary.md.

## Session 1 (first worker, interrupted; reconstructed from artifacts on resume)
No notes were written; the following is reconstructed from tools/route_traced.sh, scratch/route_traced.log,
scratch/*.png and the saved files.
- Built artificial-start snapshots (snapshots/): r1a-race-proper-usa (championship race, round 1),
  r1a-practice-race, r1a-ending-state18, r1a-res5, r1a-st19.
- Ran the traced route tools/route_traced.sh (segments A-G; trace capacity 0, ~34.6M instructions,
  aggregate drops 0) and dumped contextual roots/edges with tools/fetchobs.py to
  evidence/r1a-observed.json.gz (9208 roots, 9530 edges). All runs start from RAM-patched snapshots, so
  observations are artificial-scenario execution (the toolkit tags edges `artificial: true`); the
  state transitions after each patch were produced by the game itself.
- Observed state flow (route_traced.log):
  A qualifying end -> state 4 -> race; B race-finish round 1 ($06C8=5 + $52/$53 near line) -> 14 -> 5
  (podium) -> 9 (drivers' championship) -> 17 (constructors') -> 19 -> 20 / 2; C RoundIndex $0358=$0F
  final race -> 14 -> 5 -> 9 -> 17 -> 18 (season ending) -> 15 -> 6 -> 11 (attract demo race);
  D retire ($06CD=0, $06C0=5) -> 22 -> 14; E not qualified (lap time $0609..=2:50) -> 24 -> 14;
  F practice 1 lap -> 13 (practice lap-time screen) -> title; G pit stop (artificial $1D=7) -> 7 -> 0.
- Built unknown-ledger.json (tools/ledger.py) with provisional dispositions using lead ids L-010
  (observed fetches in unknown ranges), L-011 (smooth monotonic tables), L-012 (fixed-bank sound helper
  block $FC88-$FE2C) that were never written to analysis/leads.json.

## Session 2 (resume, this worker)
See sections below; frontier kept current at the end of this file.

### Method (session 2, static only; no new emulator runs, no replay of session-1 experiments)
Checkpoint identity re-used: pass-001c (maps/current.json), unknown complement 95,720 bytes / 172 ranges.
Tools (tools/, run from the workspace root): extend.py (round-1 tracer from r1-a observed roots in unknown
bytes + L-004 table targets -> evidence/r1a-extend.json), coderefs.py (control-flow/data operands of all
classified code -> evidence/r1a-coderefs.json), smooth_check.py, survey.py, neighbors.py, dupscan.py
(16-byte shingle duplicate search), oddbits.py (fraction of bytes with (b&$55)==0), assemble.py (per-lead
byte sets + conflict checks -> evidence/r1a-proposals.json). Key frames promoted to frames/.

### Findings
- Screens identified (frames/): 4 qualifying result, 5 podium, 9 drivers' championship, 17
  constructors' championship, 18 season ending, 13 practice lap times, 22 race terminated, 24 not
  qualified, 7 pit stop, 11 attract demo race.
- L-010: all 25 NmiMenuHandlerTable targets are observed; static extension of the observed handlers
  gives 2,568 bytes of code in banks 4-7 (plus 100 in L-012); zero conflicts.
- L-004: exact bounds for all pointer tables (421 bytes incl. RTS $AE9C).
- L-012: $FC88-$FE2C = engine table + dispatcher $FCC0 + 8-word jump table + APU writers + bank-6 trampolines.
- L-001: banks 8/9 are an image of an earlier fixed-bank build linked at $C000+ (129 of 138 aligned
  JSR/JMP operands are exactly +1; bank-9 tail at -4); 16K bank 4 is never selected (immediates 0-3,$15,$16;
  $C50B only 2/3) nor observed -> generic data.
- L-011: 16 smooth table ranges (25,741 B); $AC1F-$AD62 = 4 x 81-byte TracksideAnimStep tables exactly.
- L-013: seven bank tails with even-bit noise metric 0.66-0.73 (code 0.15) -> filler (17,341 B).
- L-014: 43 consumer-referenced data ranges (17,303 B), e.g. $D454-$DDCC metasprite records, bank-12 sound data.
- L-015: bank 2/3 tile-map stream (7,846 B).
- All generic-data groups: 0 fetched bytes (round-1 + r1-a), 0 control-flow refs, no fall-through.
- Residual after all proposals: 7,850 B (evidence/r1a-residual-after-proposals.json): L-005 screen-bank
  ranges without absolute consumers 5,919; L-010 handler-adjacent data 1,003; unassigned 815; L-009 113.

### Frontier (end of session 2)
Packaged; handoff analysis/handoffs/round-001-redirect.md recommends disassembly with ready leads
L-001, L-004, L-010..L-015 (+ L-005 residual recipe, L-008, L-009 unchanged). Deferred: L-003 restart-code
entry (does not gate unknown bytes), manual transmissions, L-005 residual pointer tracing (needs L-010 code
classified first).
