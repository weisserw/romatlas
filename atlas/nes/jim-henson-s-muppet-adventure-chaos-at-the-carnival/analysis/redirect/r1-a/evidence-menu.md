# Static redirect r1-a — area "menu" (8K banks 0/1, context [0,1,14,15])

## Method
- Unknown ledger (unknown-ledger-raw.json) restricted to banks 0/1: 31 ranges, 3247 bytes, all in
  bank 0 (bank 1 has no unknown bytes). cpu = $8000 + phys - 16.
- Read commentary/source/bank00.asm and the fixed-bank consumers in bank15.asm (PrintTextList,
  DrawPendingText, BuildColumnBuffer/LoadPlacedBlock, DrawObjectSprites, LoadObjectTemplate,
  SpawnObjectFromTable, ResetObjectPosition). Did not rely on the notes' conclusions alone.
- Scripts (scratch/menu/m.py, gen.py) walked every record list / string pool / block-map chain /
  sprite-layout chain from the ROM bytes, and linearly decoded all bank-0 Code regions plus the
  proposed code ranges to collect every abs/abs,X/abs,Y operand and lo/hi immediate pair that
  hits a proposed table (consumer addresses below). Decode tiled every range; no illegal opcodes.
- Reference search for unreferenced entries: little-endian words (target and target-1) over
  bank pair 0/1 and the fixed bank, plus bank-0 relative branches. Only incidental hits (DPCM
  bodies, CHR tiles, PPU-address operand bytes).
- Cross-bank copy check: byte signatures of the unreferenced helpers searched ROM-wide; region
  kinds of the matches read from maps/pass-001b.json.
- proposals-menu.json covers all 3247 unknown bytes in 48 items; no kind conflicts with existing
  regions (items that span existing Data chunks are the same object and the same kind).

## Step tables (MENU-01/02)
- $8017 (39..65): consumer Menu_RunReturnStep lda $8017,x at $800A, jmp (jumpPtr). 13 words, all
  classified Code entries; step domain 0..12 (max explicit store $0B; step 12 only stores 1).
  Ends at Code $8031.
- $8058 (104..146): lda $8058,x at $804B. 21 words, all Code entries; step 20 leaves the mode.
  Existing Data 142..146 is its tail.

## Text (lead L003) (MENU-04..08, MENU-03)
- PrintTextList stops when strHi = 0 (reads 2 bytes of the terminator record).
  $8176 list (imm pair at $815B): 10 records + 00 00 -> $81A0 Code. $81D3 list (imm at $81BD):
  11 records + 00 00 -> $8201 Code.
- $824F..$8410: 27 NUL-terminated strings tile exactly; 21 used by the two lists. "PRESENTS" and
  the five ride names have no pointer anywhere in the ROM -> part of the pool, reach of those
  strings unreferenced (role still text by encoding and position).
- $84AE..$8592: 10 NEWS FLASH strings, each pointed to by a line record. $8592..$85BC: 10 records
  [strLo,strHi,ppuLo,ppuHi] (auxPtr imm at $8438-$843F); Menu_TypeNewsFlash stops at a 0 first
  byte ($85BA); $85BB (00) unread, kept with the terminator; Code at $85BC.
- 282..285 (08 04 04) after Menu_RideGameModes (lda $8105,x at $80FC, stageIndex 0..4): $04 is
  illegal, data between table and Code; generic "unread tail" only (medium).

## Placement lists / block maps / block defs (MENU-09..15, 40..48)
- BuildColumnBuffer ends a list at a record byte with bit 7; all lists end with $FF.
- Menu_PlacementLists $8DDE (lda $8DDE,x at $8D63): 20 words (ids 0, $0E..$13; 1..13 zero).
  Ends at the Observed title list $8E06.
- Lists: $8663 (1 record falling into $8666, 17 records, $FF $8699 -> Code $869A); $8730 (13 rec);
  $8802 (12); $88A1 (12); $8E0D (4); $8E1A (7, only via imm pair at $8C94 in the unreferenced
  helper $8C88 -> medium).
- Each text map follows its list and is pointed to by Menu_BlockDefs: $8758 [7x24] -> $8802,
  $8827 [6x20] -> $88A1, $88C6 [5x18] -> $8922. Lengths 2+h*w meet the next object exactly.
