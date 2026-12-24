# Round 2 redirect complete

Input pass-002 a701af49f382b035cd5f694afcb404a3b0d3c2e9b4a0ff3414e2009c3359ebce,
verified commentary/source/game.asm 1cfe3dfdb4ead96fb70ace795f555e4b52199c82af83b8785befc1b44ed91b12.
[Plan](plan.md), [check](check.py) run from workspace root with python3,
[results](results.txt). All 289 physical source intervals match internal state
from header through CHR. Exact residual [] with 32,916 code and 229,244 other.
No ready leads, zero proposed or accepted changes in this redirect.

R1-C1 and R1-PRESET verified in [pass 2](../../pass2.md). At source 7538
the nonzero branch bypasses [33474,33479) in [4,5,14,15]. Independent
GroupMembers group 2 matches all four positions, group 5 the utility pair.
Lines 14234 onward put nine separately framed lists between auction and
PreparedGames in [12,13,14,15]. No change to the [prior analysis](../r1-flow/handoff.md)
of biased reads, sample ends, repeated startup windows and edges. No bare
numeric absolute JSR/JMP or obvious generated address labels found in source.

## Editorial correction for final review

[Uncertainties](../../../commentary/uncertainties.md) raises potential sharing
of handler words with holding scores. In [*,*,14,15] at [127913,128021),
the 25 words at $F399 end before $F3CB. Source 20785–20949 iterates
groups 1–10 and takes at most one owner per nonzero slot among four.
GroupSizes and PropertyGroups agree with every GroupMembers row.
Each nonzero nibble n selects $F3C6 + ((4*g) OR n). Only group 2 can
have four owners' slots for one player. The earliest possible read is
$F3CB and the last $F3F0. Only the biased operand overlaps the words.
Mortgage penalties use $F3F3 + g, hence $F3F4–FD. Acceptance thresholds
use $F3FD + strategy so index 0 shares group 10's penalty address.
Reset initializes 7 down to 0, saved choices initially masked to 3,
portrait acceptance requires less than 8, reassignment copies the saved
choice (2987,12186,13850,19363,21115). Thus the last threshold is $F404
immediately before ScoreTrade. Address overlap alone does not prove both
accesses occur during play. Existing Data covers these mixed parameters.
No exact role inferred for unselected gaps.

Reviewed [scenarios](../../scenarios.json) including timer result and purchase.
No unvisited stage or boss evident. No new execution needed for these static
checks. Pose identities, clip usage, phrase lengths and strategy units do
not supply conflicting entry or boundary evidence. No credible structural
test left pending. Final editorial and verification remain. Disk 22 GiB free,
scratch 360 KiB before and after. NES-01 remains unblocked, no new findings.
