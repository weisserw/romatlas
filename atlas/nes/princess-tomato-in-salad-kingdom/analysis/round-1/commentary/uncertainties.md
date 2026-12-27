# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001c

* Physical [0x3C475,0x3C476) maps to fixed $C465, upper PRG pair 30/31. See source/game.asm near line 10015. DrainVideoQueue ends in its own RTS before this second $60. WaitVideo enters at the following PHA. No direct transfer in the classified listing identifies a role. For redirect, compare the raw pointer $C465 and stacked predecessor $C464 against actual pointer-consuming paths, including split-byte constructions. An isolated match would still need a supported consumer.
* The sound tails at $854A and $890D in the audio bank have clear outgoing behavior but uncertain callers. The menu backdrop code in the play bank copies thirty bytes from a 28-byte static strip at $8BB8, extending two bytes into code. A read need not exclude instruction storage. No map change is implied.
* Individual sound effects, opponent identities, item meanings and several command-specific outcomes remain identified by behavior. Some interpretations concern a static handler contract only. Indexed data names identify access bases, including biased bases. Internal divisions and full consumption of large packed blocks remain unresolved. The original evidence for broad resources is retained in phase1-state.json and the review scaffold.

## Final editorial review · pass-001c

The [R1 rejection review](../analysis/redirect/r1/review.md) resolved the proposed transfer checks without a structural assignment. No supported direct, indirect or stacked target identifies the byte. R1-C465 stays unknown. The later rival and credit routes in [scenarios](../analysis/scenarios.json) are artificial. They confirm behavior in those states and leave natural progression and exact story identities separate.
