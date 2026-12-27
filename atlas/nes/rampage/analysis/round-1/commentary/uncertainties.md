# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The six open intervals remain D1-residual. Physical offsets include the header. See the [earlier tests](../analysis/investigation.md#d1-residual--blocked-for-this-pass-hand-off-to-redirect) and these source locations in [game.asm](source/game.asm).

| File interval, inclusive | PRG bank | Source line | Remaining question for redirect |
|---|---:|---:|---|
| $14466–68 | 10 | 16156 | Does the apparent transfer to the layout comparator's exit belong to its control flow or merely resemble a jump? Compare unused tail transfers around other carry-returning predicates. |
| $184C3 | 12 | 24553 | Check whether a channel cursor, table or alignment rule can reach the zero before PlayEffectStep. The preceding decoder returns to its command loop. |
| $1C20E | 14 | 28258 | Compare the possible RTS after the unconditional day loop with generated-looking epilogues of similar top-level loops. |
| $1CE1D–1F | 14 | 29795 | A jump to $CCA5 would leave the warning routine for a different player-check path. Compare its required player pointer and stack depth with those at the call and at the target before attributing a role. |
| $1D914 | 14 | 31270 | EraseContinueText already jumps to EraseEndText's RTS. Test for redundant epilogues in other paired strip writers. |
| $1EE46–48 | 15 | 34375 | Compare the skipped triple with executed NOP runs after the layout calls. Both adjacent paths already have destinations, so timing at the visible branch alone cannot establish execution. |

The playfield, player, collision and audio descriptions use record access, callers and dispatch tables. The exact artwork and game-world identity of many actor forms, individual item rewards, sound effects and scenery patches are unresolved. Sprite groups and actions are named for the movement, timing, flags or rendering they implement. Names such as shooter and carrier describe the observed algorithm and do not identify a particular enemy model. Zero page has substantial reuse. Several pointer and arithmetic pairs are named for one major use, with local aliases for unrelated uses such as title counters, energy segments and collapse results. The code for a command or object does not imply that ordinary play selects every ID. Banked labels and View constants retain separate file and CPU interpretations.
