# Limits of the current interpretation

The five isolated returns now have Static instruction identities. See the
[comparison](../analysis/redirect/r1-returns/review.md) and
[pass-002 checks](../analysis/check2.txt). Their preceding jumps bypass
them. No separate entry or execution is established for any of the five.
Source locations refer to the return labels.

| File | Return | Effective 8 KiB PRG banks |
|---|---|---|
| $07FC9 | [Marker](source/game.asm#L2201) | 2, 3, 14, 15 |
| $14EC7 | [Standings](source/game.asm#L9477) | 10, 11, 14, 15 |
| $1923E | [Runner](source/game.asm#L15527) | 12, 13, 14, 15 |
| $1A13F | [Tag](source/game.asm#L17173) | 12, 13, 14, 15 |
| $1CD5B | [Audio](source/game.asm#L20652) | unspecified, unspecified, 14, 15 |

The standings and series fields, roster status bits, close-play variants,
CPU strategy and sounds are interpreted from readers and writers. Exact
baseball rule names, some action identities and the reason for particular
thresholds remain tentative. A lookup label names an operand base, which
can precede its first used byte. Static tables and tile storage do not
establish that every member is used. CHR groups reflect physical storage.
Some PRG tails and packed streams have unresolved internal divisions.
See [investigation](../analysis/investigation.md) for reachability and
[scenarios](../analysis/scenarios.json) for artificial state caveats.

The [title route](../analysis/redirect/r2-credits/review.md) showed the
first page and a skip back to reset. The remaining pages follow from the
[three page spans](source/game.asm#L10814). Entry from the season results
is static. The skip test checks the sequence index for any nonzero value,
so a partial match could also enable it if it survives to that screen.
