# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### Pass-001

Gameplay and traces establish the [mode routes](../analysis/gameplay.md). Slot names summarize the code in each mode. In particular channel state, AI parameters, item identities, individual poses, timers and scratch cells can have other uses. Shared names describe operations common in that storage. The alternate high-window copy uses the same encoded addresses. Its actual selection is unresolved. A label into a switched bank expresses the expected service under that contract, including when referenced by the duplicate. It does not establish execution there. The title and video scripts, tile dictionaries, audio data and packed sprite components retain generic spans where only some boundaries are supported. We used the [prior data inspection](../analysis/d1/handoff.md), direct operand references, relative strides and consuming loops. Several computed pointer targets may still be hidden inside grouped data.

#### Redirect

Physical offsets include the 16-byte header. Use the [physical complement](../analysis/d1/counts.md) for both copies. The review entries point to source lines for each gap.

* The [isolated returns](source/game.asm#L5606) near the terrain and video handlers and those in the upper pairs have no distinct direct entry. Cross-check split reaction lists, object handler pointers and script vectors including repeated dummy entries. Compare neighboring handlers for an unconditional exit followed by an unreachable common return. The ordinary empty trick and empty video commands already have defined handlers. The byte pattern alone cannot settle the remaining sites.
* [Title loop](source/game.asm#L10391) at pair 5 and the tail at physical 160FD–16103. Compare the delay and nibble branches with the [three-byte player](source/game.asm#L24031), especially whether a register/stack contract would permit a separate final return. The foreground enters via reset and loops on demand while title NMI has its own exit.
* For physical 1C1E9 and 3C1E9, compare the transfer with the fall routes in pair 0, checking which slot indices the fall routine actually accepts. For 1D592 and 3D592, inspect which alternatives in the actor-pair comparison end at the common pair iterator and whether the jump is a duplicated epilogue. Three-byte alignment with surrounding control flow is informative but does not establish a caller.

The level-five HUD branch appears to return to an earlier attribute loop. The scrolling decoder normally folds that variant back to level four. Check the level value at entry before attributing a live failure to this branch.
