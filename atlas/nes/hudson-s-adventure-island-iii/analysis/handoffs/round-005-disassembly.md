# Round 5 disassembly handoff (pass-005)

- Input: pass-004. Output: checkpoint `pass-005` (maps/pass-005.json, generated/pass-005, analysis/pass-005-verification.json).
  It validates and rebuilds byte-identical. Map sha256 11a6be153bd4ed4eec6091f9536f25b314f12eb45ac1b5d098c4956034aa4faf.
- ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). Status INCOMPLETE. Unknowns 15:$F65E (128622)
  and 15:$FFDC (131052), unchanged (rejection review reused).
- Byte totals unchanged; structure only. Regions 1108 -> 1192. Script analysis/tools/apply_r005.py, evidence analysis/disasm/r005/verify.txt.

## Leads
- **L-016 VERIFIED/APPLIED** (bank 8, all Data/Static; script bytecode, not 6502 code):
  - LowerAreaSpawnLists now $801B-$8F2E (exact chain end; lone $00 at $8088 inside, not split).
  - IdleObjectScript $8F2F-$8F32 (`00` yield, `01 2F 8F` jump self; types $02/$03/$04/$A8/$C5/$C6).
  - HighTypeObjectScriptPointers $9043-$90F2 (88 words, types $80-$D7); ObjectScriptBodies $90F3-$9D55.
  - TitleLogoObjectScript narrowed to $9E3F-$9EA8 (start-point); HighTypeObjectScripts $9EA9-$9FBD (types $C8-$D7, $A7).
  - HitReactionScripts $9FBE-$9FEA (SavingState entries 0-7); Type0AObjectScript $9FEB-$9FF1.
- **L-003 VERIFIED/APPLIED** (banks 0-5): per bank BankNLayoutPointers ($8010-$8023), BankNScreenMapPointers ($8024),
  BankNBlockSetPointers, BankNMetatilePalettesI / BankNMetatilesI (attr n + tiles 16n, contiguous), unlabelled lone $00,
  BankNScreenMaps (room block, per-map sizes not claimed), BankNBlockSetK; bank 4 $9D3D-$9F6B ItemSelectRleNametableImage.
- **L-017**: untouched (commentary only).

## Notes for commentary
- Update stale notes: 8:$8F33 (domain 0-7 = types $70-$77; optional HitReactionScriptPointers / LoadHitReactionScript rename),
  8:$9043 ("$80-$FF" -> $80-$D7), 8:$801B (ends $8F2E), 8:$9E3F (title logo only to $9EA8).
- Banks 0-5 notes saying "not split yet (L-003/L-004)" are stale; D-note 4:$8022 RleNametableImagePtr now sits inside
  Bank4LayoutPointers (keep it; the map label is at $8010). New map labels need sub-block notes.
- Apply L-017 (VramScripts index 6 $0300 note).

## Recommendation
- Run commentary for L-016/L-003 labels and L-017. No further disassembly leads are ready; expect terminal incomplete at
  262158/262160 afterwards. No new toolkit issues (TK-001 unchanged).
