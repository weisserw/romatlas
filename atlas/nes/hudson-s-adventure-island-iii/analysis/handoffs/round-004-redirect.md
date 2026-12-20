# Round 4 redirect handoff (attempt r004-a)

- Input: checkpoint pass-004 (map sha256 d3631358...0ac0; 262158/262160 classified; unknown 15:$F65E phys 128622 and
  15:$FFDC phys 131052) plus the accepted round-4 commentary. ROM, map, source and binary are unchanged. Only research
  records changed. Evidence: analysis/redirect/r004-a/bank8scripts.py and bank8scripts.txt (read-only ROM decode). The
  other checks below are source reads of commentary/reading-after.asm.

## Findings
- **Q2: SavingStateObjectScriptPointers indices 8-15. Answer: they do not occur under the static definitions. The table
  is 8 entries and there is no extent error.**
  - Object state 6 (LoadObjectScriptSavingState, index = ObjTypeParam & $0F) has one writer: WeaponHitsObject 11:$AD84.
    That path runs only when all of these hold:
    - The object type is below $90.
    - The type is weapon-hittable: CheckObjectCollisions needs ObjDefFlags bit 4 set and bit 7 clear.
    - The type does not bounce shots (flags bit 3 clear).
    - Its hit points are not one of the special values ($FF/$FE/$FD/$F9/$F8/$FC/$8x).
    - It survives the projectile's damage. Weapon spawns set strength 1 or 2.
  - Checking all type definitions (bank 12 $B6C2/$B7C2) against those conditions leaves exactly types $70-$77 (HP 2,
    flags $30). These map to indices 0-7, one for each of the 8 entries.
  - Runtime writers of ObjDefFlags and ObjHitPoints were audited. Only ScriptIfFormFive sets bit 4 (flags $30). It
    appears only in the scripts of types $8F (HP 1, dies) and $90 (boss branch, at or above $90). Neither can enter
    state 6.
  - The table end $8F43 is also fixed independently by header word 8:$800A (LowTypeScriptTablePtr). Even out-of-domain
    indices 8-15 would only alias LowType entries 0-7, which are valid script pointers. Classification is unaffected
    either way.
  - Semantics: entries 0-7 point to short hit-reaction scripts. Each sets an animation, waits (or knocks back with a
    loop), then runs cmd $23 ScriptRestoreSaved; entry 2/3 instead jumps to $92EB.
  - Proposed readable names: HitReactionScriptPointers and LoadHitReactionScript. They apply only to 2-hit enemies $70-$77
    hit by a strength-1 weapon.
- **Bank 8 script-area structure. These are proved boundaries that correct current notes (L-016, ready).**
  - 8:$8F2F-$8F32 is an idle object script (`00` yield, `01 2F 8F` jump to itself), not spawn-list data.
    - The LowerAreaSpawnLists chain (54 lists, count N + 3N bytes) ends exactly at $8F2E.
    - The script is the target for types $02/$03/$04/$A8/$C5/$C6. LoadObjectScriptFromUpperBank also sets type $C5.
  - HighTypeObjectScriptPointers covers 88 words, types $80-$D7, at 8:$9043-$90F2.
    - Type $D8 would read $0107, a non-script value.
    - $90F3 is the lowest script target in the body (type $6E), so the table cannot extend further.
    - The current note claims "$80-$FF", which is wrong. Script bodies start at $90F3.
  - The "TitleLogoObjectScript" region 8:$9E3F-$9FF1 holds more than the title-logo script:
    - type scripts $C8-$D7 and $A7 (heads at $9EA9-$9F9A);
    - the hit-reaction scripts $9FBE-$9FEA (45 bytes, decoded tight: 07 01 19 02 FC 08 80 02 06 [loop $9FC7] ... 23 |
      07 01 08 0F 23 | 07 01 08 0A 01 EB 92 | 07 01 23);
    - the type $0A script at $9FEB-$9FF1. The $FF padding from $9FF2 is already mapped.
- **Q1: VramScripts entry $0300.** It is index 6 of 6:$9D62.
  - RunVramScript (15:$E6EE) has only the export entry. Its four callers pass immediates $05, $07, $0B and $0D, so
    index 6 has no static selector.
  - $0300 is TitleMenuRecord. Its contents are in VramBuffer format (`22 6B 01 5C ...` copied from TitleMenuText),
    not VramScript record format.
  - Reading: a stale RAM-pointing entry with no selector. Unused is not claimed. This is a commentary note (L-017).
