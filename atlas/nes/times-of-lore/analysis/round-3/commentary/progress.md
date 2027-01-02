# Round 3 • pass-003 • current-source review complete

[Preserved round 2](../analysis/round-2/commentary/progress.md) before refresh. Both frozen assemblies matched. Only the evidence for regions 177 and 178 changed. Carried forward all classified code and data review, rechecked the full listing for gaps and updated [all affected locations](review.json) across 212 regions and 1,267 units. No deferred source. [Two bytes remain unknown](uncertainties.md).

[Reading copy](reading-after.asm) checks

- Lines 17787–17885 and 19032–19082 show the stacked continuation and handler, operand in A and actor slot in Y. Replay advances its saved cursor by two independently of the live cursor.
- Lines 19170–19217 show replay slots 0, 2 and 5 using IgnoreActorCommand. Slots 3 and 4 place the actor immediately, while live slot 4 sets a target at 17958. Renamed IgnoreInitialCommand to AlternateReplayReturn and qualified the inferred role. No selection established.
- Checked long stretches including sound headers, register clearing and quest messages. Lines 9590–9628 now explain the gauge deficit threshold and paired sprite stride.

Fresh [verification](verification.json) byte-identical, source SHA256 d84fb0e76c1eba980b895fc8ee97d58da0d946d7d376bf677371d875bdd36b96. Reading copy refreshed. No new execution, leads or toolkit issues. Final editorial acceptance pending.

## Pass-003 final editorial acceptance

[Coordinator review](editorial-audit.md) and [audit](audit.json) passed for 212 regions and 1,267 units with a freshly rebuilt byte-identical listing and refreshed reading copy. Two structural unknowns remain.
