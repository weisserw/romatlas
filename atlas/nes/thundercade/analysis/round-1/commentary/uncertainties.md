# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001, local semantic limits

* [Title timing](source/game.asm#L7690) has a static route to the extra menu. The idle sample, fourth demo count and P1 A timing have not been reproduced together. A bounded check could snapshot before the third color column after demo four, then press A across a single yield. The normal input API needs button arrays.
* [The core](source/game.asm#L730) assumes ten child reservations. The artificial defense scene established the group, without proving a normal defeat or the surviving players' natural ending route. The exact encounter names for stamp and formation variants and the intended roles of all attachment poses remain open.
* Several edge effects are literal observations of instructions. [Score overflow](source/game.asm#L2776) decrements a different byte from the one set to five. [Target comparison](source/game.asm#L5164) uses object X on one vertical subtraction path. [Spread fire](source/game.asm#L5324) attempts three directions but the shot latch can block subsequent attempts. [The emitter](source/game.asm#L3900) reloads a flag byte after masking it. Their intended effects and natural occurrence have not been established. No behavior was patched.
* [Loss frames](source/game.asm#L13225) explain an indexed read beyond the five visible poses after the player is hidden. [The direction lookup](source/game.asm#L13812) can read the first byte of the following fill for contradictory horizontal input. Indexed reads can cross boundaries without implying an additional dedicated table. [The control for period low](source/game.asm#L12258) appears to be superseded by note decoding.
* Active subsets of the graphics, layouts and audio streams are not inventoried individually. Use the consumer descriptions, the page-specific pointers and [the original investigation](../analysis/investigation.md) for bounds. An observed structural region does not mean that every possible selector is reachable. No new structural question arose during commentary.
