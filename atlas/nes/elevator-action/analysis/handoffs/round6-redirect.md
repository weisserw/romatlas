# Round 6 redirect handoff (attempt r6-a1)

- Input checkpoint: round6-commentary-001 (map = round6-pass-001; maps/current.json = analysis/state.json sha256 7ffe375d...8016;
  game.asm 3c10c084...). Only research and lead records changed. ROM, map, state, source and binary are unchanged. No runtime was used.
- Classification is 100.00% (40976/40976, 0 unknown). Code 19329 (Observed 18359 / Static 970 in 143 regions), Data 13583, Image 8064.
  Proposed bytes: 0. Accepted bytes: 0.
- Attempt dir: analysis/redirect/r6-a1/ (attempt.json B1-B5, tools/{wordtables,metacover,labeldiff,interior,ptrtables}.py with .out
  files, leads-before.json). scratch/ is empty. Disk has 27 GB free.

## What changed since the round-5 review
Only R7-L1 (the exact $F394-$F4DA structure) and R7-L2 (its commentary) were applied. The round-6 codescan found no new consumer for any
generic block. No premise of the round-5 rejection review changed.

## New work (all static)
- **B1. The R7-L1 lesson, applied systematically.** Every Data region whose words are all >= $8000 was decoded over its whole mapped
  extent, labelled tables included.
  - All real pointer tables point only into their documented pools. None points into a generic block, straddles a region boundary,
    or reads past its pool end.
  - So no missed pointer-chain structure remains.
- **B2. Pool tails.**
  - MetaspriteOffsetLists: four of its unreached runs start exactly at the targets of the unused indexes 5/7/10/13. These are the
    lists for those indexes.
  - MetaspriteAttrLists: its pointers use an 8-byte pitch for idx 0-10 and a 16-byte pitch for idx 11-24 (idx 16 is the exception).
    Under that pitch, slot 24 ends at $973D, which is DrawTileString-1. Data_973A (02 02 02 02) is therefore consistent with the unread
    tail of slot 24. This is a note-level refinement only; Data_973A stays generic Data. The pitch is a packing convention (idx 16
    breaks it) and no read reaches these bytes.
- **B3. Data_A281.** Its two words are $A3E3 and $973E:
  - $A3E3 is ChrPayloadCopy, the target of the JMP just before the block.
  - $973E is DrawTileString, the only routine the CHR payload calls.
  - No consumer exists, so this goes into a note only.
- **B4. Spawn-X vs door list.**
  - $20/$68/$90 are document-door Xs (DoorLists): $20 on floor 15, $68 on floors 13 and 22, and $90 on floors 13, 18 and 22. Those
    floors use the spawn records that contain these Xs. This assumes DoorFloor uses the same floor numbering as ObjFloor, which
    SpawnEnemy's document-door check implies.
    So these are real doors that SnapToDoorX's shared floors 1-23 list leaves out: enemies can leave through them but cannot re-enter.
  - $D8 (floors 16/17) is not a door X in any layout and remains unresolved.
  - I stopped the tile-geometry check because it needs the ObjFloor<->FloorProgress mapping and a pixel offset. The result is
    commentary-only, so a RAM-patched run was not justified.
- **B5. Label consistency.** 90 PRG regions have a map label that differs from the commentary label (labeldiff.out).

## Leads
- R8-L1 (ready, low, editorial): notes for B2, B3 and B4.
- R8-L2 (ready, medium, editorial): reconcile map labels with commentary labels.
- Neither changes structure or bytes. They are for the final editorial audit, not a disassembly cycle.

## Rejection review (round-5 review reused; each premise re-checked)
| Residual | Re-checked in r6-a1 | Result |
|---|---|---|
| Static code 970 B / 143 regions (provenance only) | Is there a new caller or a new data reference into any Static code region? B1 found no pointer-table target in them, apart from exact entries already known. | Unchanged. The structure is already accepted. Only Observed provenance is missing, and each stub is a separate rare condition (round5-redirect.md). |
| EnemyActionTable end 80/81 | Is there a new index bound? None: BuildingNum is still uncapped. | Unchanged. The bytes are Data either way. |
| $D270 (6) | Does B1 show any table pointing into it? No. The words $2000/$20C0 continue FloorVramTable's $C0 progression backwards, but the consumers only add floor*2 to $D276. | Unchanged, generic. |
| $E676, $F2EC, $F34A, $F378 | Does B1 show any word pointer into them? No (only coincidental byte pairs, as in round 5 A3). | Unchanged, generic. A plausible unused-variant role is noted. |
| $A281 (4) | B3 adds a combined observation with no consumer. | Generic. The note is improved via R8-L1. |
| $973A (4) | B2 adds a consistency constraint from the 16-byte pitch and the code start. | Generic. A map extension is defensible but unnecessary, so it is a note via R8-L1. |
| $C55B (14) | Still beyond the LayoutVariant&7 domain, and no pointer reaches it (B1). | Unchanged, generic. |
| $F4BF (28 $FF) | B1 found no pointer into it. | Unchanged, generic. |
| CHR routine $1670-$16EF | TI-004 is still open in the configured binary. | Blocked by the toolkit. Its semantics are commented. |
| Ending | No new writer evidence. | No ending exists (round5-redirect.md). |

## Recommendation
This is a terminal incomplete workflow for structure research. No disassembly/commentary cycle is warranted, and nothing remains unknown.
Proceed to the final editorial acceptance and audit, consuming R8-L1 and R8-L2. Scenarios are unchanged. There are no new toolkit issues
(TI-001..TI-007 unchanged).

## Known editorial issues for the acceptance audit
1. Map and commentary labels diverge in 90 regions (R8-L2). One is a semantic conflict: at $F2B6 the map says EnemyInCarAnimRight and
   the source says EnemyDuckShootAnimRight. There are also stale names: PtrTable_8628 vs MetaspriteTable, DispatchF953* vs
   SoundCommandTable/SndCmd*, and EnemyDoorXTable vs EnemySpawnXPtrs.
2. Notes from R8-L1: the MetaspriteOffsetLists unused-index runs, the Data_973A slot-24 tail, the Data_A281 word pair, and the
   spawn-X/document-door cross-check, which also updates commentary/uncertainties.md ~131.
3. The review.json editorial_audit is still pending.
4. The adjacency-only ends of BuildingRowIndex and BuildingAttrRows are already stated in the commentary and need no change.
