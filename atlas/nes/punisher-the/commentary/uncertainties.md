# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2

The pass-001b questions are preserved with the old tree under analysis/round-1. The split command vectors, picture expansion, map header and sound layout checks are recorded in analysis/redirect/r1a and analysis/r2checks. Branch destinations now have names, but exact character identities, unused script selections, map lookup boundaries and the purpose of isolated sound values remain uncertain.

### Return stubs or separators

All eleven residuals are $60 in PRG. See analysis/r2gaps.json and the local notes in source/game.asm. The indexed-base and raw-word checks in analysis/c2stats supplement the accepted direct edge and dispatch checks. The following potential aliases do not establish use.

* Bank 11 $CA73 occurs as a word at physical $17597 across the zero-page operand of LDX and DEX. The schedule high list would need index 221, beyond its 35 entries.
* Bank 12 $A16F occurs as a bank-nine track address. $B73A occurs twice in compressed picture bytes in bank ten, and $B7DA really is a frame pointer there. The bank-twelve duel and recoil selectors address much shorter lists. The 7-bit duel selector cannot span the full distance even from the reaction table.
* Bank 14 $8A42 would require picture index 32 or health index 48. Neither fits the established lists. Bank 15 $E32B would require stage 28 or health index 33. The 28 stage entries and five health choices already end before it.
* Bank 15 $E50B appears inside a closing packet in bank eight. The other four bytes have no matching PRG word or nearby indexed base in the applicable windows. The accepted split vectors and the bank-five screen records give no additional entry. Two short screen records share vector positions with the following record. Their nominal values are outside PRG.

For redirect, compare the repeated boundary convention to dispatch-selected adjacent RTS stubs (bank six mission update selectors four and five, bank twelve hit types 36 and 37) and reachable hooks such as ReturnFromDuelHook. Consider whether the shared structure supports standalone returns without assuming callers. A direct caller is not a requirement. The distinction from separators remains open here.

### Data grouped under shared regions

The screen streams in analysis/c2results each expand to 1024 bytes, including the escaped bank-eight stream. The fifteen closing lists run consecutively from bank eight $B81D to $BE5D exclusive using size-inclusive records and zero terminators. The poster directory selects seven 40-byte groups. Named structures are split in the commentary inventory without altering the structural map. Repeated small fields near map and frame records may combine several lists. Existing scans and indexed reads support only the stated layouts.

### Final disposition

[Redirect r2a](../analysis/redirect/r2a/report.md) completed the proposed comparisons. Consecutive known returns have independent slots or control edges. None of the eleven bytes has a comparable contract or a demonstrated data role. The ending chord selects another face in the same script and leaves these boundaries unchanged.
