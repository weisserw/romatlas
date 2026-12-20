# Round 1 disassembly handoff

- Scope: one disassembly pass over Adventure Island III (US, MMC3, 128K PRG/128K CHR). Reused and
  reviewed pre-existing analysis/tools scripts; added drv/play2/play3/gapscore/classify/covcheck/apply/stats.
- Result: ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown). INCOMPLETE.
- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001). Verification: map valid, rebuild
  byte-identical (analysis/pass-001-verification.json).
- Findings:
  - Bank model: $C000=14, $E000=15 fixed; R7 ($A000) banks 10-13 = code; R6 ($8000) banks 0-9 = data only
    (never executed). Code 32,974 B (9,703 Observed / 23,271 Static), zero runtime conflicts.
  - Banks 0-5 area layout data (loader 11:$A810, $D2 area index, 96 x 19-byte records at 11:$A103);
    banks 6-9 pointer-list data (format undecoded); CHR = Image; bank tails $FF = Padding.
  - RAM shortcuts: $D2 at item-select loads any area; $70/$71 main mode/sub-state; $70=3 runs the ending.
  - Five orphan routines classified Code/Static conf 0.8 without callers (L-001).
  - Area $5F patch corrupts state; its fetches excluded.
- Unresolved questions: callers of orphan routines (L-001); six isolated $60 bytes 12:$A016, 14:$C08A,
  14:$CBCE, 15:$F65E, 15:$FFDB-$FFDC (L-002); banks 0-5 sub-structure (L-003); banks 6-9 formats (L-004);
  natural ending trigger and modes 4,6-12 (L-005); level-select code entry (L-006).
- Deferred: area sweep stopped early (diminishing gains, ~100 s/area traced); per-area object/enemy
  coverage, boss fights beyond the first frames, death/game-over not exercised. Commentary should add
  routine labels (current regions are mostly unlabeled; only iNES_header and CPU_vectors labelled).
- Artifacts: analysis/progress.md, analysis/investigation.md, analysis/leads.json, analysis/scenarios.json,
  analysis/gameplay.md, analysis/toolkit-issues.md (TK-001), traces/scratch/cov{2,3,4}.json, traces/scratch/snap/*.snap.
