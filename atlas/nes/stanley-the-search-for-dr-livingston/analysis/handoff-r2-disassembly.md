# Handoff: round 2 disassembly

- Scope: annotate the last 4 unknown bytes as generic Data under the user's batch exception to structural proof. Nothing else was investigated.
- Input: pass-001. Output: checkpoint `pass-002-fallback`, ok and byte_identical true. The generated image equals input/game.nes.
- analysis/state.json, maps/current.json and maps/pass-002-fallback.json are identical, sha256 `fd6d34ac2dbf0c0b9de9dd548ced04ceea81fc5347d126e64ec63be8d9392990`.
- Counts: 262156 bytes evidence-backed, 4 bytes fallback Data, 0 unknown.

| Region | PRG | Offset | Bytes | Lead |
|---|---|---|---|---|
| 2100 | A:8B29-8B2A | 84793 | 2 | L-001 |
| 2101 | B:B3EA | 95226 | 1 | L-002 |
| 2102 | E:DAD0 | 121568 | 1 | L-003 |

These 4 bytes are **not proven** to be data. They may be unreferenced RTS instructions or filler (analysis/handoff-r1-redirect.md). The regions have provenance Manual, confidence 0, no label, and a comment and evidence text saying this. The leads stay blocked.

## For the next phase
- commentary/ still describes these bytes as unknown and is based on pass-001. Describe them as a fallback, not as identified data.
- Do not run `analysis/tools/build_map.py write`; it would drop these annotations.
- Report the evidence-backed and fallback counts separately.
