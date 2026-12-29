# Handoff: commentary, round 1

Scope: complete for pass-002. No ranges remain. Classification was not changed.

## Measured (generated source, counted by script)
- Global labels: 2154, of which 1855 have their own comment. The other 299 are mostly sound streams and phrases, high-byte halves and companion tables, plus 22 shared branch targets.
- Routines: every routine entry has a purpose comment. Local branch labels: 1274.
- Generated labels: 0. Raw RAM or address operands in instructions: 0. RAM names: 437, all described.
- Plain numeric immediates remain (2072): coordinates, timers, speeds, counts and sentinels.
- review.json: 2239 reviewed, 0 pending, 2947 units. `editorial_audit` is pending. `audit` was not run.
- Verification is byte-identical. The reading copy is refreshed.

## How it was produced
Names and comments are hand-written in commentary/tools/notes and applied by build_source.py. review.json summaries are assembled from those comments by make_review.py.
Not individually read or judged:
- Bank 5 (names and comments carried from bank 6 after a byte comparison).
- Sound phrase, section, tone and drum labels: numbered by structure, never listened to.
- Attribute table bytes: format only. Single tiles in the CHR banks have no labels.

## Questions for redirect
1. Are the 13 routines without a caller reachable (lead L3)?
2. Is bank 5 ever selected?
3. Is $057F ever nonzero in play? Duration code $1F depends on it.
4. Are the eight unrequested effects ever played?
Lead L2 (role names in banks 2, 3, 4) can be closed from the notes.
Role texts to correct in regions.json, with classification unchanged: 0:9096 is seven X then seven Y values. 6:AA02 is top tiles then bottom tiles.

Details: commentary/uncertainties.md. Status: commentary/progress.md.
