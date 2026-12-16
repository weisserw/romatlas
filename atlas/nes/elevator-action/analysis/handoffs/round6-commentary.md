# Round 6 commentary handoff

- Phase: commentary, round 6.  This was a single pass and it is complete for the current source.
- Input checkpoint: round6-pass-001 (maps/current.json = analysis/state.json = maps/round6-pass-001.json, sha256 7ffe375d...8016).
  The map changed from round 5, so the whole round-5 commentary was archived first.  The archive is
  analysis/round-5/commentary/ (diff -r identical).  The moved original was diffed again and deleted, so scratch/ is
  empty.  The archives for rounds 1-4 were not touched.
- `commentary.py prepare` was run fresh from round6-pass-001 (852 regions, byte-identical).  tools/, progress.md and
  uncertainties.md were carried over.  review.py now carries credit from the round-5 archive (CURRENT_ROUND 6).
  Annotations were edited in place: commentary/tools/ann/41_bank3b.txt and 50_secondary.txt.
- Instruction-level diff to the round-5 source: only the $F394-$F4DA split and the operand rename
  EnemyDoorXTable -> EnemySpawnXPtrs at $EFDB/$EFDF.
- Fresh checkpoint: round6-commentary-001.  Files: maps/round6-commentary-001.json (map = round6-pass-001, unchanged),
  generated/round6-commentary-001, analysis/round6-commentary-001-verification.json (ok, byte_identical true).
- Commented source: commentary/source/game.asm (sha256 3c10c084...72ade8).  A fresh `commentary.py verify` gave
  byte_identical true.
- Reading copy: commentary/reading-after.asm, refreshed at handoff.
- To reproduce: `python3 commentary/tools/annotate.py`, then `python3 commentary/tools/review.py`.

## Scope / readability assessment
- Classification is unchanged at 100.00% (40976/40976; 0 unknown).  Code 19329 (Observed 18359 / Static 970), Data
  13583, Image 8064.  The map was not modified.
- All classified source is covered.  Round-5 names, comments and review credit were carried by physical span.
  There are 0 raw absolute or branch operands.  The only address labels are the 9 generic Data_XXXX blocks, each
  with a note: $973A, $A281, $C55B, $D270, $E676, $F2EC, $F34A, $F378 and the new $F4BF.
- Re-reviewed (review_round 6, 8 entries):
  - SpawnEnemy: two code entries.
  - SnapToDoorX: one entry.
  - EnemyActionTable.
  - The five new $F394-$F4DA data regions.
- review.json: 852/852 entries reviewed (rounds 1: 353, 2: 117, 3: 187, 4: 127, 5: 60, 6: 8), 1009 units.
  editorial_audit is intentionally pending.
- Gate (readable explanations and consistent symbols across all currently classified source): MET.

## R7-L2 consumed (analysis/leads.json: status consumed)
- (a) The spawn and door tables are explained:
  - EnemySpawnXPtrs: 32 words, one per floor, pointing to EnemySpawnXRecords (10 records x 16 Xs, indexed by
    SpawnCycle 0-15).  The all-zero records for floors 0/24/31 match the floors SpawnEnemy refuses.
  - DoorXByFloor: 32 words pointing to DoorXLists (5 $FF-terminated lists tiling $F4B4-$F4BE).  The lists for
    floors 0, 24 and 31 are empty.  $F4BD terminates the floors 25-30 list.
  - FillF4BD was dropped.  The remaining 28-byte $FF run is the generic Data_F4BF, with no fill role asserted.
- Rename: EnemyDoorXTable -> EnemySpawnXPtrs.  The old name is kept in the header note.
- Defect fixed in SpawnEnemy: a pending document door's X is skipped (@PickX advances SpawnCycle), not used.
  The header also explains the following:
  - The Temp0 = 1 condition reads a stale scratch value on floors other than the player's.
  - WorkA1+1 is never cleared.
  - The retry at $EFF9 is static (never executed).
- (b) The EnemyActionTable note now says the end is ambiguous: $F279 (80 B) or $F27A (81 B).  No index bound exists,
  and $F27A's value is a valid action code that EnemyHop never reads.

## Unresolved
- Some floor 1-23 spawn Xs ($20/$68/$90/$D8) are missing from SnapToDoorX's list.  They are probably exit-only
  doors; this was not checked at runtime.  The stale Temp0/WorkA1+1 behaviour in SpawnEnemy is a mechanical
  reading only.
- Carried from round 5 (see analysis/handoffs/round5-commentary.md and commentary/uncertainties.md):
  - Unexecuted paths: $9C07; $996B/$9996/$99A7; $CAE9; $D887; $D385/$D39C; $BC95; $E8B1/$E974/$EC62.
  - These readings remain tentative: the crush-contact reading and the meaning of the CarPositionClass codes.
  - Generic data blocks (listed above).
  - The adjacency-only ends of EnemyActionTable and BuildingRowIndex/BuildingAttrRows.
  - 970 B of Static code.
  - Natural reachability of the artificial-only paths.

## Leads / toolkit
- R7-L2 consumed.  No new leads.  Toolkit: no new issues (TI-001..TI-007 unchanged).
