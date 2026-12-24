# Round 1 commentary handoff

Result: all classified ROM ranges have authored names and comments; build byte-identical. No ranges remain. See
`commentary/progress.md` for depth limits and `commentary/uncertainties.md` for open meanings.

- Resume or edit: change `commentary/notes/*.txt` (grammar in `notes/README.txt`), run `sh commentary/tools/v.sh`, then
  `python3 /root/romatlas/scripts/commentary.py read <workspace>`. Do not edit `commentary/source/` by hand; it is regenerated.
- `python3 commentary/tools/cm.py show BANK LO HI`, `gaps [BANK]`, `xref BANK:ADDR` and `ramuse LO HI` help with reading.
- Frozen evidence (`before/`, `baseline.json`, `phase1-state.json`) and `input/game.nes` were not changed.
- `review.json` editorial_audit is still pending; an independent reading has not been done.

Redirect questions, most promising first:
1. Does state 28 run cleanly when entered from a normal end of game, and what does it show?
2. Is pausing really impossible (PauseAllowed all zero)?
3. Can the pinch-hitter comparison with the other team's pitcher (5:A666) change a decision?
4. Do PlayerFlags bits 2-6 appear on the players the manager is seen to use?
5. Under what input does the simulated game (7:F0ED) restart?