- Menu_BlockDefs $8E30 (imm pairs at $8960, $8BC4): 62 records; ids used 0..$3C; the table ends
  exactly at $8F28 = record 6's map pointer. $8F28 map [12x1] -> $8F36.
- Colour sets: pointer is $8F37 (imm pairs $8968, $8BCC) and LoadPlacedBlock reads cs*4+0..2.
  The 64 bytes $8F36..$8F76 are 16 records whose first byte is always $30 (backdrop), so the
  object starts at $8F36 (the pointer skips the backdrop byte). cs used 0..14; record 15 =
  30 30 30 30. Ends at Code $8F76.
- Block maps $900D..$949B: headers [h,w] chain 34 maps exactly; every BlockDefs pointer is a chain
  boundary; two maps have no pointer ($9145 1x1, $91C4 6x4) but are needed to keep the chain.
  The chain ends at sprite layout $949B.

## Objects (MENU-16..34)
- Menu_RunObjectState: lda $89EC,x at $89CE -> lists $8922 (type 0), $8A6D (1), $8AFD (2,3),
  $8B7E (4-7). Word counts from state domains: type 0 = 3 (states 0..2), cursor = 5 (state 4
  decrements to 3), types 2/3 and 4-7 = 4 (last state never advances). Each list ends at Code.
- Menu_BlankObjTemplate $8942 (imm at $8930): 16-byte template; $8952..$8955 three unread zeros;
  $8955 1-sprite layout -> $895C Code.
- Menu_SetObjectTables imm pairs: $89FE palettes ($8970), $8A1E layout ptrs ($8978), $89E4 OAM
  slots ($8980). Hit sizes lda $89FC,y/$89FD,y ($899E/$89A4). Spawn pointers lda $8A2E,y
  ($898F, $89B3) -> word $8A30; 8 spawn records (3*curSlot, limit 8; last type $FF) -> $8A48.
- $8ACE velocities ($8AA4), $8AF7 cursor rows ($8ADA; 5 used + unread $60 — data, not RTS,
  because it lies between two data tables), $8B27/$8B2F start X/Y ($8B15/$8B0F), $8B6E anim
  layout words ($8B61), $8BA5 key masks ($8B8D), $8BAD blank layout.
- Sprite layouts $949B..$9572: [count, ptr lo, ptr hi] + count*4. Bytes 1-2 of every layout
  (including $8955) equal L+3, i.e. a pointer to its own first record; DrawObjectSprites skips
  them. This explains the 2-byte unknown chunks 5405/5456. Chain ends at Menu_ChrRecords $9572.

## Unreferenced code (MENU-18, 25, 35..39)
- $8C46..$8D5E: helpers with two embedded 4-byte OAM records ($8D1F, $8D2F) read only by the
  adjacent copy loops ($8D15, $8D25). Instructions tile between RTSs, branches land on boundaries,
  external targets $EC7E RunChrLoader, $EADE WaitVblank, $E8DD DisableNmi, $8D6E
  Menu_DrawFullScreen are established entries; internal jsr $8C66 lands on an entry.
  Discriminating evidence: the same block exists relocated in bank 4 ($9E4C..; differences are
  only address operands and one immediate) where $9E68..$9F25 and $9F39.. are Code (Observed/
  Static); MMC1 write, rides add, score add, sprite-0 wait and scroll write bodies also Code in
  banks 6/8/11/12. No caller in bank 0/fixed bank -> static-only. $8D23 copy loop is medium
  (its bank-4 counterpart is also unknown).
- $8A5B..$8A6D despawn helper: JSRs to ParkObjectOffscreen/DrawObjectSprites, clears objType/
  objState, RTS; identical bytes are Code (Static) in bank 6 $873F. Unreferenced.
- $89C0 lone RTS after JMP $ECDB: same "4C DB EC 60" pattern in bank 6 (also unknown). Medium;
  alternative = 1 data byte (no consumer either way).

## Residuals
- None: all 3247 unknown bytes in banks 0/1 have a proposal. Weakest items (medium): MENU-03,
  MENU-18 (stray RTS), MENU-37 ($8D23 copy loop), MENU-40 ($8DCE table, index domain unknown,
  bounded by next object), MENU-43 ($8E1A list only via unreferenced code).

## Not settled (semantics only, no classification impact)
- Meaning of $8DCE values and of the $8D1F/$8D2F OAM records; why record 1 of Menu_ChrRecords
  overruns; purpose of the 3 zero bytes after the blank template.
