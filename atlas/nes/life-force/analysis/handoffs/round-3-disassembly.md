# Round 3 disassembly handoff

**Input:** pass-002 and [round-3-fallback-brief.md](round-3-fallback-brief.md). **Output:** pass-003, validated, rebuild byte-identical.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).
131086 bytes are classified by evidence. The other 2 are a user-authorized fallback, not proven.

**Scope:** only the two bytes left unknown in pass-002. No gameplay, research or other ranges.

## Fallback record
| File offset | CPU | Value | Position |
|---|---|---|---|
| 82480 | 5:8220 | $60 | after `JMP $E3B8` at 821D, before the live routine at 8221 |
| 126845 | 7:EF6D | $60 | after the RTS at EF6C, before the uncalled entry EF6E |

- Both are annotated as generic Data, meaning unknown: provenance Manual, confidence 0.1, no label.
- The user authorized this without structural proof, for these two bytes only.
- Nothing refers to either byte. RTS is the likeliest reading, but code versus data is unproven. See the [round 2 review](../redirect/R2-A1-residual-review/README.md).

## Verification
- The unknown complement of pass-002 was exactly [[82480,1],[126845,1]]. It is now empty (also checked with analysis.unknown).
- 1281 -> 1283 regions. The other 1281 are unchanged.
- map.validate ok; checkpoint byte_identical true. Map SHA-256 c0512b7f474335256773b2e9089c23385b3f60770dc507e6562b7714d4bc5d39.
- maps/current.json, analysis/state.json and maps/pass-003.json are the same file content.
- The ROM and the baseline, pass-001 and pass-002 artifacts are unchanged by hash.
- Tool used: analysis/tools/fallback_residuals.py.

## For commentary
- Start a fresh baseline from maps/pass-003.json, and keep the earlier commentary under analysis/round-2/.
- The two bytes now have their own map regions. The existing source names them `LoneRts5` and `LoneRts7`. Those names suggest code, so make sure the comments say the class is a fallback and the meaning is unknown.
- Update commentary text and archive-options.json where they say two bytes are unknown. Always give the split: 131086 by evidence, 2 by fallback.
- [terminal.md](terminal.md) still describes the stop at pass-002. It was left as history.

No new toolkit issues.
