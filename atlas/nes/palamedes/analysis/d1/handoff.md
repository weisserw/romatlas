
## Round 1 disassembly · pass-001 · incomplete
ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Bank | code | data including metadata | unknown | observed code
---|---:|---:|---:|---:
Header |0|16|0|0
PRG0 |5244|2948|0|2098
PRG1 |3883|4309|0|889
PRG2 |3177|5015|0|2084
PRG3 |1873|6318|1|1587
CHR0–3 each 8 KiB |0|8192|0|0
Total |14177|51374|1|6658

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) verified byte-identical, map.validate ok. Saved state.json and maps/current.json. Exact map maps/pass-001.json SHA256 665df906f8c1e7fd5e2a686a244692531fd4dd9132b5a470b6c2b9aeb0e5ab9b, source generated/pass-001/game.asm. Evidence on all 431 regions. Full commentary pending. No incoming lead IDs. No blockers, no toolkit issues found ([report](toolkit-issues.md)).

[Scenarios](scenarios.json) and d1/*.json aggregate snapshots document selected frames only, intentional zero detail capacity, no aggregate drops. Union 3155 distinct instruction starts, 2106 normal (4424 bytes), 1049 additional artificial (2234 bytes). Further repetitive play unlikely to resolve isolated audio byte.

Static discovery from BFD0/C055/C0C1 in d1/check.py, then d1/crawl.py with analysis.decode and manual barriers at all 27 JSR C253 dispatches. C253 pops the caller PC, doubles selector and jumps via successive inline words. Lists end at coherent handler blocks, including shared returns and backward targets. No overlapping starts, anomalous opcodes or unexplained fetched PCs. Reset samples [0,1,2,3]. MMC1 control $1E, PRG 6 modulo two 16 KiB banks, other writes select CHR. Thus CPU $8000-$FFFF maps to file CPU−$7FF0. FFD0 duplicate also has a hypothetical low-slot reset view. d1/map1.py records static isolated contracts, per-range consumer checks and annotations (historical initial empty state only). Sprite records partition exactly by counts and triples. C48B video pointers partition FF streams. Numeric lookups bounded by code, uniform runs and header/CHR separately mapped. No execution inferred for generic data.

Redirect question D1-E64E, file $665E, CPU $E64E in PRG3. Is $60 structurally a redundant return? E64B jumps to E6F1 whose own RTS is E714. E625 calls E64F, leaving exactly one isolated byte. No direct path or clear noncode pattern. Inspect analogous audio exits, branch destinations and possible independent stub contracts before deciding. Opcode validity alone insufficient. No other residual. Commentary next.
