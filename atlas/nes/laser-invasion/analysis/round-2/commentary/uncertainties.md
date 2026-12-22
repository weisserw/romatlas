# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

C1. In [13,3,14,15] physical $1AABE branches on the decremented $0578,X to $8AB6, inside the $1AAC6–1AAC9 gap. Check the JMP $86C8 against the same bank and the timer's alternate animation path. Test siblings near $1A9D9, $1AA5B separately.
C2. Physical $6E9 and $6EC in [0,1,14,15] both jump into $887–8D7. Compare the four-byte pattern against the indexed readers and check $1C368 as a bank wrapper before deciding whether execution and data overlap.
C3. Check page 10 $149A7–149B4 with the briefing pointer readers, and $15482–1549F against the nearby branch targets. Compare $778E–779E in [13,3,14,15] against the adjacent delay helpers. See analysis/r1/handoff.md and unknown.txt for bounds.

C2 update. RaisePitch and LowerPitch at page 0 CPU $86EE and $879F dispatch to complementary indexed reads at $8877,Y. One compares PitchIndex against 80 before the read, the other rejects zero before decrementing. Check all assignments to $56 and whether the conflicting transfers can also reach the candidate table.
