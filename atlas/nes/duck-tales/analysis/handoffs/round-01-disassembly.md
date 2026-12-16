# Handoff: round 1 disassembly

- Scope: one disassembly pass on a fresh workspace (baseline, startup/static discovery, traced tour of all 5 lands, land-load data reads).
- Input checkpoint: none (baseline created: maps/baseline.json, verified byte-identical).
- Output checkpoint: `round-01-disassembly` (maps/round-01-disassembly.json, generated/round-01-disassembly).
- Verification: ok, byte_identical=true (analysis/round-01-disassembly-verification.json). map.validate ok; maps/current.json exported.

ROM classification: 43.01% (56385 / 131088 bytes classified; 74703 bytes unknown).

Per-bank table: analysis/progress.md (Round 1 section).

## Findings
- DuckTales (NA), UxROM. BankSelect $FFDE/$FFE0 with table $FFE5; NMI/IRQ $C000, RESET $FEE0; cooperative task
  scheduler $FF35 (first task $D4E6); CHR-RAM page uploader $C344; sound driver bank 3 ($8000/$8003).
- 28,410 B code via local recursive descent + observed roots (zero invalid opcodes / overlaps); bank 6 holds the
  67-entry object handler table ($802C lo / $806F hi) and handlers; 27,648 B of 256-byte page runs in banks 0-2
  read during land loads classified as data (Observed reads).
- Details/method: analysis/investigation.md. Tools: analysis/round-01/tools/ (descent.py, build.py, regions.py,
  annotate.py, count.py). Observed roots: analysis/round-01/ctx2.json; read capture: analysis/round-01/reads_agg.json.

## Leads
- Consumed: none (fresh). Produced: L-R1-01 (bank 3 sound data), L-R1-02 (sparse level tables banks 0-2/4),
  L-R1-03 (RAM contract bosses/ending), L-R1-04 (fixed-bank gaps / indirect task entries), L-R1-05 (bank 5 + bank 6
  tail), L-R1-06 (dispatcher $C2C8 callers). All status ready; see analysis/leads.json.

## Unresolved questions
- Song/stream format and table extents in bank 3; consumers of sparse reads in banks 0-2/4.
- Task entry addresses created outside $FF7D; interleaved word-table extents (e.g. $CA2A/$CA2B).
- Land/room/boss RAM variables (needed for boss and ending scenarios).

## Deferred work
- Bosses, ending, difficulty variants, game over (scenarios S04-S06).
- Toolkit issues TK-001/TK-002 (analysis/toolkit-issues.md) — not blocking; workaround in place.

## Resume notes
- Server sessions are not persistent; snapshots traces/lvl0..4.snap (land starts, same build). Inputs must use
  `{"buttons":[...],"port":1}`. Traced frames cost ~0.36 s; untraced ~0.05 s.
