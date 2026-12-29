# Round 1 disassembly handoff

- Scope: one disassembly pass from a fresh workspace. Sesame Street ABC (NES, 1989).
- Checkpoint: maps/pass-001.json, generated/pass-001, analysis/state.json; maps/current.json is identical to pass-001.
- Verification: valid map, byte-identical rebuild (analysis/pass-001-verification.json).
- Result: ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown). Incomplete.
- Unknown: file 25491 (CPU $E383, value $60), lead L-001.
- Findings: BRK system calls with inline operands, NMI/foreground callback queue, sound engine, wheel game, plumbing game. See ../investigation.md.
- Review first: callerless routines, $B1E3 and three small consumerless data blocks, listed under "Weaker classifications" in ../investigation.md.
- Deferred: showing every machine piece; full upper-case and lower-case wheel rounds.
- Artificial state: the dance was shortened by RAM writes in kept wheel runs, so coverage-*.json files mix natural and artificial states.
- Tools: ../tools/annotate.py rebuilds the map from an empty store (do not run --apply over a populated state.json); ../tools/sound.py; ../tools/scenarios.py (piece-placement logic was corrected after the logged unattended run, whose splash boards all failed; the corrected logic then succeeded interactively, but the edited file itself has not been rerun end to end).
- Records: ../progress.md, ../gameplay.md, ../scenarios.json, ../leads.json, ../toolkit-issues.md, ../evidence/play-log.txt.
