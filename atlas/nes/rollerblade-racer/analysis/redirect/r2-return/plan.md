# Pass-002 • R1-return review

Use [round 1](../r1-fixed/review.md#r1-return) for selector and script constraints. Compare the lone byte's support to accepted static fragments in [pass 2](../../pass2/apply.py). Check two deltas before deciding.

* [First scan](../r1-fixed/check.py) uses non-overlapping regex matches for $D8D8. Check overlapping positions and their map owners for any distinct stacked destination construction.
* Round 1 compared JMP-to-RTS pairs. Also test whether the fixed pair has an independent convention for identical isolated return stubs or extra bytes aligning split tables. Check physical neighbors, operand readers and encoded table starts. A repeated supported unselected stub or a distinctive alignment rule could resolve code vs spacer. Stop on ordinary selected stubs, conflicting parity or coincidental byte matches without independent contract.

Recompute the internal complement and inspect current commentary and milestone changes. No new runtime trial unless a discriminator appears.
