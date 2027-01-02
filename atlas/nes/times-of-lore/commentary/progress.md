# Commentary progress · pass-004

Preserved [pass-003](../analysis/round-3/commentary/progress.md) before preparing the new baseline. Compared the map, state and generated assembly. The same 210 Static records, source boundaries and bank contexts remain. Reviewed Manual Data 211 and 212 individually. Neither intersects a named unit. All 212 [regions](review.json) and 1,267 units reviewed with no deferred source. Checked unit locations against labels and inspected long gaps between comments, including the sound headers, channel resets and profile dispatch.

In the [reading copy](reading-after.asm), lines 19752 and 20618 record the [exception](../analysis/manual-fallback.md). Either $60 could be an independent return or a detached literal. No new consumer is implied. [Other unresolved meanings](uncertainties.md) carry forward. No names or execution claims changed.

- Lines 16896–16930 follow the palette ID, byte count and destination through the bank change to the two staging loops and request bits.
- Lines 18630–18664 show where the delta index gives way to the high coordinate byte, how subtraction removes the bias and how carry updates each word before pattern resolution.
- Lines 19721–19750 show the ninth difference bit entering the low byte before division by eight. Lines 20606–20640 separate the last pickup height and the independent destination offset with its high-byte borrow.
- Lines 21371–21442 distinguish the field comparison, upper flags and low three phase bits, including the shared reply for phases six and seven.

Fresh [verification](verification.json) rebuilt the original byte-identically and the reading copy was refreshed. Final editorial acceptance pending.

## Final acceptance · pass-004

The [editorial review](editorial-audit.md) and [strict audit](audit.json) passed for all 212 regions and 1,267 units. The audit freshly verified a byte-identical rebuild and refreshed the reading copy. Source SHA256 f941a63979e5b8951169acb85da84c349c3ba7e8c87addc7a0367446c8fc5141. No outstanding editorial work.
