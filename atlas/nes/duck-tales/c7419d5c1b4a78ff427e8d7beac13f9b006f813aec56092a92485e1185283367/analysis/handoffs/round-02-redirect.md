# Handoff: round 2 redirect (attempt r02-a)

- Status: **COMPLETE; ROM classification incomplete (2 bytes)**. Input checkpoint `round-02-disassembly`
  (map sha256 206d783e..., 131,086 / 131,088 classified). Nothing in the map, source, state or ROM changed;
  this pass changed only research and lead records. Research directory: analysis/redirect/r02-a/ (r01-a is unchanged).
- Proposed classification changes: **none** (0 bytes). Accepted so far: 131,086. Residual: bank 3 $8512-$8513
  (phys 50466-50467), ledger [unknown-ledger.json](../redirect/r02-a/unknown-ledger.json).
- Ready leads: L-R3-01, L-R3-02 and L-R3-03. They add evidence notes and commentary corrections and change no bytes.
  L-R3-04 ($8512) is blocked. L-R1-03 (gameplay) is verified.

## Avenues and findings
1. **ObjSpeedTable $F330 overread (Q1): the classification is correct, and the bytes are used both as code and as data.**
   SetObjSpeedXFromTable has three callers. Walker and Thrower pass A=0, which comes from `and #$0f`.
   ObjType32_HoppingThief ($ACEA) runs `lda #$01 / sta ObjSpeedXHi / inc ObjState / jsr`, so it passes A=1. That
   makes it read $F332-$F333, which are the first instruction (`lda #$00`) of FindSolidObjectX.
   - FindSolidObjectX's opcode at $F332 was fetched (executed) in boss runs bl1-bl4 and x3.
   - Artificial test X2 ([x2_inject.txt](../redirect/r02-a/x2_inject.txt)) injected a type-$32 object. It read
     $F332=$A9 and $F333=$00 as data, giving ObjSpeedX=$A9 and ObjSpeedXHi=$00, which overwrites the $01 stored just
     before the call.
   - The thief's natural source is TimedSpawn template $2A, used only in Land 4 Section 4, screens 5/6. No map
     spawn list uses it.
   - The X1 natural-spawn attempt (preset $8D warp in land 4) did not spawn the thief because the player kept
     dying. Its log was lost to a script error after the run.
   - Whether the reuse was intended cannot be determined. The structure is not in doubt.
2. **Eight uncalled routines (Q2): confirmed as code; reachability unknown.**
   - Every encoding of target and target-1 was searched: little-endian words, immediate lo/hi pairs in code, and
     static control-flow/data references ([refsearch.json](../redirect/r02-a/refsearch.json), tools/immsearch.py).
     The only hits are coincidental byte pairs inside classified CHR, metatile, sprite and spawn data.
   - None of the routines ran in 9 artificial runs (5,646 distinct executed opcode addresses in total, none outside
     Code).
   - $E521 (LatchSlideFromJoypad) is supported by four independent constraints:
     - its operands are exactly JoyHeld $16 and SlideDir $72, matching the identical sequence in PlayerWalk_slippery;
     - `bne +$21` lands exactly on PlayerMoveIfInput at $E54A;
     - its fall-through target, $E529, is an existing branch target;
     - it follows the rts at $E520.
   - The alternative reading (8 bytes of data) has no consumer.
   - Recommendation: raise $E521 to 0.8 and keep all eight as code. Do not call them dead.
3. **Map 6 / bank 0 (Q4): a table entry that is never used, not a bank error.**
   - LandGfxBankTable is read only by LoadLandParams, using Y=Land.
   - Across all 15 writers, Land only takes the values 0-4, 1, 5 and 9, or a value restored from the stack.
   - EnterSubMap uses map 6+n and hard-sets LevelGfxBank=3. The only writers of SubMapRequest store $81 and $82, so
     sub-maps are maps 7 and 8.
   - SubMapSpawnIndex,x therefore reads only $DFCF and $DFD0. Its index-0 byte is the rts at $DFCE, which is
     never selected.
   - Map 6 is never selected, so the commentary's "map 6+n / sub-maps 6-8" needs correcting (L-R3-03).
