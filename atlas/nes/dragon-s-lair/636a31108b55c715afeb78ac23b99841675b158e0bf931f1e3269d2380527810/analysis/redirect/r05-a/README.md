# Redirect attempt r05-a (round 5)

Input checkpoint: commentary-006 (map = pass-005, sha256 efe730a6..., identical to maps/current.json and analysis/state.json);
100.00% classified, 0 unknown. Research only; ROM, map, state, source, commentary and toolkit unchanged (hashes re-checked
at the end). r01-a..r04-a untouched.

| Artifact | Purpose | Result |
|---|---|---|
| l5_scan_model.py / .out | static model of SeekMapRecords / FindHitFromMapPtr / FindHitRecord on MapRecordsL5 | index >= 18 once X > 624, so the 32-record scan reaches $A245; $A245 record (type $FF, X $81FF) never overlaps; scan ends at the misaligned type 0 at $A27D or the count |
| scripts/rw_l5.py, rw_l5s2.json | read watch $A23E-$A24D, L5 sub-2 god route | 0 reads: god mode ($070C=1) skips DirkCollide; MapRecordPtr stuck at $A150 |
| rw_l5boss.json | same watch, r02-a boss-room snapshot with collision active ($070C=0), 30 blocks | 1271 reads; $A245-$A24B 97x, $A24C 96x, $A24D 56x; bank ctx [10,11,14,15] |
| scripts/attr_l5.py, attr_l5boss.json | PC attribution (Instruction+Read, 6 frames) | PCs 7:$C06C, $C081-$C09A (FindHitRecord) |
| consistency_sample.py/.out, consistency_sample2.py/.out, consistency_sample3.py/.out | map evidence vs commentary-006 source | 1059/1059 headers agree; 0 missing labels; 10 labeled generic regions keep "Meaning/consumer not established"; 15 table regions keep "Specific record layout not established" although the source documents them (3451 hit is a false positive) |
| scripts/two_player.py, two_player*.json, frames/2p_*.png | natural 2-player route | SELECT toggles TwoPlayerGame (cursor starts on PLAYERS); death swaps players; natural fetches in Static regions 2786/2842/2844/2846 (try1/try2: DOWN first = music toggle, 2842/2844) |
| scripts/hub_exit.py, hub_right.json, hub_left.json | artificial level-6 hub exit attempt | Dirk confined to X 50..169; HubExit not reached; artificial fetches in 2564/2873/2880 |
| leads.before.json, scenarios.before.json | record snapshots before update | |

Disk: scratch streams deleted by the scripts; directory about 0.3 MB.
