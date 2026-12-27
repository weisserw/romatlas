# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001 · Redirect questions

Both gaps are in slots [0,1,2,3]. See [investigation](../analysis/investigation.md) and [physical listing](../analysis/r1/walk.txt). At file $33C–$33E compare the apparent sound-reset call with other screen entries and the two exits around Game Over. Could a static alternate entry account for all three bytes? At file $48FB check the calls and flag outcomes of the collision handlers for an independent return contract. Neither a valid opcode nor absence from recorded routes resolves the isolated byte.

The strongest comparisons for the first gap are GameOverFrame, CheckNewRanking, ShowRegistration, ShowGameOver and ShowStartMenu. The first voice's sign already gates the Game Over exit. Both following screen builders reset the sound engine themselves. Compare the attract path through ClearSessionMemory, which clears the voice records in RAM without writing the APU. For the second gap, TestCourseContacts branches on carry after the test but tail-jumps to the response. NoCourseHit explicitly clears carry. Consider whether any reachable or independently supported entry needs an unmodified carry instead. See [source](source/game.asm).

## Pass 001 · Interpretation limits

The exact on-screen identities of several obstacle and weapon variants, the reason for saving and immediately restoring coordinates in SaveContactTarget, and course byte four (zero-based) remain unclear. The award tile selector reads across the game entry jumps and nearby bytes. This overlapping read does not establish a separate table. Voice scheduling is documented mechanically, without assigning names to every sound. The source identifies the shared rectangle list in the tail of SoundData, file $56ED–$5711, via DrawPanelDecoration and the six-byte descriptor, terminator and 30 tile reads. The broader Data classification still applies.
