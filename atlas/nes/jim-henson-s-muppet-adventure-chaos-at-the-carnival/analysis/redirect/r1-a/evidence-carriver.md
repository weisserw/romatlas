# Static redirect r1-a: area "carriver" (car banks 4/5, river banks 12/13)

Proposals: `proposals-carriver.json`. That file has 165 items: 45 Code (672 bytes) and 120 Data (9113 bytes).
Together they cover all 9785 unknown bytes in banks 4, 5, 12 and 13. The music streams (car 37653..38877, river 102181..103341) are excluded. There are no residuals.
No item conflicts with a classified region of a different kind. Some Data items span observed Data chunks; that overlap is consistent and noted in `conflicts`.
Contexts: car items use PRG [4,5,14,15] (pair 2: cpu = $8000 + phys - 32784). River items use [12,13,14,15] (pair 6: cpu = $8000 + phys - 98320).

## Method
- Scratch tools are in `scratch/carriver/`:
  - `cr.py`: decode a range exactly and check that it tiles, that every opcode is legal, and where each branch/JSR/JMP target lands (an instruction start in known code, or local). It can also resolve word lists.
  - `xref.py`: absolute-operand consumers found by decoding every established Code region of the pair plus the fixed bank.
  - `gen.py` / `items.py`: build the JSON, then check coverage, overlaps and conflicts.
- Lo/hi immediate pairs (`lda #lo ... lda #hi`) and raw byte pairs were searched for every unreferenced table/list address. None were found except those cited.
- Commentary `.asm` and notes supplied the names. Every claim was re-checked against the ROM bytes and the consumer instructions.
- No emulator was used, and nothing outside r1-a was modified.

