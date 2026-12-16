# Round 2 disassembly handoff

- Checkpoint: maps/round2-pass-001.json; generated/round2-pass-001; analysis/round2-pass-001-verification.json (ok, byte_identical,
  map sha256 15260f8e...c249). State analysis/state.json (741 regions, 190 labels); maps/current.json exported; map.validate ok.
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Code 19329 (Observed 16394, Static 2935), Data 13583, Image 8064.
- Leads: R2-L1 verified (1010 instructions Static->Observed; a1-a5 artificial, a6 natural). R2-L2..R2-L6 verified (153 exact data sub-regions + BulletAnimSeqs).
  R2-L7 still ready for commentary. Produced R3-L1 ($F0CC executed in natural play g2; narrow the claim to "active player").
- Gameplay: g1 (artificial start floor) + g2 (natural) seeded ordinary input, 113 new opcodes. Stopped on falling gains (~8 min per 1200 frames).
  Routes in analysis/scenarios.json. Ending: unavailable (no ending code; see round 1 redirect).
- Tools: analysis/round2/ (daemon.py/cl.py socket /tmp/ea_b72c_r2d.sock, r2l1_provenance.py, g_provenance.py, r2_tables.py, g1_play.py).

## For the commentary worker (the region layout changed)
- commentary/before/game.asm is frozen at round1-pass-003. Region boundaries changed (57 code regions split for provenance, 26 more
  for g1/g2, and 8 data blocks split into 153 sub-regions). The generated listing now has new region_XXXXXX labels and new data labels.
  Re-prepare from round2-pass-001 and re-apply commentary/tools/ann/ (annotate.py). Do not regenerate over commentary/source by hand.
- New map labels at addresses where commentary already used the same name (no conflict): MetaspriteData, MetaspriteOffsetPtrs,
  MetaspriteAttrPtrs, BuildingRowIndex, BuildingTileRows, BuildingAttr*/Row*ByFloor, FloorScrollY, FloorNametableBit,
  BuildingPalettes, PauseSprites, EnemySpawnFloorOffsets, SpecialElevatorChoices, LinkedCarChoices, DoorLayoutByBuilding,
  DoorListPtrsA/B/C, SoundChannelTable, SoundPeriodTable, SoundSlotStartAddr, SoundSeqPtrTable, DemoInputScript.
- New map labels: MetaspriteOffsetLists $93A3, MetaspriteAttrLists $9614, RopeIntroAnim1-3 $C569/$C581/$C591, DoorVariantTriples $C5B3,
  DoorLists $C6EB, SoundSeq_00..SoundSeq_28 (39), AnimSeq_XXXX (63 sequences in $D6B4/$E61D/$F1E3/$F608).
- Renamed: map $D586 is BulletAnimSeqs (commentary used Data_D586). Commentary labels LampAnimData $D6B4 and EndSceneAnimData $F608 now sit on
  AnimSeq_D6B4 / AnimSeq_F608 region starts, so pick one name. JumpArc/DecisionTimeTable etc. sit on unlabelled generic segments.
- R2-L7 corrections pending, plus R3-L1. Commentary block comments describing "inferred" building counts and SoundSeqPtrTable spans are now superseded by region evidence.

## Unresolved
- Table-indexed animation sequences and sub-tables in $E61D/$F1E3/$D187/$9CA1 (each needs an index-domain proof). FloorScrollY 8-entry tail.
- Static code 2935 bytes (provenance only): shaft-fall, stairs and 2P-loop paths. Targeted RAM setups could observe them.
- CHR payload R1-L1 (TI-004). Toolkit: no new issues found this pass; TI-001..TI-007 unchanged (analysis/toolkit-issues.md).