4. **Consistency check** ([datacode.txt](../redirect/r02-a/datacode.txt)): only three static data operands point
   into Code regions:
   - TextCondAddr/TextCondMask $B617/$B61A: indexed with y≥5, so the reads land in data;
   - SubMapSpawnIndex $DFCE: covered in item 3.
   Neither is a misclassification.
5. **Gameplay S08 (now visited, artificial):**
   - Land clear: the Himalayas boss room was saved as [x3l3_room.snap](../redirect/r02-a/x3l3_room.snap). Moving
     the player onto the treasure object (type $14) set LandsCleared bit 3 and showed "THE HIMALAYAS LAND CLEAR"
     ([x3l3_f960.png](../redirect/r02-a/x3l3_f960.png)), then returned to land select.
   - Ending: followed to the final "End." screen ([x4_end.png](../redirect/r02-a/x4_end.png)). The screen index $24
     went 2→4→5→0.
   - Setting BossHP=1 and ObjHits had no observable effect.
   - Coverage: [cov_x3_x4.txt](../redirect/r02-a/cov_x3_x4.txt) shows zero executed addresses outside Code, and the
     uncalled routines and $8512 were not executed.

## READY leads (analysis/leads.json)
| ID | Evidence | Recipe | Expected effect |
| --- | --- | --- | --- |
| L-R3-01 | item 1, x2_inject.txt | keep the map; add an evidence note to ObjSpeedTable/FindSolidObjectX; in commentary, state the effective HoppingThief speed $00A9 | resolves Q1; 0 B |
| L-R3-02 | item 2, refsearch.json, cov_x3_x4.txt | keep Static code; $E521 confidence 0.6→0.8 with constraints (a)-(d) | closes Q2; 0 B |
| L-R3-03 | item 3 (static writer trace) | fix the commentary for EnterSubMap, uncertainties.md and the LandGfxBankTable note (map 6 never selected) | resolves Q4; 0 B |

## Deferred avenues
- **Natural HoppingThief spawn:** needs a correctly initialised Land 4 Section 4 state. The preset warp put the
  player somewhere they kept dying. It is reachability evidence only; the structure is already settled.
- **Natural boss fights (DamageBoss to 0):** reaching them needs real combat input. The land clear was reached
  through the treasure, and there is no classification question left behind it.
- **Indirect entry to $8512 through sound commands:** no candidate dispatch value reaches it statically, because
  every sound jump table is a symbolic .word list. Prospects are slim.

## Rejection review ($8512-$8513, terminal residual)
- **Claim:** 2 bytes `a9 07` in bank 3 (prg_banks 6,7) are either an orphan `lda #$07` (code) or data/padding.
- **Decisive evidence:**
  - ledger above;
  - round-02 whole-map decode (analysis/round-02/tools/common.py `targets`): no control-flow or data reference;
  - word search in this pass: $8511/$8512/$8513 appear only as coincidental operands ($85B6 `lda #$13`, bank-7 zero-page operands);
  - not executed in any run (coverage union).
  - The ResetNoteEffects byte sequence occurs only once in the ROM, so there is no copy to compare against.
- **What this rules out:** any static or observed entry, and any use as data. It does not rule out dead code,
  because "never executed" is not evidence of data.
- **Constraints considered together:** placed after an unconditional jmp and before a referenced entry; the value is
  dead because $8516 reloads A; legal opcode; no repeated or uniform pattern; length 2.
- **Strongest competing reading:** a leftover instruction from an edited routine entry. This stays unproven because
  no reference exists, and a legal decode alone does not establish code.
  - A 2-byte pad or data reading has no supporting pattern either.
- **Result:** neither role is supported, so the bytes stay unknown. No revised test is available. The only reopen
  trigger is new entry evidence (L-R3-04 recipe).

## Recommendation
Run one more disassembly pass and a full commentary pass to apply L-R3-01..03. These are evidence notes and
commentary corrections only and add no bytes. Then report the ROM as incomplete at 131,086/131,088, with the 2-byte
residual explained above. No further redirect avenue is worth pursuing.

## Toolkit
No new toolkit issues found; TK-001 and TK-002 are unchanged. Note for workers: `pgrep -f <script>` inside a
wait loop matches the loop's own command line.
