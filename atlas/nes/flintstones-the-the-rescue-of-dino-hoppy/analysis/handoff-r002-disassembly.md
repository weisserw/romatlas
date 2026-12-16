# Round2 disassembly handoff

ROM classification: 85.56% (336446 / 393232 bytes classified; 56786 bytes unknown).

Incomplete ROM. Accepted57345new bytes (ready batch57329 +16 equipment sprite continuation). All four ready leads verified as structural batch, separately from natural reachability. Exact decisions and primary evidence `analysis/r002/review.md`; accepted extents `analysis/r002/accepted-all.json`; fresh configured decoder/actual-root join ledger `analysis/r002/rpc.jsonl`. No baseline or saved gameplay replay.

Fresh verified checkpoint: `maps/r002-disassembly.json`, `generated/r002-disassembly`, `analysis/r002-disassembly-verification.json`; map/state exported. Input unchanged SHA2565bb4b0afa39465410fc0f0558073206f582032d676af115cc3ad7fadb887d8ff. Verification byte-identical. Exact summary, per-bank counts and remaining complement in `analysis/r002/classification-summary.json`, `per-bank-counts.csv`, `unknown-complement.json`.

| Physical bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG-00 | 0 | 8192 | 0 |
| PRG-01 | 0 | 8192 | 0 |
| PRG-02 | 0 | 8192 | 0 |
| PRG-03 | 0 | 8192 | 0 |
| PRG-04 | 0 | 8192 | 0 |
| PRG-05 | 0 | 8192 | 0 |
| PRG-06 | 1877 | 375 | 5940 |
| PRG-07 | 0 | 76 | 8116 |
| PRG-08 | 1132 | 322 | 6738 |
| PRG-09 | 633 | 1586 | 5973 |
| PRG-10 | 5804 | 318 | 2070 |
| PRG-11 | 2631 | 252 | 5309 |
| PRG-12 | 179 | 0 | 8013 |
| PRG-13 | 32 | 421 | 7739 |
| PRG-14 | 4491 | 904 | 2797 |
| PRG-15 | 3737 | 364 | 4091 |
| CHR00–31 each | 0 | 8192 | 0 |

Code20516; other classified315930; all3530regions evidence-backed. Execution union6694physical starts/12364context identities is separate; later-state fetches artificial. No full compatibility claim.

Existing commentary intentionally preserved. Next worker must carry full current classified-source readability over changed map, then redirect. Deferred: arbitrary script operands/callback domains, asset semantic partitions and residual bank6..15 code-versus-data boundaries lack established entry/extent contracts. Review exact residual complement and remaining source direct/indirect references; no terminal rejection/exhaustion claim. Extra broad gameplay has reduced prospect after saved late combat,basketball,credits visits; targeted mechanics remain possible when a concrete residual question arises.

Toolkit `analysis/toolkit-issues.md`:1suspected bug NES-001,0confirmed bugs,0missing features,no blockers; workaround exact accepted-context joins used. No toolkit edits/archive/publish; local evidence preserved.
