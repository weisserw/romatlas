# Round 2 commentary handoff

Status: COMPLETE (current-source readability pass over all source of pass-002). Not claimed: final
editorial acceptance (editorial_audit pending; `audit` not run, as instructed). Whole-ROM classification
is a separate result (pass-002: 100.00%, 0 unknown bytes) and is not changed by this phase.

## Scope
- Map changed (pass-001 fd7f3aa2... -> pass-002 241c639d...). The entire round-1 commentary directory
  was preserved first as analysis/round-1/commentary/ (copy verified with diff -r), then a fresh
  baseline was prepared (`commentary.py prepare`: 3,059 scaffold entries, byte-identical).
- Covered: all code (banks 1, 2, 3, 5, 7, 9, 11, 13, 30, 31; 44,150 bytes, 711 global routines/entries,
  1,640 local labels) and all 3,059 data/code regions.

## Carried vs new
- Carried (by physical range): all 2,395 pass-001 regions are identical in pass-002 (only 39 code
  regions changed provenance Static -> Observed). The round-1 build method (commentary/tools/build.py +
  tools/notes.txt rerun against the new before/game.asm) re-applied every name, comment, RAM symbol,
  data label and pointer table; review.py carried the review credit of the 2,395 identical entries.
  Nothing needed invalidation; notes that referred to formerly unknown bytes were revised
  (RestoreWindowRow masks, AtanTable extent, B05_EnemyMarkerTiles, B01_RankScoreThresholds).
- New: 10 code regions (174 bytes) named/explained (DeadJmpPostMissionA, DeadJmpReset, DeadJmpSortieStart,
  FillNametableFF $EBE3, UploadAttributeTable $EC04, SplitTensUnits $D9CD, B05_ShapeStepUnusedCase $A942,
  sound stubs Unused*Stream*); targets that became global: RunPostMission $E209, StartSq1Exclusive $CE2F,
  B05_ShapeStepNegated $A95F, B05_ShapeStepEmit $A9D5. 654 data regions: consumer tables labelled
  (B01_LevelChoiceBits, B05_HeadingRotationCase, B05_BitMasks, B05_EnemyMarkerAttrs,
  B05_LockBracketTable, ApuChannelBits, AttrQuadrantMasks, DefaultBestPilotTail, DefaultPilotRecord,
  HudPanelB/C/DTiles), stale images labelled (B07_StaleCodeImageBD84, StaleCodeImageFE00), bank-30
  $C000-$C43F identified as DMC sample bytes (DmcNoiseSample, new lead L-021); generic pockets carry
  short boundary notes with the shared pass-002 contract stated once in the source header.
- Round-1 admitted gap closed: all 447 routines that had only generated "mechanical summaries" now have
  hand-written headers (0 mechanical summaries remain).

## Readability assessment
- Every routine has a descriptive name and a prose header; RAM, hardware, pointer-table and data-table
  operands are symbolic (new operand-override directive gives e.g. `HudPanelBTiles-$DC,y`).
- Examples: PlayPcmSample family (bank pair, pointer, length, delay per piece), StartDmcSampleXY (DMC
  address/length arithmetic), NMI job steps (CHR banks, nametable sources, palettes), password codec
  (B01_PackCareerBits/AddChecksum/XorPasswordKeys/BitsToChars), B03_MissileGuidance, B03 spawn logic,
  B05_AttitudeToFrame, B07 take-off/landing scene, ScrollTextFrame.
- Known limit: 152 distinct absolute operands into the $8000 data window stay numeric (bank depends on
  calling context; explained in the source header and uncertainties.md).

## Remaining gaps
None (no INTERRUPTED ranges). Unresolved meanings are documented in commentary/uncertainties.md.

## Verification
- `commentary.py verify`: ok=true, byte_identical=true, game.asm sha256
  e67f9d98426915f2204e297ae20843efe9e77c111173a12e17e9f7b514d651a2 (commentary/verification.json).
- Reading copy refreshed: commentary/reading-after.asm (`commentary.py read`).
- review.json: 3,059/3,059 entries status=reviewed with summary and source (2,395 carried, 664 new),
  1,294 units; editorial_audit pending.
- Paths: commentary/source/game.asm, commentary/tools/{build.py,notes.txt,review.py,units.json,
  data_units.json}, commentary/progress.md, commentary/uncertainties.md, analysis/round-1/commentary/.

## Uncertainties (summary)
Dead/unreferenced code names are structural (no caller known); Observed upgrades come from artificial
RAM-patched runs; stale-image interpretation; DMC sample content; sound/tune identities not listened to;
career/medal/outcome meanings inferred from data flow; roles of generic pockets unknown.

## Leads / toolkit
- New lead L-021 (analysis/leads.json): bank 30 $C000-$C43F is DMC sample data (semantic label only,
  0 bytes). L-013 (CPU views for data labels) and L-003/L-008/L-009 remain open.
- Toolkit: no new issues. TK-004 (data labels outside .org) still worked around locally by build.py.
