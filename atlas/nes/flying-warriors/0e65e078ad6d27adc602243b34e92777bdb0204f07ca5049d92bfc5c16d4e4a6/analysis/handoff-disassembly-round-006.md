# Round006 disassembly handoff

## Round006 disassembly — complete copied suffix contracts accepted
ROM classification: 99.38% (260526 / 262160 bytes classified; 1634 bytes unknown).
Accepted R005-COMPLETE-COPIED-SUFFIXES: 14 new unique Static Code bytes, eight complete instruction records in five intervals; zero Data. Fresh configured release decode exactly matches proposed lengths/opcodes/views; physical bank mapping, Unknown-only placement, prior-region preservation and all ordinary successors checked. Exact ROM comparisons and accepted anchor kinds independently rechecked. Primary decisions.md, exact-comparisons.json, fresh-candidate-decode.json, accepted-contract-source.json and residual-primary.json in analysis/redirect/r005-complete-suffix-contracts reviewed. No execution or natural entry inferred.

Physical B7CB..CD and B7FE..B800 each independently match adjacent accepted AND #07/RTS pairs; argument A returns masked A, preserves X/Y and consumes one caller return. Missing leading LDA operands do not invalidate these complete suffixes. BF8B..8E matches two accepted JSR F059/RTS wrappers; fixed F059 dispatch saves the current PRG selector and restores it through F42D before returning, closing bank and stack contract. Precondition is valid service A/Y/scratch, not an observed caller. BFB6 RTS occupies the sole missing Code byte in the exact 77-byte mixed-role copy BF3D..BF89=BF8F..BFDB: 39 Data bytes followed by 38 Code bytes. This independently fixes its return role and boundary, unlike an isolated $60. 1FFE8..EA JMP C580 matches the adjacent accepted tail and another fixed wrapper; C580 clears carry then balances status/A pushes while performing sound/fade and returns using the existing caller frame. Prefix03/2F/70 bytes remain Unknown. Opaque copied-data alternatives do not explain these local accepted-role boundaries and closed mechanics; no original generator claim.

All supported connected continuations are accepted Code: physical F059 maps to 1F069; C580 to 1C590. Their dispatch/restore and fade paths are already classified. No new supported Unknown continuation emerged. Remaining malformed fragments, mixed BFDC target grid, EA NOP-versus-alignment slots, sprite partition, 253-byte block and small prefixes retain localized ambiguity documented by redirect decisions and residual-primary; no generic Data fallback was justified by lack of execution alone. Existing 1215 origin-backed executable CHR bytes remain unrepresentable under NES-001. No tiny-range terminal exhaustion claim: redirect may assess corrected premises and concrete new tests.

Representative stages1–4, distinct mechanics, late command combat, ending and scrolling credits already exercised; retained scenarios and redirect milestone review reused, no repetitive play/new execution claim. No known useful progression shortcut withheld.

| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3921 | 4181 | 0 | 90 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5495 | 2697 | 0 | 0 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7676 | 512 | 0 | 4 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7515 | 677 | 0 | 0 |
| prg 13 | 5487 | 2705 | 0 | 0 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6120 | 2059 | 0 | 13 |
| chr 0 | 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 0 | 8192 | 0 |
| chr 2 | 0 | 0 | 8192 | 0 |
| chr 3 | 0 | 0 | 8192 | 0 |
| chr 4 | 0 | 0 | 8192 | 0 |
| chr 5 | 0 | 0 | 8192 | 0 |
| chr 6 | 0 | 0 | 8192 | 0 |
| chr 7 | 0 | 0 | 8192 | 0 |
| chr 8 | 0 | 0 | 8192 | 0 |
| chr 9 | 0 | 0 | 8192 | 0 |
| chr 10 | 0 | 0 | 8192 | 0 |
| chr 11 | 0 | 0 | 8192 | 0 |
| chr 12 | 0 | 7615 | 0 | 577 |
| chr 13 | 0 | 7554 | 0 | 638 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete: 419 PRG +1215 CHR Unknown, exact complement analysis/disassembly-round-006/unknown-ranges.json. map.validate freshly passed; configured checkpoint maps/round-006-disassembly.json SHA256 d2bb65e4f7deb9a6913ef9b268448b2d90d8a5af4004bcbd88078c5aaa21121a; generated/round-006-disassembly is byte-identical (analysis/round-006-disassembly-verification.json). Current commentary/source and symbols.inc untouched. Previous full readability credit 2102 rows/3081 units applies to the input map; full current-source commentary is required after this map change. Final editorial audit remains pending.
No new toolkit issues found; existing NES-001 only, zero confirmed/suspected bugs; analysis/toolkit-issues.md retained. ROM/toolkit/history preserved, no archive/deletion/publication. Disk has 26 GiB available; no new bulk captures. Coordinator next preserves ENTIRE commentary history and prepares a fresh baseline before separate full commentary worker.

Exact resumable frontier: full current-source commentary after coordinator preservation/fresh preparation, then redirect on residual ledger analysis/redirect/r005-complete-suffix-contracts/unknown-ledger.json adapted to exact new complement. No terminal assessment performed.
