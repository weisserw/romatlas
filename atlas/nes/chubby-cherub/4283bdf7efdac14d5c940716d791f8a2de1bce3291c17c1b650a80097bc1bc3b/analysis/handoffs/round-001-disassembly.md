# Round 1 — disassembly handoff

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

## Scope
Resumed the interrupted round-1 disassembly pass (no new baseline). The live serve session
(scratch/rpcd.py socket) held a newer map than analysis/state.json (360 vs 352 regions: the
$AFE3-$B0C6 code/table refinement from scratch/ann_afe3.py); it was reviewed, validated and saved.
Reviewed large data regions and static-only fragments, ran one more bounded gameplay campaign
(scratch/campaign4.py), filled scenarios/gameplay/leads/investigation records.

## Checkpoint
- pass-001: [maps/pass-001.json](../../maps/pass-001.json), map sha256
  cb1f7eef73c98449e2a5b0851115d9ca6bac8cd537e3241aa6806bc43c3e53dc; generated/pass-001.
- Internal store [analysis/state.json](../state.json) = exported [maps/current.json](../../maps/current.json).

## Verification
- map.validate ok; `run.py checkpoint pass-001` validated, generated and verified:
  [analysis/pass-001-verification.json](../pass-001-verification.json) ok=true, byte_identical=true.

## Counts (internal store, 360 regions)
Code 15837 (Observed 9687 / Static 6150), Data 16164, Padding 783, Image 8192, Unknown 0.
Per-bank table in [analysis/progress.md](../progress.md). Execution coverage is separate
(9687 observed code bytes; 7974 unique traced instructions, 0 dropped).

## Findings
- Data review: $FCEB-$FFF9 verified uniform $FF; $DBEB-$FCEA 33 screen pages via pointer table $BB79;
  $B8BD-$C818, $A1C7-$A63C, $CA07-$CF08, $AF2F-$AFE2 visibly non-code (tile groups, 4-byte records,
  pointer lists, palettes) with no conflicting code evidence. Details in [investigation.md](../investigation.md).
- Static fragments $982A, $9899, $C9B9, $CF1D and the $AFE3 group re-checked; kept as Static code.
- Gameplay ([scenarios.json](../scenarios.json), [gameplay.md](../gameplay.md)): title, 1P/2P, stages
  1-8, 10-11 and wrap, both bonus stages, death, time-out, game over visited (mostly via RAM
  shortcuts $0050/$004F/$02FF). Campaign 4 added only 14 instructions -> gameplay gains exhausted.
  $833A-$8341 upgraded to Observed (artificial time-out only).
- No ending observed: stage index wraps 11 -> 0 (L-006).

## Unresolved questions
- Callers of $AFE3 group and static fragments (L-001, L-002); 6150 static-only code bytes unexecuted.
- Constant-flag branch assumption in scratch/closure.py: small data gaps after never-fallthrough
  branches should be audited (L-005).
- Internal layouts of $B8BD-$C818 and $A1C7-$A63C (L-003, L-004) — semantics only.

## Deferred work
- SC-09 (pause, long unpatched play, attract idle) deferred: wall-clock bound hit, low yield.
- Commentary: labels/explanations for all code; data semantics.

## Leads produced
L-001, L-002, L-003, L-004, L-005, L-006 ([analysis/leads.json](../leads.json)). None consumed (none existed).

## Toolkit
TK-001 (confirmed bug, emulator.input needs `buttons` array; non-blocking) in
[analysis/toolkit-issues.md](../toolkit-issues.md). No new toolkit issues found this pass.

## Artifacts / scratch
Kept: scratch/{closure.py,build.py,build_data.py,ann_afe3.py,campaign*.py,campaign*.log,cov1.json,cov4.json,
edges1.json,ins.json,s1start.snap,*.png}. Pruned duplicates edges2/edges3/cov2/cov3.
The serve daemon (scratch/rpcd.py, /tmp/ra4283.sock) is still running; named snapshots are session-local.

## Status
Disassembly pass complete. ROM not declared complete: commentary/editorial gates pending and
leads L-001..L-006 open for commentary/redirect.
