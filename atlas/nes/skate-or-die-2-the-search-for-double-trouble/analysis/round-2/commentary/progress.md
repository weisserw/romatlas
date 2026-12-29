# Round two

Prepared and verified pass-002 after preserving [round one](../analysis/round-1/commentary/). Pending transfer and verification across [0,393232). Review the [14 changes](../analysis/d2/review.txt), five remaining gaps and RAM call sites.

## Completed pass-002

[Comparison and transfer](../analysis/c2/carry.py) matched generated assembly differences exactly to [14 intervals](../analysis/d2/plan.json), checked backing bytes and retained 1,152 regions with identical physical bounds, kind and evidence. Updated references across the inventory and inspected all symbol definitions and direct numeric memory operands for gaps. Revised the adventure call stub names, return locations, NMI vectors, shared response targets and pair comparison branches. Added the delay and reaction exits in both relevant physical layouts. Resolved an initial title label collision with AwaitPlaybackRequest, verified, then [refined the gap notes](../analysis/c2/refine.py). The scripts record one-time edits.

All 1,167 regions and 1,688 unit fragments reviewed across [0,393232). No readability backlog. Five bytes remain structurally unknown, see [questions](uncertainties.md). Fresh [verification](verification.json) byte-identical and [reading copy](reading-after.asm) refreshed. Both frozen files still match current map and state. Editorial audit pending.
