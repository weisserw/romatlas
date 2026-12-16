# Round 1 disassembly handoff

Scope: first disassembly pass on Cross Fire (Kyugo 1990, NES MMC3, 128 KiB PRG + 128 KiB CHR).
Baseline created once (maps/baseline.json, generated/baseline, verified). One pass run; status
**complete pass, ROM incomplete**.

Checkpoint: **pass-001**: maps/pass-001.json, generated/pass-001/, analysis/pass-001-verification.json.
Verification: map.validate OK; `run.py checkpoint pass-001` regenerated and reassembled the source,
byte_identical=true (map sha256 005fd5d4...c571c). Internal store analysis/state.json, export maps/current.json.

ROM classification: 99.37% (260508 / 262160 bytes classified; 1652 bytes unknown).

Per-bank (bytes): see the table in analysis/progress.md "Round 1 disassembly". Unknown per bank:
b0 228, b1 120, b2 60, b3 0, b4 0, b5 87, b6 67, b7 86, b8 0, b9 100, b10 321, b11 375, b12 26,
b13 0, b14 58, b15 124; header 0; CHR 0. Totals: Code 43451 (21,846 B in observed-fetch regions,
21,605 B static), Data 85985, Image (CHR) 131072.

## Scenarios exercised (analysis/scenarios.json, analysis/gameplay.md)
- S01-S03 boot, title, attract demo (train stage), round 1 (traced).
- S04 hidden round-select cheat (natural input; Select,Select,A,B,B,Select,B,Select,A,Start on title),
  S05 intros of rounds 2-6 (PRAHA, VLADIVO, COLOMBIA, AFGHAN, SHATOL), S06 ~450 traced frames of each.
- S07 ending (artificial entry: PC=$CAD2 at bank-0 $8482): helicopter pickup, missile base, ending
  text, THE END, back to title. S08 game over + continue menu (artificial: $05C1=0, PC=$CADB).
- Persistent snapshots: analysis/snapshots/*.snap.json (roundsel, round2..6_goodluck, ending_late_artificial).
- Coverage store: analysis/observed/roots.json (tags per scenario).

## Findings
- Bank model / scheduler / dispatchers: analysis/investigation.md.
- Tools (local, reproducible): analysis/tools/sa2.py + sa_run.py (static descent), build_regions.py
  (region builder), dataclass.py / promote.py (generic data and anchored-routine rules), sync.py
  (map.annotate sync), stats.py (classification counts), rpcd.py/rpc.py (serve relay).
  Rebuild: `python3 analysis/tools/build_regions.py && python3 analysis/tools/sync.py analysis/scratch/desired.json`
  with the relay running (`python3 analysis/tools/rpcd.py &`).
- Labels: only INesHeader, ChrRom00..15, CpuVectors, Reset, NMI, IRQ. All other regions are unlabeled
  `[auto-sa]` regions (commentary backlog = all classified source).

## Unresolved questions
- 62 residual unknown ranges (analysis/round1-unknown-ranges.json).
- Extents of object-handler JMP ($0134) tables not adjacent to handlers (bank0 $9B9F, bank10 $8A6A).
- Callers of 33 statically promoted routines; meaning of cheat sequences 1/2; data formats in banks 3/4/5/8/13.
- Heuristic generic data (confidence 0.6-0.7) may hide small unreached routines.

## Leads produced
L-R1-001 .. L-R1-010 (analysis/leads.json). Ready: 001, 002, 003, 004, 005, 007, 008, 009. Deferred: 006, 010.

## Deferred work
Bosses and late sections of each round (needs a scroll/checkpoint RAM contract); 2-player/options;
semantic labels/comments for all regions (commentary).

## Toolkit issues (analysis/toolkit-issues.md)
Missing features: TK-001 (static discovery stops at every JSR/indexed store on MMC3), TK-002 (tracing
is about 10x slower), TK-003 (no aggregated ROM data-read coverage). Suspected bug/doc gap: TK-004. None blocking.
