# Round 6 — redirect handoff (attempt r06-a)

Status: **done.** One low-priority ready lead, L-037 (annotation/editorial only). No boundary, kind or
classification change. The ROM is not declared complete; the final editorial audit and verification remain.

## Input and identity
- Input: commentary-007 (map pass-006, sha256 cc21b124...), 100.00% classified (131088/131088), 0 unknown.
  The unknown complement is empty.
- Changed research/lead records only: analysis/redirect/r06-a/ (README.md, scripts, outputs, leads.before.json),
  leads.json, investigation.md, progress.md. ROM, map, state.json, source, commentary and toolkit untouched
  (current.json = pass-006 = state.json = cc21b124...; game.nes 636a3110...). No new toolkit issue.
- Method: static, read-only ROM/map/source scripts (no emulator run). The r05-a experiments were not repeated.

## Findings (bounded check of round-6 documented formats vs map bounds)
1. **Checkpoint records (9 bytes): consistent** (graph_bounds_check.out).
   - The code advances Y by 1+8 per record and backs off by 10 to the previous record (LoadLevel_FindCheckpoint), so
     the stride is 9.
   - L1/L2/L3/L5 hold 3/3/4/2 records, each list ended by $FFFF. The lists are contiguous from $FEC9 to $FF3C.
   - The descriptor pointers are at bank 6 $821A/$8225/$8253.
   - $FF3C is exactly the last byte of region 3038, and LevelEventPtrLo (3039) starts at $FF3D.
2. **ChrBlockListL0-L7: consistent.** $FF4D-$FF61 holds 7 lists of [01, block, FF], which matches the doc. VramBlockTable
   follows at $FF62.
3. **Animation lists (single $FF): bounds consistent, map text stale.**
   - A 57-root walk using the commentary-007 model (260 states, 157 lists) covers 6685 bytes. Every one is in a Data
     region inside $A3C9-$BE92.
   - The 14 region starts inside the graph are all Data.
   - The r01-a walk that produced the L-023 windows also consumed only one $FF byte. So the evidence text in regions
     3123-3127 ("$FF + pointer terminators", "201 states/148 lists from 47 roots") is wording only. StepAnimation sets
     AnimFinished on $FF and reads no pointer.
4. **New evidence for the two 0.7-confidence windows** (in the L-023 / r03-a "reduced-confidence" set):
   - **$B962-$B981 (region 3129).**
     - This window is fully owned by lists $B925/$B938/$B94B/$B95E/$B971, used by level-2 enemy states.
     - Those states are rooted at SpawnRandomEnemy_10_13 immediates: $B093, $B103, $B149, $B1AB, $B237, $B2DF,
       $B325 (window_owners.out).
     - The region text "no walked state references it" contradicts the source's own ActorAnim_B971 label inside the
       region.
   - **$B7C2-$B7E1 (region 3128).**
     - The ActorState_B075 18-byte block contains two more state records:
       - $B07B = [anim $B781, next $B07B, 0,0]
       - $B081 = [anim $B7BA, next $B07B, 0,0]
     - List $B781 has 38 steps and ends with the $FF at $B7F3, immediately before ActorAnim_B7F4. $B7BA is a later
       entry point into the same list.
     - This explains the whole $B781-$B7F3 run (b07b_states.out).
     - No reference to $B07B or $B081 was found apart from the records' own next fields. The bank-4/5 word hits are a
       jsr operand and map-record bytes.
     - The structure owner is found, but natural use is unknown.
5. **Remaining unreached graph bytes: 46** (unreached_runs.out, b35d_refs.out).
   - $B35D/$B36B/$B379 is a state chain into $B41B with no root.
   - $B625-$B628 is a list tail (step + $FF) with no reference.
   - Both are already generic Data in 2550, so the only follow-up is a doc note.

## Ready leads (analysis/leads.json)
**L-037 (low; annotation/editorial; 0 classification bytes).**
- Disassembly:
  - Rewrite the evidence of 3123-3127 (single $FF; cite the 57-root walk).
  - Rewrite the evidence of 3129 (owner lists and roots) and raise its confidence from 0.7 to 1.0.
  - Rewrite the evidence of 3128 (unrooted owner states $B07B/$B081); the reviewer decides its confidence.
- Commentary:
  - Fix the two region notes at phys 112594 and 113010.
  - Document $B07B/$B081 and $B35D/$B36B/$B379 as unrooted states, and $B625 as an unreferenced list tail.
- Recipe: re-run the r06-a scripts (they take seconds) and keep the old text as "Previously:".
- L-023 attempt history is updated.

## Decision
**L-037 is ready. It is annotation-only, so no further research cycle is needed.**
- Preferred: the final editorial audit absorbs L-037, if annotation-only map edits are permitted there.
- Otherwise: one narrow annotation-only disassembly → commentary pass, then the final editorial audit and acceptance.
- No boundary or kind change is expected.
- No other actionable avenue was found. The next redirect should reuse the review below unless L-037 raises a new
  question.

## Rejection review update (compact; extends round-05-redirect.md, whose rows are reused on unchanged premises)
| Candidate claim / avenue | Decisive evidence | What it rules out (scope) | Strongest competing reading | Outcome |
|---|---|---|---|---|
| Round-6 record formats conflict with region bounds | graph_bounds_check.out | Bound or kind conflicts for checkpoints, CHR block lists and the state graph | none | Consistent; no proposal |
| r05 row "reduced-confidence windows — reused" for bank 6 $B7C2/$B962 | window_owners.out, b07b_states.out (**new premise**: the 57-root walk and the $B07B/$B081 records) | "Owner not found" for both windows | $B7C2: an unused animation for removed states | **Superseded**: owners found → L-037. Data classification stands. Natural use of $B07B/$B081 is unknown and no classification depends on it. |
| Other reduced-confidence windows (bank 3 $848B; bank 4 $83D7/$8F87; bank 5 $B669/$B6C9/$BFC9; bank 6 $BFE2; $FFF8) | r03-a review | as recorded | as recorded | Reused. Round 6 brought no new evidence about them. |
| Unrooted states $B35D-$B379, list tail $B625 | b35d_refs.out (only self, chain and generic-data word hits) | Static references by known forms | A spawner through an unknown indirect path | Doc note only (in L-037); already Data |
| Unreferenced Static routines, StepList_8742 loader, no-known-reader data, hub exits, $0547, level 4 | round-05-redirect.md table | as recorded | as recorded | Reused unchanged |
