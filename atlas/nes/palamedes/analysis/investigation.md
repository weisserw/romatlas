# Investigation ledger

See the final disposition below the initial pass.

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

## Round 1 final disposition

[Redirect rejection review](redirect/r1/handoff.md) and [coordinator decision](progress.md) retain D1-E64E as unknown. Both second-controller routes confirmed the tail transfer. All four comparable returns have independent entries. No proposed classification, no ready follow-up, unchanged pass-001. Preserve [attempt history](leads.json) and reopen with an independent structural discriminator.

## Round 2 disassembly · pass-002 · complete under batch exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The restored store, current map and pass-001 matched before editing. Each physical complement was exactly [[26206,1]], within the ten-byte limit. The only change via map.annotate is region 432, file [26206,26207) = [$665E,$665F), PRG3 +$064E, CPU [$E64E,$E64F) with MMC1 [0,1,2,3]. User-authorized generic Data, Manual confidence 0, meaning unknown. The other 65,551 bytes retain structural support across 431 unchanged regions.

D1-E64E remains ambiguous. The tail JMP at $E64B goes to $E6F1 and returns at $E714. The call from $E625 fixes the next entry at $E64F. These bounds leave $60, possibly a spare RTS or a literal. Prior comparisons, references and sampled bypasses do not decide between them. The exception closes the map gap only. No new gameplay, research, execution or dead-code claim. Retain the round 1 blocked hypothesis.

Bank | Code | Supported data | Manual data | Unknown
---|---:|---:|---:|---:
Header |0|16|0|0
PRG0 |5244|2948|0|0
PRG1 |3883|4309|0|0
PRG2 |3177|5015|0|0
PRG3 |1873|6318|1|0
CHR0–3 each 8 KiB |0|8192|0|0
Total |14177|51374|1|0

map.validate passed before and after. Saved analysis/state.json matches exported maps/current.json and maps/pass-002.json, SHA256 da5c0f585a9c10e543ed2a0f849bf09757f5e368779e2e207b6309eab82d8be4. Verified contiguous coverage and byte-identical rebuild of generated/pass-002. Input hash unchanged. Full current-source commentary next. No blockers, no toolkit issues found.

[Prior ambiguity](redirect/r1/handoff.md) · [Lead record](leads.json) · [Verification](pass-002-verification.json) · [Toolkit report](toolkit-issues.md) · [Handoff](d2/handoff.md)
