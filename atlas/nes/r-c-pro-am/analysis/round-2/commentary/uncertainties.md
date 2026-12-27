# Commentary uncertainties

## Round 2 · pass-002

R001-contact remains open at file $48FB, CPU $C8EB in [0,1,2,3]. See [pickup endings](source/game.asm#L10548) and [guard and carry comparisons](../analysis/redirect/r001-contracts/review.md). The nearby returns have incoming guards. GrantProtection always jumps to ConsumePickup and the next test exit clears carry itself. An isolated RTS would preserve carry, so the byte cannot supply the usual positive test result independently. A vestigial return and a spare byte remain possible. Is there independent evidence of an unguarded return convention, an alternate entry or a non-code boundary? Revisit only if a distinct comparison emerges. Forcing entry cannot distinguish the alternatives.

R001-audio now has a [static call](source/game.asm#L943) at file $033C–$033E, CPU $832C in [0,1,2,3]. [Transition comparisons](../analysis/r2/verify.log) support the voice reset and subsequent score comparison. Entry remains unconfirmed. The graphics lookup at the same CPU address uses [4,5,6,7].

## Pass 001 · Interpretation limits

The exact on-screen identities of several obstacle and weapon variants, the reason for saving and immediately restoring coordinates in SaveContactTarget, and course byte four (zero-based) remain unclear. The award tile selector reads across the game entry jumps and nearby bytes. This overlapping read does not establish a separate table. Voice scheduling is documented mechanically, without assigning names to every sound. The source identifies the shared rectangle list in the tail of SoundData, file $56ED–$5711, via DrawPanelDecoration and the six-byte descriptor, terminator and 30 tile reads. The broader Data classification still applies.
