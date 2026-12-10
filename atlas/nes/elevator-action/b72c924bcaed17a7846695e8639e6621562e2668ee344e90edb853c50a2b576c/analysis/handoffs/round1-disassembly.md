# Round 1 disassembly handoff

- Scope: baseline + first classification pass for Elevator Action (NES, NROM, 32 KiB PRG + 8 KiB CHR).
- Checkpoint: maps/round1-pass-003.json; generated/round1-pass-003; analysis/round1-pass-003-verification.json
  (ok, byte_identical true, map sha256 0f71890b4d3289235945b44415dc7430aa07f43642f6e22e7a1c525807902099).
  Earlier: baseline (raw), round1-pass-001 (static only), round1-pass-002.
- Internal state: analysis/state.json (533 regions, 54 labels); maps/current.json exported; map.validate ok.
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).
  Code 19329 (Observed 13821, Static 5508); Data 13583 (incl. 16 header, 6 vectors, 128 CHR payload); Image 8064 (CHR).
  Per bank: header 16 data; PRG0 $8000-$9FFF code 3493 (obs 2530) / data 4699; PRG1 $A000-$BFFF code 3629 (obs 2745) / data 4563;
  PRG2 $C000-$DFFF code 6705 (obs 5314) / data 1487; PRG3 $E000-$FFFF code 5502 (obs 3232) / data 2690; CHR image 8064 / data 128.
- Findings: cooperative task scheduler (26 tasks, table $8401), single indirect dispatch $F953, CHR-resident RAM routine,
  data blocks with consumer notes; details analysis/investigation.md.
- Verification: 3 checkpoints all byte-identical; all observed opcodes inside code; no overlaps.
- Gameplay: analysis/scenarios.json (s0-s11) + analysis/gameplay.md; real input requires emulator.input {port,buttons}.
- Unresolved / for commentary: data blocks are generic (semantic splitting is R1-L3); 8 unreferenced code fragments
  classified Static from idiom evidence (R1-L2, weakest: $D099 3 bytes, $E2D0/$EF4A clc/rts); $A281-$A284 4-byte data island (R1-L4);
  CHR payload stored as Data (R1-L1, TI-004). Labels are minimal (scheduler, tasks, dispatch cases).
- Deferred: natural car level clear, real game over/high score, buildings 3+, static-only tasks $1A/$2C/$2E/$30/$32 (R1-L5, R1-L6).
- Leads produced: R1-L1..R1-L6 (analysis/leads.json). Leads consumed: none (fresh workspace).
- Toolkit: analysis/toolkit-issues.md TI-001..TI-006 (4 confirmed bugs: budget param ignored, no Observed provenance,
  overlapping candidates, input button/pressed ignored; 2 missing features: upload views, no-return call profiles). None blocking.
- Tools: analysis/round1/ (build_map.py, data_regions.json, extra_roots.json, labels.json, daemon/client, scen.py).
