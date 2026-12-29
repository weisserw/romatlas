# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 • pass-002

Current-source readability complete for all 393,232 bytes, 1,031 reviewed
regions and 1,447 reviewed units. No ranges deferred. Final editorial audit
pending. The [prior phase](../analysis/round-1/commentary/progress.md)
remains intact. Both frozen inputs changed. The generated assembly comparison
and physical inventory matched outside the five one-byte returns. Preserved
the reviewed symbols and prose at matching boundaries and checked the
adjacent control flow against [pass-002](../analysis/progress.md).

The [listing](source/game.asm) includes 836 distinct code unit names. Five
detached returns now explain which paths bypass them. Separate entry remains
unproven. [Interpretation limits](uncertainties.md) include packed stream
boundaries, baseball rule names and call variants. No new structural question.

Checked all code unit labels, source coverage and prior data notes. Added
243 helper explanations including variation selection, bank restoration
and envelope timing. Clarified the priority rotation through ActorOrder-1,
renamed branch destinations and used named constants for button masks and
67 further state comparisons. The historical line positions remain stable.
All reviewed unit lengths partition their parent intervals.

The fresh baseline, first symbolic build and final [verification](verification.json)
matched input SHA256 24da54ee5c158a1db0ae2d36901bebc6203f00be4079b4a270115664d9b9a758.
Source SHA256 877e293edc7c6de2fd3e1e93d00f16afc92c42e3174c7eacab95913db71ceb7c.
Refreshed the [reading copy](reading-after.asm) after verification.
[Toolkit report](../analysis/toolkit-issues.md) retains one confirmed input
mismatch, no blocker or new findings. Free space 21 GiB, scratch 76 KiB.
