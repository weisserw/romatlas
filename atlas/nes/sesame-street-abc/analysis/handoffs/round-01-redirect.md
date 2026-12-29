# Round 1 redirect handoff

- Input: maps/pass-001.json and handoffs/round-01-commentary.md. ROM, map, state and commentary source are unchanged.
- Result: nothing new can be classified. One classified byte is proposed back to unknown.
- Exact unknowns: file 25491 ($E383) now; also file 12787 ($B1E3) if L-007 is accepted.

## Ready batch for disassembly
Edits are listed by region id in ../redirect/round-01/map-proposals.json. Banks are [0,1,2,3].
1. L-007: region 399, $B1E3, code at 0.8 to unknown. Reasoning: ../redirect/round-01/review.md. The coordinator should inspect this first.
2. L-004: stronger evidence text for $B078-$B079, $B3CC-$B3D1 and $E110-$E111. They stay data.
3. L-002: label and evidence corrections. No byte ranges change.

After the edits: validate, save a new checkpoint, rebuild byte-identically, and compare with pass-001 so that only the listed fields differ. Commentary then only needs the label of $B1E3 and its comment.

## Closed or blocked
- L-001 blocked: $E383 has no support beyond its value. It needs a reference, a sibling build or another structural constraint.
- L-003 verified in play; gameplay.md corrected.
- L-005 verified: both overruns happen without RAM edits and do no visible harm.
- L-006 verified: 5 of 24 sampled boards would fail a start-row test. That the original meant the start row is an inference.
- The eleven routines without a caller stay code (../redirect/round-01/callerless.txt).

## Gameplay
- Done: upper-case and lower-case rounds, pieces 1-14 in one machine, characters 15-18, ninth duck costume, five-miss hint in upper case.
- Artificial: only the hand contents ($0780-$0787) in pieces.py. All other new runs used buttons only.
- No ending or credits screen after play was found in the code.

## Limits
- Read traces are short windows, because tracing runs at about 2.4 frames per second.
- The piece-placement routine of ../tools/scenarios.py solved one board per level when called from splash_auto.py. The file's own main program was not rerun.
- The scripts in ../redirect/round-01 need a scratch/ directory, which lib.py creates.
- Toolkit: TK-003 added.