- **L-003 (banks 0-5), loader check done.**
  - LoadArea 11:$A810 reads the layout headers exactly as lvl2.py models them:
    - TilesetPaletteBitPtrs and TilesetMetatilePtrs lead through the $8010/$8018 words to the attribute and tile sets.
    - ScreenMapListPtr leads to the room-pointer list ($8020).
    - BlockSetListPtr leads to the screen-pointer list ($8022).
  - The current lvl2.py output has no overlaps (the round-3 "overlaps" premise is stale). It shows:
    - Each attribute set of n bytes is followed by a 16n-byte tile set, ending exactly at the next set.
    - Screen sets are contiguous and end at the $FF tail.
    - The only gaps are lone $00 bytes and the unreferenced bank-4 rooms 3/4 and screen set 3 ($9D3D, the item-select
      RLE image).
  - Head-level splits are therefore supported; room and screen sizes stay selector-derived and are not claimed. Ready at
    low priority (readability).

## Ready leads (for one disassembly → commentary cycle)
- **L-016** (disassembly + commentary). Bank 8 splits, structure only, 0 bytes:
  - phys 65579..69439 LowerAreaSpawnLists, and 69439..69443 IdleObjectScript;
  - 69715..69891 HighTypeObjectScriptPointers (88 words), and 69891..73062 ObjectScriptBodies;
  - 73295..73401 TitleLogoObjectScript (start-point only), and 73401..73678 HighTypeObjectScripts ($C8+);
  - 73678..73723 HitReactionScripts, and 73723..73730 Type0AObjectScript.
  - Then rebuild byte-identical. Commentary updates the 8:$8F33 note (domain 0-7, types $70-$77) and renames per Q2.
- **L-003** (disassembly + commentary, low). Split banks 0-5 at header-referenced heads only: $8010 pointer words, the
  room-pointer list, the screen-pointer list, attr0-3, tiles0-3, the room block, and screen sets 0-3. Use
  `python3 analysis/tools/lvl2.py` for the head table and add no end claims beyond contiguity. Bank 4 $9D3D is labelled
  as the item-select image. Rebuild byte-identical.
- **L-017** (commentary only). Notes for the VramScripts index-6 $0300 entry and for SavingState → hit-reaction.

## Deferred / rejected avenues (reasons)
- **Q3: stage-skip types $AD/$C1/$C2.** This is cosmetic. The fixed records are ($80,$64,$AD), ($30,$46,$C2), ($D0,$46,$C2)
  and ($58,$A0,$C1), ($A8,$A0,$C1). The pairs are symmetric, so the $C2 pair are probably the hearts in
  traces/scratch/r002-skip-0b-left.png. The thumbnail is too small to confirm, and it does not affect structure. Commentary
  may say "probably".
- **Q4: naming areas after the 19 preview stage names.** This is cosmetic. 19 previews against 96 area records is not a
  one-to-one mapping, so names would need the PreviewIndexBySlot mapping. Left to the final editorial audit as optional.
- **L-001 orphans.** Unchanged; no producer (r003-a ramexec.txt).
- **L-004 remainder.** Formats inside the other bank 6-9 sub-blocks are semantic only. This round's bank-8 part is now
  L-016.
- **The 1-byte gap at 8:$8088 inside the spawn-list chain.** It is $00 inside a classified Data block. There is no
  pointer to it; it is noted in L-016 and not split.

## Rejection review (residual 2 bytes)
- The premises are unchanged since analysis/handoffs/round-003-redirect.md ("Rejection review"). Decisive artifacts:
  - input/game.nes contexts `85 71 60|60|18 6d` and `4c 70 e2 60|60|ff..`;
  - r001-a A1-A4;
  - r002-a idxscan.txt;
  - r003-a ramexec.txt.
- No new evidence this round bears on bank 15. This round's work is bank 8 and banks 0-5 only.
- What is ruled out: any consumer-backed data role and any referenced or computed code entry, including RAM code, split
  tables, the RTS trick and JSR operands.
- What remains: each byte is a lone `$60` after an RTS. It is consistent both with an unreferenced RTS and with an
  assembler artifact or data byte, and no independent constraint discriminates between them.
- Classifying either way would be speculative, so both bytes stay unknown. The review is reused as sound.

## Recommendation
- Run one more disassembly → commentary cycle for L-016 and L-003 (with L-017 for commentary). The classification
  result will not change (262158/262160); the gain is correct structure and labels.
- After that, expect terminal incomplete at the two residual bytes.
- Known editorial issues for the final audit:
  - 8:$8F33 note ("could reach 15") is superseded.
  - The HighTypeObjectScriptPointers note says "$80-$FF".
  - The TitleLogoObjectScript note claims all 435 bytes as the title-logo script.
  - LowerAreaSpawnLists includes the idle script.
  - The bank 0-5 notes still say "not split yet (L-003/L-004)" if L-003 is not applied.
  - The VramScripts index-6 note is missing.
  - Stage-skip type identities and area names remain "probable" or unnamed.
