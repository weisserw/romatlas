# Round 3 commentary handoff

- Status: COMPLETE (final-acceptance round). Current-source readability done for all
  classified source; fresh byte-identical verification; reading copy refreshed; final
  editorial audit passed.
- Classification (separate, unchanged by commentary): 100.00% (262160 / 262160; 0 unknown),
  checkpoint pass-003 (maps/current.json == maps/pass-003.json == commentary/baseline.json).
- Prior commentary preserved: round 2 in full at analysis/round-2/commentary/ (identical copy
  before re-preparation); analysis/round-1/ untouched. Fresh baseline via `commentary.py
  prepare`; names/comments/review carried by physical identity (bank + CPU address, kb_*.py)
  and review credit by physical range + kind.

## Verification / audit
- commentary/verification.json: ok=true, byte_identical=true.
- commentary/audit.json (`python3 /root/romatlas/scripts/commentary.py audit <ws>`): ok=true,
  byte_identical=true, reviewed_regions=1709, reviewed_units=2366, editorial_audit=true.
- Reading copy: commentary/reading-after.asm (refreshed by read and by audit).

## Scope
- review.json: 1,709/1,709 reviewed; 1,693 carried (148 of them re-read because their emitted
  labels/comments changed), 16 split/reclassified in pass-003 reviewed anew.
- pass-003 changes: SceneFrame_None ($D780) as code; HitPowerTable / HitPowerRowPtrs /
  HitPowerRows; bank-5 BatterPoseTables, BatterPoseSwingPtrs, BatterLookTable,
  BatterLookSwingPtrs (across the 8 KiB split), SpecialBatterTable, plus the record areas they
  point to (BatterPoseMetasprites, BatterLookEmptyRecords, SpecialBatterPieces). Pointer
  tables are emitted as symbolic .word.
- Redirect resolutions: $9B99 off-by-one documented in source as unreachable; scene-0 and
  word-table extent questions closed (commentary/uncertainties.md).
- Last 13 plain @skip/@join labels renamed (e.g. @haveBatterByte, @cmdA0toAF, @testDpad).

## Readability assessment
- Every routine has a descriptive name and comment; branch labels are condition/action
  derived; no numeric RAM operands; no undefined symbols in prose (mechanical check).
- Concrete gaps fixed in carried material: pointer-loaded data labels (*_PtrN) now say which
  routine loads and consumes them (previously "consumer not identified"); park map data in
  banks 2/3 decoded structurally (map sets A-F: screen/attribute lists, 1 KiB metatile
  definitions, 304-byte screens, TerrainPropsA-E at the real read addresses); bank-6 sound
  layout (EnvelopeCurves, VolumeScaleTable, 93 SoundRecords, SoundSequences); bank headers
  no longer merge their ===== rules into the prose.
- Example: bank5.asm DrawBatterCloseup and BatterPoseTables..SpecialBatterPieces;
  bank2.asm ParkMapTable..MapSetC_AttrList; bank6.asm StartSoundChannel / ApplyEnvelope.

## Unresolved meanings (commentary/uncertainties.md)
- Terrain property values, rating semantics, sound command set, physics/AI formulas.
- Park-to-bank selection inferred from table entries only; BatterLook draw is empty
  (probably vestigial); *_Unref routines' reachability.

## Structural question for redirect
- bank-5 $AE62-$AE9D (file 0x16E72, 60 B, Data/Static): coherent 6502 fragment whose branches
  land on instruction starts of the following code ($AE9E, $AEA2); skipped by the preceding
  jmp, no reference found - probably dead code. Review as unreachable Code or keep as Data.

## Remaining gaps
- None for readability. Mechanical names remain for *_PtrN data labels; bank 0 $B24A and
  bank 1 $BAD4 stay generic (reader not found, contents described). No new toolkit issues.
