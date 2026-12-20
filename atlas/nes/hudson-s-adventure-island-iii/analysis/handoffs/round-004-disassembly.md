# Round 4 disassembly handoff (pass-004)

- Input: pass-003. Output: checkpoint `pass-004` (maps/pass-004.json, generated/pass-004, analysis/pass-004-verification.json).
  It validates and rebuilds byte-identical. Map sha256 d3631358c66058b762b924d9c9d4734646e3d3ffc70b711bbddb2bf96ba00ac0.
- ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). Status INCOMPLETE. The unknowns are
  15:$F65E (128622) and 15:$FFDC (131052), terminal per the round-3 redirect review.
- Byte totals are unchanged; this pass changed structure only. Regions went from 1078 to 1108. Banks 6-10 were re-split;
  their per-bank counts are unchanged (analysis/progress.md).

## Leads
- **L-007 VERIFIED/APPLIED.** Banks 6-9 were split at their header-slot heads into Data/Static regions with map labels. Each
  region claims only its start-point role; table ends and formats are not claimed.
  - Bank 6: Bank6TablePointers, an unlabelled $00 byte at $8020, MetaspriteSet0-7, BackgroundPaletteSets,
    SpritePaletteThreeSets, BackgroundUpperPaletteSets, VramScripts, VramStrings.
  - Bank 7: Bank7TablePointers, Bank7EmptyTable, LowMetaspriteLists, AreaPreviewTables, ChrChangeSchedules,
    UpperAreaSpawnLists.
  - Bank 8: Bank8TablePointers, Bank8EmptyTable, LowerAreaSpawnLists, SavingStateObjectScriptPointers,
    LowTypeObjectScriptPointers, HighTypeObjectScriptPointers, TitleIntroObjectScript, TitleLogoObjectScript.
  - Bank 9: SoundHeaderPointers, SoundHeadersAndStreams (list versus body only).
  - Two corrections to the r003-a findings:
    - 10:$A1C1 and 10:$A304 read bank 8, not bank 6.
    - Bank 8 $9043 starts the script-pointer words for object types $80 and above.
- **L-015 VERIFIED/APPLIED.** Five regions: StageSkipRoomFixedObjects $B80B, StageSkipRoomIslandListPointers $B81A, and
  StageSkipRoomIslandObjects0/1/2 at $B82A, $B833 and $B83C.
- **L-014:** untouched; it is for commentary.

## Notes for commentary
- The new map labels appear at region starts in generated/pass-004. Several sit at or near existing D-notes in
  commentary/notes/01-data-banks.txt and 10.txt. Reconcile them to avoid duplicate names or locations:
  - 10:$B81A has the D-note IslandStageSkipRoomObjectLists; the map label there is StageSkipRoomIslandListPointers.
  - 6/7/8:$8006 have their own D-notes.
- The 01-data-banks notes that say "sub-structure not split yet (L-003/L-004)" are stale for banks 6-9.

## Recommendation
- Run commentary for L-007/L-015 labels and L-014.
- No further disassembly leads are ready. L-003 and L-004 are deferred as readability-only work.
- After commentary, expect a terminal-incomplete stop at 262158/262160.
- No new toolkit issues (TK-001 unchanged).
