# Round 3 uncertainties

[Pass-003](../maps/pass-003.json) records four bytes as generic Data under the [user's Manual exception](../analysis/manual-fallback.md). Neither range has a proven purpose, reader or execution path. The labels below identify locations in the local source. Both map records remain unlabeled and have no CPU execution views. File offsets include the header. CPU addresses below assume physical PRG banks [0, 1, 6, 7].

- **R1-GUARD** at file $2426, [GuardBoundaryByte](source/game.asm#L5749). The jump to ApproachGuardPoint and the branch to FollowCarrier both skip $A416. This could be a former return or a spare literal. No selector or stack contract distinguishes them.
- **R1-HOOK** at file $C22A through $C22C inclusive, [FrameBoundaryBytes](source/game.asm#L12340). ServiceFrame ends with a return. Its enabled call enters CallFrameHook at $C21D, past these three bytes. They could encode a jump to $5000, which has no known onboard service, or be literals of unknown format.

The [neighbor and indexed read checks](../analysis/redirect/r2-neighbors/review.md) and [contract review](../analysis/redirect/r1-contracts/review.md) explain why the [two structural leads](../analysis/leads.json) remain blocked. Neither direct selection nor a matching indexed reader was found. Computed indirect reads remain possible.

The [earlier scan and grid questions](../analysis/round-1/commentary/uncertainties.md) are resolved structurally. [ResumePlayerOverlap](source/game.asm#L3502) depends on a preserved hit and active players. Its selection in play remains unobserved. The [seven zero bytes](source/game.asm#L16557) beyond the opening grid have no known separate reader. They remain generic Data. Cue identities, precise player poses, accessory wiring, alternate audio selection and use of every repeated credit motif remain uncertain. No new structural leads emerged.
