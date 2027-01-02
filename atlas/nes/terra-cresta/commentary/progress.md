# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 · pass-002 readability handoff

The prepared baseline status above is superseded. Both new structural files match pass-002. The entire previous phase is [preserved](../analysis/round-1/commentary/progress.md). [Range comparison](../analysis/r2/commentary.py) checked source identity, execution views, kinds, offsets, lengths and dependencies before carrying review. All 240 regions and 742 unit records have source locations, including all 11,814 instructions. There are no deferred source ranges. Editorial acceptance is pending.

[Source](source/game.asm) lines 25–75 and 154–320 now expose seven alternate pieces, twenty envelopes and twelve main pieces with relative word directories. [Reading copy](reading-after.asm) lines 634–688 include the last alternate command at physical 3370. Lines 763–910 show envelope storage and the three-byte main song headers. StartMusic and SetEnvelope at 16512 and 16569 resolve the relative words. The two sample loops at 16618 and 16645 explain the shared terminal read and effect reservation. Event parsing at 16701–16835 consumes duration before pitches and command. Independent widths and terminal positions matched [pass-002 measurements](../analysis/r2/results.txt).

Reviewed the phoenix countdown and activation at reading lines 10672 and 14631, player swap at 14355 and withdrawal at 17527 using [redirect evidence](../analysis/redirect/r1-review/handoff.md). Carried the established page-six curve and formation handlers and fixed actor queue with unchanged dependencies. No new structural question. See [limitations](uncertainties.md).

[Final rebuild](verification.json) is byte-identical to 561c95700d57d0ca5d5e4fb6b12946d1cec08196d41144dd15c7b4b652442997. Refreshed and inspected the reading copy. The round-specific migration script records this pass only.

## Final acceptance

The [editorial review](editorial-audit.md) qualified the last envelope read and synchronized both review summaries. [Audit](audit.json) passed on all 240 regions and 742 units, refreshed the reading copy and confirmed byte identity. This supersedes the pending status above.
