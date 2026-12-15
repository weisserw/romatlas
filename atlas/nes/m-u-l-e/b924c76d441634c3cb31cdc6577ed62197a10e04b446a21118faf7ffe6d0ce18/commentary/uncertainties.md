# Commentary uncertainties

## Three isolated bytes under Manual Data

The [manual fallback](../analysis/manual-fallback.md) assigns each $60 generic Data at zero confidence. The [boundary review](../analysis/redirect/r2-seams/review.md) found no separate entry or consumer. A return stub and a literal remain possible at each location.

The [prior comparison](../analysis/redirect/r1-contracts/review.md) found examples of both independent return stubs and a data pointer beginning with $60 after an RTS. The [pause sample](../analysis/round2/pause.log) confirms the first return at the cursor and pause boundaries. Neither execution establishes the second byte. Review any newly identified callback or data indexing convention against the physical byte it selects, preserving the active bank context. Repeating ordinary returns cannot decide the issue.

* [File $183F5](source/game.asm#L12004) maps to $83E5 with banks 12, 13, 14, 15. PlacePlotCursor balances its stack and returns. ScrollHeadline starts one byte after this $60. No known callback distinguishes a null routine from a spare byte.
* [File $18768](source/game.asm#L12465) maps to $8758 in the same context. ApplySpeciesBonuses returns and the two mode rows use unsigned indices starting at $8759 and $875C. Their layout gives no role to a preceding literal. A separate constant and a return stub remain possible.
* [File $1E076](source/game.asm#L23475) maps to $E066 in fixed bank 15. PollWithPause exits through $E065 and PollControllers starts at $E067. No separate slot or inline field selects the intervening byte.

## Limits of interpretation

The [price prefix](source/game.asm#L5213) and [visitor lock store](source/game.asm#L12971) have static entry contracts. No actual caller is established. The [forced founder path](source/game.asm#L17803) reads beyond [its 13-byte title](source/game.asm#L17851) into code and stalls waiting on $627B. Its natural entry and a mechanism for clearing the flag are unknown. See the [experiment](../analysis/redirect/r1-contracts/review.md) and [capture](../analysis/redirect/r1-contracts/sfounder.json).

The plot and market algorithms have static descriptions. The exact intended weighting of computer decisions, high-level purpose of some delay flags, source of several short constant rows and exceptional arithmetic preconditions remain uncertain. Voice cue names follow call sites. They are not transcriptions. Four-byte scoring values live in six-byte records. The extra bytes are left uninterpreted. Data names do not imply a natural visit to the corresponding screen. The site-specific aliases describe the current use of reused storage and are not permanent ownership claims.
