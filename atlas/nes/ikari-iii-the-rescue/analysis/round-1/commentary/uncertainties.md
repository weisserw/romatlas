# Remaining questions after pass-001

All offsets below include the header and are hexadecimal. The source preserves the original classification. The following questions concern eight unclassified bytes across six physical intervals.

| File interval, inclusive | Source anchor in source/game.asm | Bounded redirect check |
|---|---|---|
| 07889, 17889, 1B889 | PossibleReturn and its event and scene copies | At CPU $B879 in pairs 1, 5 and 6, a possible RTS follows a tail call to RequestSound. Compare the complete player-hit exits and state table lower bound. Check whether an alternate skip or indirect entry uses the common return. Duplication alone also fits stray residue. |
| 0FE0C | LayoutSeam | At $BDFC in pair 3, compare the last stage data endpoint with the corresponding packed-score sequence at file 07E0C. Determine whether an overwritten instruction suffix can be distinguished from a final record byte. |
| 1307B–1307D | PossibleJump between SecondApproach and ApproachPose | DispatchSummonerVectors selects SecondApproach and ApproachPose in consecutive slots 6 and 7. Inspect alternative control-flow targets for $B06B in pair 4. The following margin test branches to $B08B, the same destination as the possible jump. Check the distinct roles of shared exit stub and incidental bytes after RTS. |
| 13BC6 | BehaviorSeam | At $BBB6 in pair 4, trace the action table index domain from ManeuverIndex and TerrainManeuver. Compare its upper endpoint against the last operand of the shot check in pair 1 at 07BC6. |

The two partial copies have no established independent runtime entry. In pair 4 the calls at 13C6C and 13D0A still encode the gameplay knockback address, but $B596 overlaps burst offsets in that mapping. There is a similar mismatch between projectile bounds and the current maneuver tables. Avoid projecting the gameplay mapping onto these reads. The event and scene contact tails preserve a modified actor attachment path that leaves the high Y byte alone.

The sort pointers named ScoreSources in the map point at player and actor ground Y, independently of packed score accounting. Script names describe motion and state changes. Exact actor identities, some timer purposes and unused choices are open. Stage pages, CHR pattern backing, sound streams, presentation material and sprite records retain local binary storage. The source names known directories and field formats without inferring individual assets, complete stream reachability or padding provenance.
