# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 physical questions for redirect (see analysis/investigation.md)
* $3995–98 in pair 0/1 precedes the possession masks. Compare B5 00 B6 00 with controller/facing references to zero page $B5 and $B6, and test whether a word list or an X-indexed entry fits the live flags at $B989.
* Pair 8/9, $1313B and $1318F. Compare sibling branch and exit layouts for a skipped RTS, checking the incoming stack contract separately at each.
* Fixed pair 14/15, $1E64A–4B. Check whether the following join uses A before clobbering it and whether analogous paths supply zero. At $1E908 compare mode flag setters with the following independent helper for a possible redundant return.

### Findings and next checks

* At FilterSecondObject the positive branch reaches DrawSecondObject directly. Its LDX Mode and LDA ActivePlayers,X overwrite both the flags and A before use. The negative path jumps to NextDepthObject. This weakens a live zero-initializer interpretation at $1E64A. Compare the sibling first-player filter and look for alternate entries or redundant initializers with independently supported surrounding code.
* At $1E908 the preceding bytes form short runs of values 0 through 2, with another $60 earlier among apparent constants. Test whether the byte completes a repeated grouping, comparing actual pointer targets and the preceding $1E8F2. No mode flag setter was proven here.
* $1313B and $1318F sit on the first-player side of a closely paired strategy. Align PlanFirstDefense, TryFirstChallenge, PlanFirstPossession and SteerFirstAttack against PlanSecondDefense and PlanSecondPossession in window 6. Check branch convergence and surviving return stack separately. The two four-byte masks at $13150 and $1A7D2 agree.
* At $3995 the putative words point to FirstFacing and SecondFacing, followed by 00 0C C0 masks for possession. Look for a mechanically parallel pair or replication of the indexed-load sequence. The following masks are independently used by TrackBallContact.
* Outside the residuals, VariantColors starts 56 bytes before UploadBackdropPatterns despite a 64-byte copy. The palette read therefore includes code. ContestMessages ends with a zero that is also the MessageOffsets base. Keep these read aliases separate from physical ownership. Frame slots 3, 4 and 18 name PollControllers, an RTS helper. Its use via direct NMI dispatch is unclear.
* Scratch roles overlap. WorkLo and WorkHi store both sums and pointers, and DivisorLo doubles as a selection limit. Stats follow player field sets via release, catch, steal and scoring writes. The steals and rebounds column names are inferred from grounded possession changes and airborne catches. Exact animation meanings, AI motives, obscure mode flags and audio parameter units remain provisional.
