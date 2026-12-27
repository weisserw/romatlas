# Commentary uncertainties

## Round 3 · pass-003

[UnresolvedContactByte](source/game.asm#L10590) at file $48FB, CPU $C8EB in [0,1,2,3], is Manual Data by user authorization with zero structural confidence. The [prior comparison](../analysis/redirect/r002-contact/review.md) found neither a guard targeting a return here nor a distinguishing read or padding pattern. GrantProtection writes a per-slot timer and jumps to ConsumePickup. NoCourseHit clears carry independently. R001-contact remains ambiguous. No new execution or data-use claim follows.

R001-audio now has a [static call](source/game.asm#L943) at file $033C–$033E, CPU $832C in [0,1,2,3]. [Transition comparisons](../analysis/r2/verify.log) support the voice reset and subsequent score comparison. Entry remains unconfirmed. The graphics lookup at the same CPU address uses [4,5,6,7].

## Pass 001 · Interpretation limits

The exact on-screen identities of several obstacle and weapon variants, the reason for saving and immediately restoring coordinates in SaveContactTarget, and course byte four (zero-based) remain unclear. The award tile selector reads across the game entry jumps and nearby bytes. This overlapping read does not establish a separate table. Voice scheduling is documented mechanically, without assigning names to every sound. The source identifies the shared rectangle list in the tail of SoundData, file $56ED–$5711, via DrawPanelDecoration and the six-byte descriptor, terminator and 30 tile reads. The broader Data classification still applies.
