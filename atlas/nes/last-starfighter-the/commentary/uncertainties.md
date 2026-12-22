# Commentary uncertainties after redirect

The [round 1 investigation](../analysis/redirect/r1-boundaries/investigation.md) resolves the earlier questions about shot speeds and the turn selector. The [original notes](../analysis/c1/pre-acceptance/uncertainties.md) preserve the earlier interpretation.

- Fixed PRG [0,1,2,3]. The two bytes in UnassignedPair at physical [8368,8370) match the HUD columns. Inline coordinates supply both labels already. No indexed or direct reader was established.
- The sixteen shot steps end before the contact tables. The seven used adjustments in each table correspond to frames 16 through 22. The pursuer uses 21. The following zeros have no established consumer.
- The first of eight turn pointers repeats the neutral pitch frame. The selector skips it. The two-by-three SkippedBlastPose fits the frame sequence but has no identified pointer. The three packed screens and all 148 terrain rectangles have confirmed sizes. Only 122 distinct terrain IDs occur in the stage lists.
- Six sound records have no confirmed playback call. Two bytes in the common record format have no identified reader. The final zero in each wave record and the isolated zero after the last motion script have unresolved purposes.
- The [approach test](../analysis/redirect/r1-boundaries/live.txt) confirms arming and landing under controlled RAM changes. Unaided progression through the approach remains unverified. No assertion of a separate ending or an exhaustive account of enemy and graphics variants follows.
