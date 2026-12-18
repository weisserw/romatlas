# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001a review

Five single-byte gaps remain marked Unknown in game.asm. In pair 2 (slots 4,5,14,15), file 0x0ACA2 and 0x0AF18 lie after the roof fall and leader paths. In pair 6 (12,13,14,15), 0x18605 follows the room record lookup. In the fixed pair (upper slots 14,15), 0x1D8A9 and 0x1F98A follow the metatile reader and split scheduler. In all five cases the preceding RTS already provides an exit. Compare the independently established empty table targets HotelIdleActor and NoVoiceEffect, the callback loaded by StartHeldCue, and the repeated roof JMP/RTS templates. For redirect, check split and biased consumer operands, including synthetic return pushes and RAM callback installation, against these controls. A matching byte in isolation is inconclusive.

In pair 4 (8,9,14,15), HouseGuardRetry and HouseRetryJump branch back to their own JSR on a zero result. HouseJumpHit changes type but leaves JumpMode unchanged on the special jump path. If this combination can occur, inspect a bounded trace of the guarded calls and NMI nesting inhibition before drawing a conclusion about forward progress. The two direct relative branches are clear. This observation does not imply a bad boundary or a confirmed game defect.

Scene names are working descriptions from the recorded routes. Direction and actor names describe the observed field tests and trajectories. Enemy identities, the exact art in each pattern page, uses of some event flags, origins of duplicate return bytes and boundaries within the large map, graphics and music pools remain uncertain. Registers and temporary RAM are reused. The same physical byte can have multiple local names, especially in collision, rendering and dialogue. The source preserves that aliasing. Static code descriptions do not assert runtime coverage.
