# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001b — redirect questions

All offsets below are file offsets including the header. The switchable players run with physical slots [2,3,14,15] for pair one and [12,13,14,15] for pair six. Fixed routines use [null,null,14,15] where the lower pair is immaterial.

* [7C87](source/game.asm#L1443) and [1C84E](source/game.asm#L12722). The directory setter ends in a jump to AdvanceTrack in one copy and inline arithmetic plus RTS in the other. Both have another $60 before the repeat handler. Compare the full handler order and return conventions, including the eight dispatch words and the direct entry into the pattern call body. Does a shared routine boundary establish a return or discriminate against an inter-handler spacer?
* [7E7C](source/game.asm#L1728) and [1CA2E](source/game.asm#L13008). Both tick loops tail-transfer to their flush routine before $60. The nonzero duration branches skip it. Check whether analogous exit paths in the other channel helpers preserve redundant returns. Distinguish an encoding pattern from evidence of a separate callable return.
* [19E66](source/game.asm#L8408). BeginMechFall sets the falling sequence and jumps into ArmMechAction. The next pose event reader begins one byte after the jump. Compare other direct tails to that setup and any indirect entry contract landing at $9E56. This byte lacks the paired audio correspondence.
* [1B0C8](source/game.asm#L11078) and [1B0E1](source/game.asm#L11105). The next and previous stop requests both have CLC and RTS before $38 and a shared failure return after it. Compare their exact carry contracts with FindNextStop and FindPreviousStop, especially the behavior of equal and absent stops. Carry is already set on the two direct rejection paths in each routine. Determine whether the surrounding complementary exits support a redundant setter despite those bypasses.

These are open questions, with no changed classification. The reset stubs' final jump overlaps an operand in the normal fixed mapping. No alternate execution at that destination was assumed. Labels for pickups, hazards, the lift and the final chamber describe the best reading of the tests and coordinate changes. The exact identity of many actor types, the meaning of every animation variant and the boundaries inside mixed resource banks remain open. Gameplay context and artificial routes are recorded in [gameplay](../analysis/gameplay.md) and [scenarios](../analysis/scenarios.json).
