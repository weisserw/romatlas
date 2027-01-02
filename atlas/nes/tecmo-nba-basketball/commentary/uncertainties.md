# Round 3 uncertainties

The [user-authorized fallback](../analysis/d3/review.md) counts four bytes as Manual Data with zero confidence. Their meaning and structure remain unresolved. [Prior checks](../analysis/redirect/r2/review.md) covered references, consumers, matching layouts and alternate exits. No new lead or reachability claim.

| Physical file span (hex, inclusive) | Effective PRG slots | Source line | Limit |
|---|---|---:|---|
| C0F4 | 6,7,14,15 | 7559 | Both ten-tile rows end before this byte. Spare tile, separator, padding or return possible. |
| 187BC–187BD | 12,13,14,15 | 26592 | Both two-choice groups exhaust the target planes. Constants, padding and returns could mix. |
| 1E177 | ?,?,14,15 | 35657 | Column upload already returns before this byte. Six camera limits follow. Spare constant, alignment or separate return possible. |

Carry forward [pass-002 limits](../analysis/round-2/commentary/uncertainties.md) on detached returns, the alternate score entry and RAM reuse, and [earlier limits](../analysis/round-1/commentary/uncertainties.md) on presentation, patterns, possible DMC material and inferred names.
