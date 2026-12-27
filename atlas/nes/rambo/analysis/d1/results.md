
## Pass 001 • Rambo NES • incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

One physical byte remains unresolved, despite rounding. [Internal map](state.json) has 522 evidence-bearing entries, 69 labels. Editorial review pending. Counts below use disjoint physical intervals including header, and group image/text with data.

| PRG 8 KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 through 9 each | 0 | 8192 | 0 |
| 10 | 4300 | 3892 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 76 | 8116 | 0 |
| 13 | 7926 | 266 | 0 |
| 14 | 7826 | 365 | 1 |
| 15 | 6582 | 1610 | 0 |
| Total | 26710 | 104377 | 1 |

The [baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both rebuilt byte-identically. map.validate succeeded before save and export. [Current](../maps/current.json) equals [pass-001](../maps/pass-001.json), SHA256 374415b0cef20891ae4cb3441e176604adb002df5eef0bcb8582ebfc0dafebaf. [Generated assembly](../generated/pass-001/game.asm) has no generation diagnostics. Input SHA256 remains b9c0530abaad9ab98a714f03aa5aa2e135fed82f2f2f990da62d9e9505e78cb3.

Execution is separate. [Routes](scenarios.json) and [gameplay notes](gameplay.md) document the title and both choices, mission-code entry, natural prison briefing, helicopter landing and movement at base, RAM-assisted water area, final helicopter fight, return and closing scene through THE END. Trace windows yielded 3763 natural starts spanning 7766 bytes and 4805 edited starts spanning 9858 bytes. Union 5617 starts spanning 11581 bytes. Aggregate drops zero. Detail intentionally discarded, see d1/*.summary, physical contexts in d1/*.ctx. All starts also fit the independent static graph. Observed annotations represent natural instructions only (7760 bytes after selecting the longer view at overlaps). Edited execution carries no natural reachability claim. No inherited leads. [Toolkit report](toolkit-issues.md) has one confirmed input-parameter issue, NES-01, worked around with complete button arrays. No blocker.

Redirect question is physical $1C4CA, CPU $C4BA in bank 14. The $C4B6 scene call returns to $C4B9 RTS. A second $60 follows before a separately called routine at $C4BB. No direct edge, trace hit or literal $C4BA word found. The other fixed-bank double RTS at $D71D/$D71E has explicit conditional branches to the second return. Test for a computed or stacked return convention, or evidence of a separate stub or boundary byte. The one-byte decode and adjacency do not distinguish these. No need to replay routes without a new discriminator.
