# Final acceptance handoff (terminal)

Date 2026-12-09.  Phase: final editorial acceptance (commentary prompt, final-acceptance mode).  Input checkpoint
round6-commentary-001.  The workspace was not archived, published or deleted.  No disassembly or redirect research
was run, and the toolkit was not modified.

## Outcome
- **Final editorial audit: passed.**  `commentary.py audit` returned ok, with byte_identical=true, reviewed_regions
  852, reviewed_units 1009 and editorial_audit=true (commentary/audit.json).
- **Whole-ROM classification: complete under the workflow.md contract.**
  - Every physical byte (40976/40976) is in an evidence-backed map region; 0 bytes are unknown.
  - Required annotations are present: all 852 regions carry evidence, and the full commentary review is done.
  - The internal store and the portable map both validate.
  - The generated assembly (checkpoint final-001) and the commented source are byte-identical.
  - The final editorial audit is done.
- This is not a claim of full execution coverage, of a recovered original source organisation, or of full
  hardware/game compatibility.  The residual caveats are listed below.  The research loop itself ended as a
  terminal *incomplete* structure-research workflow (round-6 redirect).  That status refers to the provenance and
  meaning residuals below; no unclassified bytes remain.

## Classification and per-bank counts (analysis/state.json = maps/current.json = maps/final-001.json, sha256 41bc5424...e27e)
| Bank | Code (Observed / Static) | Data | Image | Unknown |
|---|---|---|---|---|
| iNES header | 0 | 16 | 0 | 0 |
| PRG0 $8000-$9FFF | 3493 (3357 / 136) | 4699 | 0 | 0 |
| PRG1 $A000-$BFFF | 3629 (3580 / 49) | 4563 | 0 | 0 |
| PRG2 $C000-$DFFF | 6705 (6239 / 466) | 1487 | 0 | 0 |
| PRG3 $E000-$FFFF | 5502 (5183 / 319) | 2690 | 0 | 0 |
| CHR | 0 | 128 | 8064 | 0 |
| **Total** | **19329 (18359 / 970)** | **13583** | **8064** | **0** |

The map has 852 regions; 238 carry labels and all carry evidence.  NROM uses fixed context prg_banks [0,1,2,3].

## Annotation coverage
- review.json: 852/852 regions reviewed and 1009 units, each with a summary and source locations.
  editorial_audit=reviewed (notes in review.json; details in commentary/editorial-audit.md).
- commentary/source/game.asm has 15487 lines, 537 global labels, 916 local branch labels, 231 RAM/register symbols
  and 2124 comment lines.
- There are 0 raw absolute or branch operands.  The only address-based names are the 9 generic Data_XXXX blocks,
  and each has a note.
- Map labels now match the source names, except for the 9 generic blocks, which stay unlabelled.

## Execution coverage (separate from classification)
- Observed code is 18359 of 19329 bytes (94.98%).  Static-only code is 970 bytes in 143 regions.
- That code has accepted structural evidence, but no observed execution.  Each stub is a separate rare condition
  (round5-redirect.md).  Some paths ran only in RAM-patched or artificial runs, and the source says so where it
  applies.

## Checkpoints and verification
- **final-001** (new; maps/final-001.json, analysis/final-001-verification.json): byte_identical=true, map validate ok.
  It differs from round6-commentary-001 only in 81 region labels.
- commentary: re-prepared from final-001, with a byte-identical baseline.
  - The fresh verify and the audit are byte-identical (game.asm sha256 e067c68c...890191).
  - commentary/reading-after.asm was refreshed by the audit.
- Previous commentary is preserved unchanged at analysis/round-6/commentary/ (diff -r identical before re-preparation).
- History: round1-pass-001..003, round{1..6}-pass-001, round{1..6}-commentary-001 (maps/, analysis/*-verification.json).
- input/game.nes is unchanged (sha256 b72c924b...2b576c).

## Work in this phase
- R8-L2 (consumed): analysis/final/relabel.py changed 81 labels through the RPC map.annotate path.  Only labels
  changed (verified against analysis/final/state-before-final.json).  It then ran map.validate, map.save and
  map.export, `store validate`, and created checkpoint final-001.
  - The stale names replaced were AnimSeq_XXXX, PtrTable_8628, DispatchF953* and EnemyDoorXTable, plus the
    unlabelled named tables.
  - The $F2B6 conflict was resolved from its consumer, EnemyPose's shot path at $EC2F-$EC47, so the label is
    EnemyDuckShootAnimRight.
- R8-L1 (consumed): new notes for MetaspriteOffsetLists (unused-index lists 5/7/10/13), the MetaspriteAttrLists pitch,
  Data_973A (consistent with the list-24 tail; stays generic), Data_A281 (the ChrPayloadCopy/DrawTileString address
  pair; no consumer), and EnemySpawnXRecords, SpawnEnemy and SnapToDoorX ($20/$68/$90 are exit-only document doors;
  $D8 is open).  commentary/uncertainties.md was updated.
- Sweep fixes:
  - The EnemyCrushed execution claim said $EC62 (Observed); it now says $EC67 (Static).
  - Three names in prose that are not symbols were fixed: OverlaySelect, JoyNHeld/JoyNEdgeA and CarStripTables.
  - The instruction-level diff to round 6 is empty.

## Untested hypotheses
- $20/$68/$90 spawn Xs are exit-only document doors.  This assumes DoorFloor and ObjFloor share numbering, inferred
  from SpawnEnemy; it was not tested at runtime.  $D8 (floors 16/17) is unexplained.
- Data_973A is the unread tail of MetaspriteAttrLists list 24.  Data_A281 is a leftover pair of entry addresses.
  Unreferenced sequence-shaped fragments ($E676, $F2EC, $F34A, $F378) may be unused animation variants.
- NmiOverlaySprites as the player/pause indicator.  Animation Right/Left names (CHR content not decoded visually).
  The remaining tentative gameplay meanings are tracked by R1-L8 (partly verified).

## Residual caveats
1. 970 B of Static-only code (143 regions): classified, but with provenance only (no Observed execution).
2. EnemyActionTable end at 80 or 81 bytes: undecidable with no index bound, but the bytes are Data either way.
3. 9 generic data blocks with no consumer: $973A, $A281, $C55B, $D270, $E676, $F2EC, $F34A, $F378, $F4BF.  Under
   workflow.md they are classified as generic data, and each has a note.
4. The CHR-resident routine (CHR $1670-$16EF, file 38528-38655) is copied to RAM and executed there.  It is stored as
   CHR Data because TI-004 means the map cannot express it.  Its semantics are commented at
   RunChrPayload/ChrPayloadCopy (lead R1-L1 deferred).
5. No ending or credits code exists, so the ending milestone is unreachable (round5-redirect.md).

## Toolkit findings
- See analysis/toolkit-issues.md (TI-001..TI-007).  No new issues in this phase.
