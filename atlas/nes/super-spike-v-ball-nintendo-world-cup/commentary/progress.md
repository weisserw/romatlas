# Commentary handoff for pass-002

Both map and state changed from 6598f854… to e53ba26b…. The complete
[round 1 directory](../analysis/round-1/commentary/progress.md) was set
aside before preparation. Preserved its reviewed annotations by physical
range, checking kind, length, evidence and execution views against the
new scaffold. Reconciled the one split observed region and its overlapping
entry separately. The [review](review.json) covers all 524,304 bytes in
1,997 entries and 3,149 units including the interior TAY. All locations
are relative to source/. Reviewed 1,655 code, 335 data, five text and two
image regions. No unclassified bytes or deferred readability ranges.

The [assembly](source/game.asm) and [symbols](source/symbols.inc) distinguish
the two games, paired windows, shared services and local scratch aliases.
Rechecked the complete inventory for unnamed lookups, carry and zero tests,
branch joins, duplicate labels, stale references and long unexplained paths.
Added local explanations of the added algorithms and pointed indexed data
back to readers. Rechecked older display queues, camera, marker drawing,
sound parsing, movement and interrupt services. Reviewed cases of large
source spans caused by region wrappers or unrolled writes separately.
The [limits](uncertainties.md) remain relevant for porting.

## Representative paths

Locations in [source](source/game.asm) and [reading copy](reading-after.asm), respectively.

* VDispatchPriorPlan 3218 / 5527. Compare the guard with the sixteen words
  and follow the reach and partner gates through the plan substitutions.
* VPlanBallFlight 16107 / 18416. Trace the axis selection, alternate entry
  at VAddFlightBias, signed rates, endpoint adjustment at 16261 / 18570
  and curved launch correction at 16418 / 18727.
* VCheckPoseOverlap 16863 / 19172. Follow the two extents, stack exchange,
  comparison and conditional response. VSelectBallTarget 17237 / 19546
  leads through packed choices to the bounded draw at 17763 / 20072.
* SDispatchGoalClass 28972 / 31281. Follow both indices and the five
  shared rows back to the packed crossing state. SPasswordMenu 35628 /
  37937 checks three bytes per four-byte stride.
* SBeginPlayerMotion 44745 / 47054 and SLoadMotionVector 44992 / 47301.
  Follow subtype, four-byte motion rows, facing, countdown and successor.
  SDirectionDifferences 47728 / 50037 restores mode carry at 47777 /
  50086. SPlanFlight 48189 / 50498 applies the state-dependent time bias.
* SDrainTransferRing 50463 / 52772. Both header and size failures reach
  SInvalidTransferGuard 50513 / 52822. BCC selects its TAY alias and the
  paths share the budget test and unrolled transfer. SSelectorPayload
  56673 / 58982 explains the ROM-to-RAM copy and signature boundary.

[Verification](pass-002-verify.json) rebuilt the source byte-identically,
SHA-256 dbd8f793bd841cf967d499f80fd042b7abd40f7a6567db479ff081ccb984af4c.
Refreshed and inspected the reading copy. No new lead or toolkit change.
Final editorial audit remains pending for acceptance after redirect.
The compose and indexing helpers are specific to these frozen inputs.
Preserve the authoritative source and avoid replay over later edits.
Handoff free space 20 GiB, scratch 228 KiB.

## Final editorial acceptance • pass-002

The [round 2 redirect](../analysis/redirect/r2-edges/notes.md) retained
the same physical claims. The [pre-edit snapshot](../analysis/round-2/pre-editorial/)
preserves the source and reading copy used for the handoff above.
[Editorial findings](editorial-audit.md) cover 84 name changes, 23 local
aliases, the divider entry and the corrected composite tests and heading
arithmetic. Existing representative line references remain valid.

The official [commentary audit](audit.json) passed for 1,997 regions
and 3,149 reviewed units. Fresh rebuild byte-identical, SHA-256
dbd8f793bd841cf967d499f80fd042b7abd40f7a6567db479ff081ccb984af4c.
Checked the refreshed reading copy against the source at the clock,
heading, scroll, flight, byte divider and shared guard. No pending
editorial work. The earlier compose helpers and stamps belong to the
pre-edit source. Preserve the audited copy. Free 20 GiB, scratch 228 KiB.
