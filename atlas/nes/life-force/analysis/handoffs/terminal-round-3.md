# Terminal handoff, round 3

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).
**This is 131086 bytes by evidence + 2 bytes by user-authorized fallback.** The 2 bytes are not proven.

| File offset | CPU | Value | Class |
|---|---|---|---|
| 82480 | 5:8220 | $60 | generic Data, meaning unknown, provenance Manual, confidence 0.1 |
| 126845 | 7:EF6D | $60 | the same |

RTS is the likeliest reading of both, but nothing is known to reach them. The user allowed these two bytes, and no others, to be classified without proof ([brief](round-3-fallback-brief.md)). The [round 2 review](../redirect/R2-A1-residual-review/README.md), which found neither code nor data proven, still stands.

- **Checkpoint:** pass-003 (maps/pass-003.json, same as maps/current.json and analysis/state.json), SHA-256 c0512b7f474335256773b2e9089c23385b3f60770dc507e6562b7714d4bc5d39.
- **Source:** commentary/source; reading copy commentary/reading-after.asm.
- **Workflow:** two full rounds, the final editorial audit, then round 3 (fallback and commentary). No redirect pass followed; the user excluded it.

## Verification
- map.validate ok; the checkpoint rebuild and the commented source are byte-identical to the ROM.
- Toolkit audit ok: 1283 entries, 1412 units, editorial audit reviewed.
- The archive recipe reproduces the source exactly. Nothing has been archived or published.

## Limits
- One reader did all editorial reviews. Round 3 read 299 routines again and corrected 21 places, so a few errors may remain elsewhere.
- Graphics, map, music and metasprite data are described by format only.
- Most visits to later parts of the game used patched RAM and do not show natural reachability.
- Names of enemies, sprites and sounds are ours.
- Open questions: [uncertainties](../../commentary/uncertainties.md). Toolkit issues TI-1 and TI-2 are in analysis/toolkit-issues.md.

[terminal.md](terminal.md) describes the earlier stop at pass-002.
