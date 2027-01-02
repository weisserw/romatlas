# Pass-003 final editorial review

The [pass-002 review](../analysis/round-2/commentary/editorial-audit.md) covers the unchanged material. Compared the source changes and the current inventory with pass-003. The frozen state, baseline and source mapping agree with the live map. The 1,950 reviewed regions contain 3,085 named units with definitions and continuous coverage of all 524,304 bytes. No pending ranges. Numeric Choice suffixes describe selector ordinals. The new label describes position without assigning a purpose.

## Targeted checks in the refreshed reading copy

- [ByteBeforeRangeDispatch](reading-after.asm#L17168) retains the single byte at [90232,90233) as Manual Data under the [user exception](../analysis/r3/summary.md). A separate return and residual data remain possible. The previous path already returns. The doubled type indexes two biased bases and the four immediate-return entries select AttackReturn. The [range test](reading-after.asm#L17208) sets carry when it selects an action. With carry clear, the caller checks Z before trying the shorter range.
- [Contact handling](reading-after.asm#L24848) restores health when the action index remains nonzero. The [sentinel variant](reading-after.asm#L43101) checks health itself for $FF. [Slot assignment](reading-after.asm#L47548) explains the skip condition, frame-dependent pointer sets and facing bit. Only assigned odd slots advance the row cursor. Exact row bounds remain uncertain.
- [QueuePlayerPacket](reading-after.asm#L38769) combines two selector bits, saves X and publishes the cursor after all thirteen bytes. [TurnCompanion](reading-after.asm#L43841) explains the half-turn tie and carry-based decrement. [RejoinCompanion](reading-after.asm#L44087) separates signed distance from unsigned correction and gates descent on proximity and frame cadence.

See [remaining uncertainties](uncertainties.md), including three calls with uncertain bank context. The [strict audit](audit.json) and [fresh rebuild](verification.json) record the acceptance checks.