## Car (banks 4/5)
- **Goal handler: correction to the notes.** The code is 37065..37124 ($90B9-$90F3), not 37065..37119.
  - The goal list $90A9 (entry 4) points at $90B9. The handler JSRs $F022, then JSRs the local subroutine $90CF, sets $02D9=$FF and modeStep=5, and returns.
  - $90CF makes 4x `jsr $D112` (StartMusicChannel, observed) with Y=$30/$34/$32/$00 and tempo 8 in $8A. It has no RTS before 37119, so A9 00 85 8C 60 (lda #0 / sta $8C / rts) is its tail.
  - The stale list is therefore 37124..37142 ($90F4), not 37119..37137. All 9 of its words land on instruction starts: $8378, $9106, $911B, $913F, $9154, $9155, $9167, $917A, $9195.
  - $9106 (37142..37149) is a code fragment: jsr $83F4 / jsr $85F9 / rts.
  - $9154 (37220) and $9195 (37285) are the lone RTS bytes. So the stale list is the only structure that references them.
- **Per-type state lists.**
  - Car_TypeStateLists ($8752, 34658..34692) has 17 words. It is read by Car_RunObjectState $83CC/$83D1, which loads srcPtr, then reads (srcPtr),y with y=objState*2 and jumps through auxPtr.
  - Each of the 16 non-zero lists was resolved. Every entry lands on an established instruction start, and every list ends exactly at established code that is itself one of its targets. This gives an exact end bound with no count assumption.
  - Type 7 has 6 entries (ends at $8D58). Type 4 has 6, type 3 has 3, type 0 has 3, and types 1 and 2 have 7.
  - The 17-entry domain matches the per-type tables that tile contiguously from $8774 to $8825: hit width/height x17, palettes 17x4, score x17, sprite pointers 17 words. Each has a cited consumer.
- **Old type-0 copy, $8710-$8749 (34592..34650).**
  - A 3-word list. Its entries are exactly the 3 instruction starts of the following 26-byte code, which JSRs $844A (the old spawn fragment) and $8543.
  - A motion record at $8730, whose bytes 0-1 point to the 1-sprite layout at $8743.
  - Nothing references $8710. Marked unreferenced, medium.
- **Motion records** follow the format of Car_LoadMotionRecord $8543 (reads bytes 0-1 and 8-15 of 16):
  - $8392, loaded by the immediates at $837C.
  - $8438, loaded at $83F4.
  - $927F, loaded at $91E1.
  - $8730, loaded only from unreferenced code.
  - The 2-3 zero bytes after each record have no reader. They are kept with the record as padding.
- **Unreferenced code fragments.** Each decodes exactly, tiles its gap, and uses only legal opcodes. Branches are local, and JSR/JMP targets are established instruction starts: $83BF, $8543, $85F9, $867B, $D112, $F022, $83F4.
  - Regions: 33078, 33724, 33778, 33882 (115 bytes; reached only from other unreferenced code), 34080, 34598, 34970, 35614, 36405, 36504, 36661, 37142, 40504, 40540, 40761, 40803.
  - 33656..33666 is a byte-identical copy of the last 10 bytes of the routine before it, so it is a stale tail (medium).
  - 32793 is the 4th `JMP $800C` in the entry-stub row (medium).
- **Stray RTS bytes (12 car + 7 river), medium.**
  - Each is a 1-byte gap between established code regions, directly after a JMP or RTS terminator.
  - The pattern repeats 19 times, so I classify them as routine-epilogue code.
  - Per policy, a lone RTS alone is weak. The recurring structural pattern, plus the stale-list references to $9154/$9195, is the added evidence. The parent may downgrade these to residuals if that is judged insufficient.
- **Spawn and placement tables (38877..40479).**
  - Low spawn pointers: 128 words read at $8299/$8312 (carry-clear path).
  - High spawn pointers start at $98D7: 26 words for groups $80-$99, read at $82A4/$831F. The camera stops scrolling right at group $99 ($9207 cmp #$99).
  - The words between and after the pointer tables ($98CD, $990B-$9947) are pointer- and record-shaped but unread. They are generic data (medium).
  - 25 spawn tables of 24 bytes each ($9948-$9B9F) are exactly the distinct pointer targets.
  - $9BA0 is read only by unreferenced code $9F5D.
  - Placement pointers are 289 words, all $9E0F, read at $9E36/$9E41.
  - **Correction:** the "partial copy at $9DEC" is really a complete 12-record list at $9DEA. It ends with $FF exactly at the live list $9E0F.
- **Block definitions and colour sets.**
  - blockDefPtr = $9FED is set at $9292. Block defs 3-5 (40969..40981) are split at the 8K boundary 40976.
  - paletteSetPtr = $A00E is set at $929A. LoadPlacedBlock $E831 skips byte 0 of each 4-byte set.
  - So the colour sets are 40989..41005 = 4 records starting at $A00D. The skipped bytes $30/$0F/$31/$31 look like colours.
  - The block defs use colour sets 0-3 only. The end is bounded by code at $A01D, which bank-4 code calls (jsr $A01D at $8159).
- **Bank 5 sprite layouts.** The chain [count, 2 bytes, count x 4] from $A0BA walks 32 records exactly to $A5B6.
  - Every pointer in Car_TypeSpritePtrs, Car_PlayerHeadingSprites, Car_BumperHitSprites, Car_GateFrameSprites and Car_BonusSpinSprites, the motion record pointer and the immediates $A36B/$A37E lands on a record start.
  - Only $A45A and $A5AF have no known reference.
- **Bank 5 block maps.** [h, w, tiles] maps for blocks 3/4/5 ($A5B6 4x2, $A5C0 2x8, $A5D2 8x2) chain exactly to the observed map at $A5E4.
- **Generic data, no reader (medium).**
  - $8A75 (18 bytes) and $8C6C (5 bytes): contain $FF and BRK, and are not credible code.
  - 40954 (FF FF FF).
  - The data used by the unreferenced fragments: $8B36 and the alternate sprite-0 entries.

## River (banks 12/13)
- **Handler lists.** River_ObjectHandlerLists ($86C2) has 10 words, read at $846B/$8470.
  - All 10 lists were resolved. Every entry is an established instruction start, and every list ends exactly at established code that is one of its targets.
  - Type 1 is 100177..100189 (6 words, inside the old 100042..100189 chunk). Type 5 is 5 words at $8BE8, after the 4-byte patrol velocities.
  - The parallel 10-entry tables tile 100042..100160 and all have cited consumers.
  - The 10 bytes $8712-$871B and the 17 bytes $8730-$8740 are unread (generic, medium).
- **Orphan list $8E19 (101929..101945).** It has 8 valid handler entries, the same shape as the type 3/4/9 lists. No abs, lo/hi or byte-pair reference exists anywhere in the ROM. Proposed as unreferenced data, medium.
- **Motion templates.**
  - $8444: immediate at $842E. It is a 16-byte record plus 3 zero bytes, followed by a 1-sprite layout at $8457 whose pointer is self+3.
  - $84B2: immediate at $8481. It is 18 zero bytes.
- **Unreferenced code.**
  - 98638, 99353, 101703, 103394 (2 routines), 103775.
  - 103599..103631 splits into code (12 bytes), entry (4), code (12), entry (4). The decode shows the 4-byte OAM entries are data (they contain illegal $02/$03).
- **Route and spawn tables.**
  - River_NextGroupTable: 136 bytes, read at $94E3, ending exactly at the SpawnTablePtrs base.
  - River_SpawnTablePtrs: 33 words.
  - Spawn records $9624-$9989: the last table $9972 + 24 ends exactly at River_PlacementPtrs $998A. Unreferenced record bytes are $9624-$9653 and $96CC-$96D1.
  - River_PlacementPtrs: 33 words.
- **Placement lists.** A sequential walk from $99CC finds 43 $FF-terminated lists that end exactly at the observed HUD placement list at $A3CF. All 31 pointer targets are list starts. 12 lists are unreferenced.
- **Bank 13 data.**
  - Block defs: 30 records at $A3DC-$A453 (blockDefPtr set at $8E9D).
  - Colour sets at $A454: paletteSetPtr = $A455 is base+1. There are 6 records, each starting with $08.
  - Maps $A46C/$A47E, plus 2 $FF bytes up to code at $A4A0.
  - Player layouts $A542-$A65D: 4 records of 17 sprites.
  - 3 unread bytes at $A748.
  - 13 layout records $A74B-$A899, each with ptr = self+3. All River_ObjectSpritePtrs and the splash immediate $A817 ($8DC7) land on record starts.
  - Block maps $A89A-$AC87 chain contiguously to $AC88.
- **River unused tile block 109720..110905.** It is already classified as Data/Static in pass-001b. The block-map chain ending exactly at $AC88 independently confirms its start. No proposal is needed.

## Rejected / corrected claims
See `rejected` in the JSON:
- The goal-code boundary and the stale-list alignment.
- The car placement copy starts at $9DEA, not $9DEC.
- The river $8B14 bytes are kept as generic data rather than a typed layout.
- The tile block is already classified.

## Caveats
- **Medium-confidence items (427 unknown bytes):**
  - The stray RTS bytes.
  - Stale/duplicate code shapes.
  - Unreferenced lists and records.
  - Generic tails with no reader.
  - The car high-group pointer table, whose 26-word extent depends on the CAR_LAST_PAGE domain argument. The trailing words are data either way.
- The car block-def item crosses the 8K boundary and was split at 40976. The river placement lists were split at 106512.
