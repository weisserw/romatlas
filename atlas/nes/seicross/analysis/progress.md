# Disassembly progress

Baseline verified. Pass-001 (round 1 disassembly) complete and verified.

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

| Area | Code | Data | Image | Unknown |
|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 |
| PRG bank 0 ($8000) | 6166 | 2026 | 0 | 0 |
| PRG bank 1 ($A000) | 4106 | 4086 | 0 | 0 |
| PRG bank 2 ($C000) | 0 | 8192 | 0 | 0 |
| PRG bank 3 ($E000) | 401 | 7791 | 0 | 0 |
| CHR ROM | 0 | 0 | 8192 | 0 |

- Execution (separate metric): 3508 of 4909 static opcodes fetched, partly in RAM-patched states. 50 of 136 code regions fully executed (Observed); the rest are Static.
- Verification: map.validate ok; analysis/pass-001-verification.json byte_identical true; map maps/pass-001.json, source generated/pass-001.
- Evidence: analysis/investigation.md, analysis/scenarios.json, analysis/coverage/, analysis/captures/. Leads: none existed, none open.
- Toolkit: 1 missing feature, 0 bugs, no blockers ([toolkit-issues.md](toolkit-issues.md)).
- Map labels are first-pass names; the commentary source carries the final names.
- Commentary (round 1): complete and byte-identical; the final audit has since passed (see below). See commentary/progress.md and analysis/handoffs/r1-commentary.md.
- Redirect (round 1): complete. Five suspected bugs confirmed; no classification change; comment corrections in analysis/handoffs/r1-redirect.md.

## Coordinator log
- Round 1 / phase disassembly: started 2026-12-28. Input checkpoint: none (fresh workspace). Handoff expected: analysis/handoffs/r1-disassembly.md

## Incident note (r1 disassembly worker)
- 2026-12-28 ~11:32: the worker ran an overbroad `pkill -f "romatlas serve"`. Besides its own server it killed PID 2691026,
  the server of another batch job (/root/romatlas-batch/4075bbb959f7.../workspace). That job had a new server running
  within seconds, but in-session state (named snapshots, traces, unsaved map edits) of the old one was lost.
  Its files were not touched. Rule since then: stop only own PIDs (rpc.py closes its server via stdin EOF).
- Round 1 / disassembly: complete, pass-001, 100.00% (40976/40976). Handoff analysis/handoffs/r1-disassembly.md
- Round 1 / commentary: complete, byte-identical. Handoff analysis/handoffs/r1-commentary.md
- Round 1 / redirect: started. Input checkpoint pass-001. Expected handoff analysis/handoffs/r1-redirect.md
- Round 1 / redirect: complete, no classification change, leads R1-B1..B6, R1-C1..C2 closed. Handoff analysis/handoffs/r1-redirect.md
- Final acceptance (comment corrections + editorial audit): started. Expected handoff analysis/handoffs/final-acceptance.md
- Final acceptance: complete. All corrections applied, audit passed (257 regions, 273 units, editorial_audit true), byte-identical. Coordinator re-ran verify, audit, map and store validation. Handoff analysis/handoffs/final-acceptance.md
- TERMINAL STATE: whole ROM complete. ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Checkpoint pass-001; final source commentary/source/game.asm.
- archive-options.json checked against scripts/archive.py: every Markdown document is accounted for. Archive not run.
- Not done: analysis/scratch/ keeps eight uncited files (about 230 KB); their deletion was refused by the permission system and not retried.
