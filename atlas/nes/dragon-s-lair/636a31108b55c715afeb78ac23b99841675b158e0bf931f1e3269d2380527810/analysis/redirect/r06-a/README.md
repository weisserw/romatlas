# Redirect r06-a (round 6) — record-format vs region-bound consistency check

Input: commentary-007 (map pass-006, sha256 cc21b124...), 100.00% classified, 0 unknown. Research records only;
ROM, map, state, source, commentary and toolkit untouched. All scripts are read-only static ROM/map/source reads
(no emulator run). Earlier attempts r01-a..r05-a unchanged; r05-a rejection review reused.

| File | Question | Result |
|---|---|---|
| graph_bounds_check.py/.out | Do the round-6 documented formats (9-byte checkpoint records, single-$FF anim lists, CHR block lists) agree with map bounds? | Yes. Checkpoints L1/L2/L3/L5 = 3/3/4/2 records + $FFFF, ending $FF3C = last byte of region 3038; LoadLevel_FindCheckpoint stride 1+8=9, back-off 10 = previous record. ChrBlockListL0-L7 = 7 x [01, blk, FF] $FF4D-$FF61. 57-root state walk (260 states/157 lists, single $FF): 6685 walked bytes all in Data regions inside $A3C9-$BE92; 173 unreached; 14 region starts inside the graph are all Data. |
| state_walk_r01_rerun.out | Did the r01-a walk (source of L-023 windows) consume a "pointer after $FF"? | No: it marks one $FF byte only; the map wording "$FF + pointer terminators" (regions 3123-3127) is just stale text. Window coverage unchanged. |
| window_owners.py/.out | Are the 0.7-confidence windows still ownerless? | $B962-$B981 (region 3129): NO — fully covered by lists ActorAnim_B95E/$B971 (+$B925/$B938/$B94B) used by level-2 states rooted at SpawnRandomEnemy_10_13 operands ($B093,$B103,$B149,$B1AB,$B237,$B2DF,$B325). $B7C2-$B7E1 (3128): not reached by the 57-root walk. |
| b07b_states.py/.out | Owner for $B781-$B7F3? | Two state records inside the ActorState_B075 18-byte block: $B07B [anim $B781, next $B07B, 0,0] and $B081 [anim $B7BA, next $B07B, 0,0]. List $B781 = 38 steps ending with the $FF at $B7F3 (ActorAnim_B7F4 follows); $B7BA = later entry. No reference to $B07B/$B081 except self/next fields (bank-4/5 word hits are jsr-operand/map-record coincidences). Structure owner found; natural use unknown. |
| unreached_runs.py/.out, b35d_refs.py/.out | What else is unreached? | With $B07B/$B081 added: 46 B — states $B35D/$B36B/$B379 (chain into $B41B, no root; bank-6 word hits $9B27/$9D0D are in generic data) and $B625-$B628 (step + $FF, list tail). All already Data in 2550. |

Consequence: no boundary or kind change. Map-evidence/confidence and source-note corrections only -> L-037.
