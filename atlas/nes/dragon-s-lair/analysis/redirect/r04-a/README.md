# Redirect attempt r04-a (round 4)

Input checkpoint: commentary-005 (map = pass-004, sha256 365dc240..., identical); 100.00% classified, 0 unknown.
Unknown complement: empty. Research only; no map/state/source/ROM/toolkit changes. r01-a..r03-a untouched.
Toolkit note appended: analysis/toolkit-issues.md TK-006 (dummy page-cross reads not marked).

| Artifact | Purpose | Result |
|---|---|---|
| b6_static_scan.py / b6_static_scan_raw.out | operand / immediate-pair / raw-word scan for $825F-$840F | no bank-6/fixed operand; raw words in bank 4 Lvl1StripFrames (26) and bank 5 item records (A2E3-A51C) |
| item_walk.py / item_walk.out | walk of the 9-byte item records (ItemRecPtrLo/Hi) | reveal (+3/+4) and collect (+5/+6) tile-quad pointers cover 292 of the 433 bytes; per-level slot tables |
| strip_walk.py / strip_walk.out | Lvl1StripFrames (26 recs, scripts $92E2/$9307) -> bank-6 rows | $82B5-$82C4 and $82CB-$82D8 (30 B) read by Level1ColumnUpdate/2 |
| scripts/read_watch.py, rw_*.json, run_*.out, batch_*.out | bounded ROM Read watches (stream, range filter) | L1 (artificial): exactly the 30 strip bytes, bank 6; nat: $8400-$840F = dummy reads; b5 nat: $887A/$887B read |
| scripts/attrib.py, attrib_nat8400*.json, scripts/probe_desc.py | PC attribution of the natural $8400 hits | CopyXToPpu from Level0AttrRows $84E4 with y>=$1C: page-cross dummy reads, not a consumer |
| hit28_rewalk.py / .out | corrected class-$28 spot list alignment | entries are [VRAM, X limit] from base-2 (PairFound subtracts 4): $887A-$8885 (3), $8888-$898B (65) |
| run_batch.sh | batch driver (stopped after the nat route; attract/L0/L5-L7 cut as low value + slow tracing) | |
| leads.before.json, scenarios.before.json | record snapshots before update | |

Routes: nat = snap_options -> START 4f -> release, input cycle (natural, no RAM edits, 120 blocks x 10 frames);
L<n> = r03-a god_run recipe ($0681=[n,0,0], pc=$D581, 180 frames, $070C=1 + RIGHT every 10 frames), 60 blocks.
L2/L3 60-block routes stayed at CameraX 0 (no item reached): no reads, not a counterexample.
