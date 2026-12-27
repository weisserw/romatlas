# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 2 • R1-day

The remaining unknown is file $1C20E, PRG 14 at $C1FE with slots [–,–,14,15], [source](source/game.asm) line 28271. The back edge bypasses this byte. Reset jumps into the main routine, and the temporary module frames have already been consumed. ResetSession starts independently at $C1FF. A leftover RTS and a separator still fit. The paired strip writers supplied a matching body for $D904, a distinction absent here.

For redirect, can a recurring boundary convention across top-level loops with no enclosing call distinguish the spare return from a data separator? Compare only independently identified endings, accounting for side entries. The [earlier controls](../analysis/redirect/r1-contracts/review.md) already cover jump/return pairs with live return entries and synthetic continuations. Repeating calendar gameplay alone would not resolve this.

The [five resolved intervals](../analysis/progress.md) have static roles. The lone zero has no established command or record meaning. No caller is assumed for the bypass, first-player jump, strip return or three NOPs. The NOPs have no established timing purpose.

The playfield, player, collision and audio descriptions use record access, callers and dispatch tables. The exact artwork and game-world identity of many actor forms, individual item rewards, sound effects and scenery patches are unresolved. Sprite groups and actions are named for the movement, timing, flags or rendering they implement. Names such as shooter and carrier describe the observed algorithm and do not identify a particular enemy model. Zero page has substantial reuse. Several pointer and arithmetic pairs are named for one major use, with local aliases for unrelated uses such as title counters, energy segments and collapse results. The code for a command or object does not imply that ordinary play selects every ID. Banked labels and View constants retain separate file and CPU interpretations.
