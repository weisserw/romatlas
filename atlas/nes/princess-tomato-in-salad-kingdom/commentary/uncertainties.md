# Commentary uncertainties

## Round 2 · pass-002

* [Queue boundary](source/game.asm#L10015) at physical [0x3C475,0x3C476) is fixed $C465 in physical bank 30. The [manual exception](../analysis/r2-report.md) records generic Data with zero confidence. Queue cleanup ends at $C464 and WaitVideo opens at $C466. The [transfer checks](../analysis/redirect/r1/review.md) found no supported entry, consumer or recurring layout that distinguishes a standalone return from a spare byte. R1-C465 remains blocked pending new evidence.
* The sound tails at $854A and $890D in the audio bank have clear outgoing behavior but uncertain callers. The menu backdrop code in the play bank copies thirty bytes from a 28-byte static strip at $8BB8, extending two bytes into code. A read need not exclude instruction storage. No map change is implied.
* Individual sound effects, opponent identities, item meanings and several command-specific outcomes remain identified by behavior. Some interpretations concern a static handler contract only. Indexed data names identify access bases, including biased bases. Internal divisions and full consumption of large packed blocks remain unresolved. The original evidence for broad resources is retained in phase1-state.json and the review scaffold.

The later rival and credit routes in [scenarios](../analysis/scenarios.json) are artificial. They confirm behavior in those states and leave natural progression and exact story identities separate.
