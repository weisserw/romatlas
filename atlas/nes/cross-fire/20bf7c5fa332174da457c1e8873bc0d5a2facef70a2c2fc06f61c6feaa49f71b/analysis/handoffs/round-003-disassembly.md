# Round 3 disassembly handoff

Input: pass-002 (analysis/state.json via map.load, existing classifications preserved; baseline not recreated).
Output checkpoint: **pass-003** (maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json).
The pass is complete. The ROM is still incomplete because 1 byte remains unknown.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

## Per-bank counts (classified / unknown)
| Segment | Classified | Unknown |
|---|---|---|
| iNES header | 16 | 0 |
| PRG banks 0, 1, 3-15 | 8192 each | 0 |
| PRG bank 2 | 8191 | 1 ($8E6E, physical 20094) |
| CHR | 131072 | 0 |

Kinds: Code 43991, Data 87096, Image 131072. These are unchanged from pass-002.

## Provenance changes (0 B classification change)
- **L-RD2-001, verified.** `analysis/tools/r3_promote_observed.py` was run as a dry run first. It matched
  `analysis/redirect/r2-a/promote-dry.txt` exactly: the same 72 region ids, 3562 B.
  - Each region's CPU view matches a recorded fetch address, with 0 context mismatches.
  - All 72 were promoted from Static to Observed.
  - For every one of them, at least one instruction start was fetched only in artificial-state scenarios. Their evidence
    text says this explicitly and adds that natural reachability is not established.
- **Partially fetched regions.** 51 Static regions are partially fetched (50 from r2a, 1 more after S25). They stay
  Static and were not split. Their missing starts are untaken paths inside one routine, so there are no exact new
  boundaries to split at. The list is in analysis/scratch/r3-promote-dry.txt.
- **New scenario S25.** The new tag r3_round3clear promoted 2 more regions (25 B, artificial):
  - bank 2, physical 20293, 22 B
  - bank 0, physical 440, 3 B
- **Total:** 74 regions / 3587 B moved from Static to Observed. Observed regions went from 612 to 686; Observed code
  bytes went from 23508 to 27095.

## Gameplay
- **S25, round-3 clear (artificial).** Script: analysis/redirect/r3/r3clear.py.
  - The map-end exit is gated by AtRightScreenEdge ($9633): the player is blocked at X>=$F8 while ProgressFlags
    ($05CB) is 0.
  - Boss A's BossState_Controller_End stores $05CB=1.
  - With that store emulated and a column jump to 228, the player walks off, RoundClearTask and the helicopter scene
    run, and the ROUND 4 COLOMBIA intro appears.
  - Snapshot: analysis/snapshots/r3_round3clear_artificial.snap.json.
- **Still open (L-R2-002).** Natural progression by play is still open: the round-3 deaths and the round-4 train gaps.
  I did not retry them because the artificial routes already cover these transitions.

## Leads
- L-RD2-001: verified and consumed.
- L-RD2-002: left ready for commentary round 3. Commentary should also mention the ProgressFlags exit gate.
- L-R2-001: $8E6E still has no fetch, including the new trace. It is kept unknown as the accepted residual.
- L-R2-002: updated with the S25 result.

## Verification
- map.validate OK.
- maps/current.json exported and identical to pass-003.
- `run.py checkpoint pass-003`: byte_identical=true, map sha256 236e9f856c8d...9fba.
- input/game.nes sha256 unchanged.

## Toolkit
No new toolkit issues. TK-001..TK-004 are unchanged (analysis/toolkit-issues.md).

One operational note: a traced run of about 2700 frames exceeded the 900 s client timeout, and the orphaned server had to
be killed. Shorter traced runs (about 1560 frames) completed fine. I treat this as a workflow budget matter, not a toolkit
bug.

## Next
Commentary round 3 (L-RD2-002), then final audit. The 1 B residual at $8E6E is terminal unless new fetch or consumer
evidence appears.
