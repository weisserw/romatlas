# Round 2 uncertainties

Each physical interval below includes its start and excludes its end. Both remain Unknown in [pass-002](../maps/pass-002.json). See the [neighbor and indexed read checks](../analysis/redirect/r2-neighbors/review.md), [contract review](../analysis/redirect/r1-contracts/review.md) and [lead history](../analysis/leads.json).

- **R1-GUARD** at $2426–2427, [UnresolvedGuardGap](source/game.asm#L5749). The jump and branch skip a possible isolated return. A matching exit with the same stack and branch contract, or an explicit literal reader, could distinguish its purpose.
- **R1-HOOK** at $C22A–C22D, [UnresolvedFrameGap](source/game.asm#L12340). The installed hook enters after this possible external transfer. The known mapping supplies no service at $5000. A matching service image, alternate entry contract or data reader would change that assessment.

The [earlier scan and grid questions](../analysis/round-1/commentary/uncertainties.md) are resolved structurally. [ResumePlayerOverlap](source/game.asm#L3502) depends on a preserved hit and active players. Its selection in play remains unobserved. The [seven zero bytes](source/game.asm#L16557) beyond the opening grid have no known separate reader. They remain generic Data. Cue identities, precise player poses, accessory wiring, alternate audio selection and use of every repeated credit motif remain uncertain. No new structural leads emerged.
