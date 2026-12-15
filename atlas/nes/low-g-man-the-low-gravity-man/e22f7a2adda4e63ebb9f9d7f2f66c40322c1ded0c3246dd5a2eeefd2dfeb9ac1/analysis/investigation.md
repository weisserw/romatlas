# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

48,745 code and 213,409 non-code bytes. 1343 evidence-bearing annotations. 6,544 distinct instruction starts cover 13,820 encoded bytes, including 11,049 natural and 2,771 artificial-only. No claim of execution for static additions. Editorial review pending.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 704 | 7488 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 6829 | 1362 | 8191 | 1 |
| PRG 07 | 5172 | 3020 | 8192 | 0 |
| PRG 08 | 4578 | 3614 | 8192 | 0 |
| PRG 09 | 1338 | 6854 | 8192 | 0 |
| PRG 10 | 6524 | 1667 | 8191 | 1 |
| PRG 11 | 7171 | 1020 | 8191 | 1 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 5919 | 2272 | 8191 | 1 |
| PRG 14 | 6199 | 1991 | 8190 | 2 |
| PRG 15 | 4311 | 3881 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Baseline verified once. Restored empty internal state, annotated and validated batches, reloaded and validated joined IDs, saved state.json and exported maps/current.json. [Checkpoint](pass-001-verification.json) validates byte-identical ca65 rebuild in generated/pass-001, map SHA-256 331419f20d1b92968f9cee7bbfb9edeba7bddb0224170b999fed75bf0208399c. No incoming leads. [Scenarios](scenarios.json) cover natural gameplay and artificial password branches. [Evidence and open questions](r1/handoff.md). [Toolkit issue NES-01](toolkit-issues.md).

Exact unknown file offsets $0C1D6, $15D2B, $17F3E, $1A581, $1D800, $1DEE3. Five isolated RTS candidates after unconditional transfers and one byte after scene strings. Redirect should compare tail-call conventions and the zero-length scene-name references.

## Round 1 redirect · pass-001 · five ready leads

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown). No map changes. [Comparative review and exact ledger](redirect/r1-terminals/handoff.md) and [lead recipes](leads.json). R1-AIR, R1-EDGE, R1-POSE and R1-HUD propose five static retained returns after comparing all one-byte islands, relocated routines, entered epilogues and calling contracts. R1-NAME proposes one data byte from the complete title directory. Six proposed, zero accepted here. [Artificial probes](scenarios.json) reached late ending panel 15 and scene 18 transport. No new toolkit findings. NES-01 workaround retained. Independent disassembly review next.

## Round 2 disassembly · pass-002 · structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

48,750 code and 213,410 non-code bytes in 1349 evidence-bearing annotations. Unchanged pass-001 sample of 6,544 fetched instruction starts covering 13,820 bytes (11,049 natural, 2,771 artificial-only). Supplemental redirect observations remain separate. Reused [gameplay evidence](scenarios.json) through transport and the late ending panel. No additional PC or RAM edits. Commentary and editorial acceptance pending.

[Review and physical boundaries](r2/handoff.md). R1-AIR, R1-EDGE, R1-POSE and R1-HUD verified five Static returns by comparison of tail calls, relocated variants, stack contracts and entry alignment. No entry to those returns established. R1-NAME verified one Static data byte using packed lengths, empty pointers and the next digit routine. No open leads. Internal validation, save and export succeeded. [Checkpoint](pass-002-verification.json) validated [map](../maps/pass-002.json) fb4da72bb9fddfde7838a888d988ad93d3612be83975e61f0b051da2e9b06d79 and rebuilt generated/pass-002 byte-identically. [NES-01](toolkit-issues.md) remains one suspected issue, full-array input workaround, no blockers.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 704 | 7488 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 6830 | 1362 | 8192 | 0 |
| PRG 07 | 5172 | 3020 | 8192 | 0 |
| PRG 08 | 4578 | 3614 | 8192 | 0 |
| PRG 09 | 1338 | 6854 | 8192 | 0 |
| PRG 10 | 6525 | 1667 | 8192 | 0 |
| PRG 11 | 7172 | 1020 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 5920 | 2272 | 8192 | 0 |
| PRG 14 | 6200 | 1992 | 8192 | 0 |
| PRG 15 | 4311 | 3881 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 2 redirect · pass-002

[Current results](redirect/r2-closure/results.txt) confirm the exact unknown complement is empty in all banks. [Assessment](redirect/r2-closure/handoff.md) includes reserve consumers and previously verified sites. No outstanding structural proposals.
