# Final editorial review at pass-002

Accepted current-source readability. The physical inventory and baseline match the current map and state. All 146 regions and 302 units retain review credit. Checked every unit location against its label, including all direct JSR destinations and labeled binary includes. The only definitions with digits are PatternBank0 through PatternBank3, the four CHR selections. No address suffixes or unused constant definitions remain.

Reused [prior reading checks](progress.md) for audio, course lookup, display decoding, tournament and stride logic. In [game.asm](source/game.asm#L2701), AdvanceSamples puts the latest mat rows at index zero. Revised branch names and stride operands to reflect movement toward newer samples. StableCenter at 3034 requires both matches for set carry. SearchCenter at 3073 clears carry on any match. Clarified the finish timer at 5812 and contact latch at 7798. TestPartnerOverlap at 7783 and ProbeAhead at 10066 now share the effect offset derived from the object and effect flag arrays. Removed three unused aliases and updated source references.

Fixed PRG banks [0,1,2,3]. [RET-01](uncertainties.md) remains unclassified at physical $7708, CPU $F6F8. The adjacent exit and the active path both bypass it. The apparent pointer crosses sprite fields. No source review deferred. Classification remains incomplete.
