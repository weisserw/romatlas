# Terminal handoff (2026-12-23)

Outcome: whole-ROM complete under goal.md. No further round is scheduled.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint: maps/r1-disassembly.json = maps/current.json (sha256 b6286e65...43d33), analysis/state.json. Every region carries evidence; no overlaps.
- Source: commentary/source, reading copy commentary/reading-after.asm. Editorial audit passed: 1521 regions, 1018 units, byte-identical.
- Leads L-001 to L-007 are all verified. No unknown residuals.

## What the figure does not say
- Classification is structural. 14965 of 20647 decoded instructions had been fetched at the round-1 checkpoint, many after RAM patches;
  the rest is static. Later runs were not added to that count.
- Large data blocks (rosters, metatiles, layouts, field map, pictures, songs, CHR tiles) were reviewed by format, not entry by entry.
- Comments: round 1 had many errors (143 wrong of 1503 when all were rechecked). A random sample of 130 afterwards had none wrong and 3 imprecise.
  The edits of the last editorial round were not sampled again.
- Not played: a championship won by hand against the computer. The tournament win used SPEED MODE; the 100-run ending needed a patched score.
- Open meanings: commentary/uncertainties.md. Toolkit findings: analysis/toolkit-issues.md (TI-001 to TI-005), none blocking.
