# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

- File $015BF, CPU $95AF with [0,1,6,7]. [Motion sampling](source/game.asm#L3542) masks direction and phase to three bits each. The last 64-byte body ends at $015BE. [The following byte](source/game.asm#L3661) remains outside this supported lookup. An extra return, marker or alignment value could all encode $60.
- File $0F394, CPU $F384 in fixed slot 7. [Intermission](source/game.asm#L10753) returns at $F383. The following $60 has no established fallthrough or direct entry. Compare independent bank tails and check computed entries or references into these two locations. The matching $60 before zero runs is suggestive. It does not establish identical roles. [SelectPitchBlock](source/game.asm#L4179) even indexes relative to the preceding return byte, so inspect bases and effective indices separately.
- [ActorHandlers](source/game.asm#L78) slot seven names a cell in the list. Its intended use remains unknown. [QuickSpawn](source/game.asm#L1266) inherits dispatch Y for its first direction fetch. That read is not demonstrably variant-indexed. Names for actor classes and transient images reflect their state changes, without assigning artwork or natural reachability.
- [ClearMessageRows](source/game.asm#L6985) has an understood four-row transfer contract and no confirmed caller. The light-sampling path is described from its control flow. Peripheral behavior has not been verified. Detailed image subjects, voice timbres and precise reuse of background patterns remain open.
