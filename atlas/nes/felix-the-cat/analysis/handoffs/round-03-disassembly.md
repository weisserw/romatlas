# Round 3: disassembly handoff

Input: checkpoint pass-002 plus the ready redirect leads L022-L029 from
analysis/handoffs/round-02-redirect.md (evidence in analysis/redirect/r02-a/).

## Checkpoint
- pass-003: maps/pass-003.json (= maps/current.json), generated/pass-003,
  analysis/pass-003-verification.json: ok true, **byte_identical true**,
  map_sha256 e48bf3fe7937d68e520ad73e83c1486763284d8cbd745de983f28242e9a50500.
- State: analysis/state.json (1401 regions). The input ROM is unchanged (sha256 verified by
  run.py). The server was started for this pass and has been stopped.

## Classification
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
No byte changed code/data status. The per-bank table is in analysis/progress.md (Round 3).

## Lead outcomes
| Lead | Outcome | Map change |
|---|---|---|
| L022 | verified | 0x106C0 (32): label StatusBarTemplate, boss-arena tally/sprite template copied to $6F00 by RoundStartMode ($F563 loop); the palette claim was removed |
| L023 | verified | 0x7A6F evidence: RLE source of template $E8CC (StoryScene $E742). 0x7792 evidence: $B780-$B781 shared with CardWorldText |
| L024 | verified | 0x2010 split into 0x2010 (1, pattern 9 terminator) and 0x2011 (21, NoiseDrumPattern12). Bank 0 $9F96 evidence names patterns 5-11 |
| L025 | verified | 0x7207 split into TextFadeStepTable (32) and TextFadeColour1/2/3 (5 each) |
| L026 | verified | 0x8241, 0xC010, 0x1A8FC: unreferenced blank level column definitions, conf 0.85 |
| L027 | verified | 7 lone RTS keep Code 0.6. Evidence rewritten with checked constraints and residual doubt |
| L028 | deferred | commentary only (LevelHeaderTable +30/+31 padding, world-1 boss state) |
| L029 | verified | evidence note on 11 Static code regions (323 artificial boss-arena fetches). Provenance stays Static |

All lead claims were re-checked against the ROM bytes (traces/round-03/verify_leads.json).
Tools and logs are in traces/round-03/.

## Gameplay
There was no new run. scenarios.json is current: the boss arena (S005) was reached
artificially and the ending (S006) was visited. No lead needed fresh runtime evidence.

## For commentary or redirect
- Commentary refresh: the new map labels (StatusBarTemplate, NoiseDrumPattern12,
  TextFadeStepTable, TextFadeColour1-3) match the existing commentary names. Update the
  stale "16-byte palette" text at $86B0. Apply L028. Update the $80 lead-in and lone-RTS
  wording.
- Still open: boss defeat/tally (needs the Felix hit contract), natural reachability of
  Static code, SFX role runtime checks, and L009 semantics.

## Status
**Incomplete** for completion gates. There are 0 unknown bytes, but the commentary refresh
for the changed roles, final acceptance and the editorial audit are still pending.
Toolkit: no new issues (TK-001..TK-003 unchanged, analysis/toolkit-issues.md).
