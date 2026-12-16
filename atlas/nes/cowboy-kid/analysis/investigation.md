# Investigation ledger

## Round 1 disassembly (2026-11-29)

### Method summary
- Hardware context: MMC3 PRG mode 0 throughout (every $8000 bank-select write in code uses
  $80-$87 or $00; bit 6 never set), so $C000-$DFFF = PRG bank 30 and $E000-$FFFF = PRG bank 31
  are fixed; $8000/$A000 are switchable. Every observed execution context (all merged
  scenarios) keeps banks 30/31 fixed; runs violating this (crash in S12) were discarded.
- Bank-pair contract: fixed routine $D2F9 (A=n) selects R6=2n, R7=2n+1; $D27B (A=b) selects
  R6=b, R7=b+1; $D2A3/$D2B0 set single slots. All observed code in switchable banks ran with
  even bank at $8000 and odd bank at $A000.
- Static recursive descent (local script, toolkit decoder re-validates every code region
  through map.load/map.validate): roots = RESET $FFB0, NMI $C009, IRQ $C006, the 92-entry
  JMP vector table $C000-$C113, every observed instruction (with its observed slot bank),
  bank-start JMP vector tables (banks 16/18/24/26/28), the 36-entry far-call table $EA52
  (dispatcher $EA0F: pair from table, word from $8000+2*idx(+1), JSR via RAM stub $008B),
  code-consumed dispatch tables (`lda tbl,x/y; sta $8C; lda tbl+1; sta $8D; jmp $008B`)
  in banks 18, 23, 24/25, 27, 28 and inline tables after JSR $BAD8 (bank 17 pop-return
  dispatcher). Fixed-bank JSR/JMP into $8000-$BFFF is followed only when the immediately
  preceding `lda #n; jsr $D2F9` (or $D27B) fixes the pair. Paths are discarded at illegal
  opcodes/BRK; always-taken branches (known flags after clc/sec/lda #imm or a preceding
  opposite branch) and stack-popping callees stop fallthrough. Result: 0 illegal-opcode
  conflicts; every observed instruction start agrees with the static instruction grid.
- Toolkit `analysis.discover_context` was not usable for whole-routine recovery (TK-002).

### Data classification
- Header (16 B) Data; CHR ROM (262144 B) Image (not CPU-addressable).
- Fixed-bank tables read by code (abs/abs,x/abs,y operands) bounded by code: e.g. $C6B6,
  $CAC8, $E2E4, $E956, $EA52 (far-call table), $ECB5, $EDE0, $EEE8, $F454, $FDA3; FF fill
  $FF64-$FFAF; $00 x8 at $FFF2; CPU vectors $FFFA-$FFFF.
- Dispatch/jump-address tables: extents bounded by first invalid entry or by the lowest
  target address (table immediately followed by its first handler); null entries allowed.
- "Data banks": PRG banks 0-9, 11, 13, 14, 15 and 20 (bank 20 except its $8038 JMP stub).
  No instruction fetch observed in any scenario; no static path enters them; even banks
  start with 16-bit pointer tables into their own window; area loader reads $8000/$8001/
  $8034 of the $9A-selected pair ($9A observed 0,2,3,4 -> banks 0/1, 4/5, 6/7, 8/9); linear
  decode illegal/BRK density 49-73%. Code-like islands (clean decode >=16 B with RTS or
  JSR/JMP into ROM and >=6 distinct opcodes) were excluded and left unknown.
- Generic data rule R6 (all PRG gaps >= 32 B after island exclusion with >= 35% illegal/BRK
  decode units): pointer+record tables, sprite/metasprite lists ($FF $FF terminators),
  tile maps. Format/consumer not established for most; evidence text says so.
- Data referenced by code inside executed banks: whole gap minus code-like islands.

### Residual unknown (2.9 KB at checkpoint) and why
- Fixed bank 30 unreferenced code-like fragments: $CB82 (lda #9/clc/rts), $CD92, $CE59-$CE7F
  (five 6-byte stubs), $CEB3, $CF0A, $D47C (165 B), $D668 (58 B); bank 31 $ECE2, $F707.
  Clean RTS-terminated decodes but no JSR/JMP/pointer reference anywhere in PRG (raw search
  for $20/$4C + address found none). Left unknown: no structural entry evidence (lead L001).
- Switchable-bank code-like islands with no known entry, e.g. bank 18 $8020 (224 B, words
  point inside the span), $8995, bank 19 $A193 (305 B), bank 16 $8944.., bank 26 $8DF2,
  bank 28 $8102 and small stubs; also small residues in data banks (islands). Lead L002.

### Rejected / not used
- Coverage from the area-$01 warp from the fresh-start snapshot (crash; PRG mode changed).
- Coverage from the first warp batch (lost when the local RPC proxy crashed; no evidence used).

### Reachability notes
- Static code is not claimed reachable; Observed provenance only where opcode fetches were
  traced. Observed coverage includes artificial (RAM-warp) scenarios S04-S11: these establish
  execution in that artificial state, not natural reachability.

## Round 2 disassembly (pass-002)

### Review of redirect r01-a proposals
- Re-checked analysis/redirect/r01-a/proposals.json with tools/checkprop.py (exact partition of
  the 2934 unknown bytes; legal decode; no overrun; every branch/JSR/JMP target in classified
  or proposed code) and read decode listings of every code proposal with surrounding bytes.
- Structural evidence (ledger.md A/B) accepted: sibling contracts (PPUMASK stubs, DisableNmi,
  inverse coordinate helper, QueueVramRows alternate entry, FarCall $12 stub), adjacent-table
  consumers with exact index domains, byte-identical copies of classified code, L008 RTS-table
  dispatch. Reachability recorded separately: none claimed except L008.
- Weak stubs: $CB82 (30), $B3A8 (17), $B9BD (17) accepted as code (conf 0.6; coherent
  multi-instruction sequences with neighbour contracts in dense code). 18:$992F (single RTS
  bypassed by `jmp $9930`) rejected as code under the "unreferenced return opcode" rule and
  classified as 1-byte generic data; competing interpretation (dead RTS) recorded, harmless
  either way for rebuilding.
- Data: ledger-B consumer-extent tables kept their specific role in region comments;
  ledger-C ranges annotated as generic data with the visible-content rationale; no table
  layout claimed where extent evidence is missing (e.g. 21:$ACA8 starts mid-word).
- Result: 0 unknown bytes. Checkpoint pass-002 verified byte-identical.

### Still open (not classification blockers)
- Natural reachability of the unreferenced library helpers (30:$D47C.., flip-helper copies, etc.).
- L004 final boss / ending: boss-start contract in area $83 (entry $A8) unknown (S19).

## Round 3 disassembly (pass-003)

### L013 artificial-scenario execution evidence
- Source: analysis/redirect/r02-a/scratch/cov2.json per_run offsets (R1-R7), plus the round-3
  arena coverage analysis/round-03/scratch/cov_st{1,3,4}arena.json. Each executed offset was
  mapped onto maps/current.json (tools: analysis/round-03/tools/l013.py; result list
  analysis/round-03/l013-regions.json).
- No executed offset lies outside a Code region, so there is no contradiction. None lies in the
  confidence-0.6 stubs.
- 238 Static code regions had fetches. The 219 regions listed by r02-a were all covered. Five
  more had been fetched in the r02-a runs but were also in r01 coverage. Fourteen were fetched
  only in the round-3 arena runs.
- Each of these regions got an appended evidence note (" | Round-3 L013 note: ..."). The note
  names the runs and says the observation was made in artificial state.
- Provenance stays Static. Earlier rounds sometimes used Observed for artificial warps. Here I
  kept Static, so that the provenance field does not suggest natural reachability and the
  map/commentary sync stays annotation-only.

### L011 boss arenas (stages 2, 4, 5)
- Exit record layout: SearchAreaExit (28:$86C4) reads cellA, cellB, flags, then the entry.
  EntryPointId $E6 = flags & $3F and AreaEntryId = the entry byte. Mode 0 uses 6-byte records
  and mode 1 uses 4-byte records (FindExitRecordsForPage).
- Records found statically by scanning StageExitTables ($AF2B by StageNumber, banks 28/29):
  - stage 1: $3D, flags $1A
  - stage 3: rec $B54A, cells $18/$19, flags $17, entry $52
  - stage 4: rec $B741, flags $26, entry $68

  RB2 (r02-a) had used $E6=0, which explains its hang.
- Results: S25, S26 and S27 (analysis/scenarios.json).
- Stage-5 arena ($3C): the fight did not start. The dialogue invites the player into a tent,
  and the entry contract for the tent was not investigated. This is deferred; it has no
  classification impact.
- Not pursued: the natural pitfall-off trigger (SeqTimer bit 4). Boss8 was already
  exercised (S22).

## Round 4 disassembly (pass-004)

### L014 event-script blocks (verified, narrowed)
- Re-checked independently with analysis/round-04/tools/l014check.py (ROM read-only; re-derives
  pair/base from ObjectPairTable 31:$ECB5, then word[base] and word[base+1] of the pair $8000 table).
- Consumer contract (commentary source): LookupEventScriptPtr indexes word[base] by
  AreaEventScript; RunEventScript reads the script via ReadObjectDataByte (pair mapped) and stops
  at a $FF command byte. LookupTextScriptPtr reads word[base+1].
- Independent constraints for entries 2, 3, 4 and 7, all satisfied:
  1. the lowest of the 16 pointer targets is exactly the table end (table + 32);
  2. every other distinct start is preceded by $FF;
  3. the first $FF after the last start is the byte just before the text-script table;
  4. the whole block lies in one 8 KiB bank.
  Null words: entry 2 word 2 and entry 7 word 8. All other targets fall inside the block.
- Accepted: a pointer table (32 B) and a contiguous script block for each entry. Script-internal
  ends are inferred from contiguity. A $FF inside arguments is not excluded, but it does not
  affect the block bounds.
- Narrowed: for the text-script tables only the start is claimed. Their length depends on the
  $04E2 index range, which is unknown. Some words point to shared text outside the block
  ($BC77, $99D3), so "lowest target = table end" is only an observation.
- No map names were added. Data regions cannot carry CPU views, so the generator would emit a
  name without a CPU .org. Also, commentary already defines Stage8EventScriptPtrs and
  Stage8EventScripts in its source. Suggested names are recorded in the region comments, and
  commentary applies them.
- Rejected/unchanged: entries 0, 1, 5, 6, 8 and 9 (r03-a: null/odd words, gaps, or $FF inside
  arguments).

### L015 item 4 (verified)
- cov_s5a.json (r03-a run s5a, artificial stage-5 arena warp) has 8545 executed offsets, 0 of
  them outside Code.
- Six Static Code regions with fetches had no L013 note:
  - 1364 (31:$C0F3)
  - 390 (22:$8DE1 Boss5Update, 140 offsets)
  - 1639 ($F057)
  - 333 (19:$B637)
  - 1428 ($CBB0)
  - 1503 ($D8A1)
- A " | Round-4 L015 note" was appended to each of them. Provenance stays Static.

### Gameplay
- No new play this pass. Classification was already 100% and the pass was annotation-only.
- The remaining unvisited real-room bosses (stages 3/6/7) do not touch any open structural
  question. The redirect has a general recipe for them (door warp + matching exit record via
  $D3/$D4). This is deferred, not unavailable.

## Round 5 disassembly (pass-005)

### L016: text-script pointer tables and text strings (verified, applied)
- Re-ran analysis/redirect/r04-a/tools/textext.py. For all four entries, A is true,
  B ids_over is empty, the decode has no unknown commands, and C has no gaps.
- Independent additions (analysis/round-05/tools/l016check.py):
  - Every one of the N words of each table points to a $80-preceded string start, or to the
    table end.
  - The other $04E2 writers were checked. EvtCmd_D6 loads values up to $16 from
    EntryActorTable pairs, so it could break constraint B, but D6 does not occur in the
    decoded scripts of entries 2/3/4/7. EndStageToSelect writes 0. F2 does not occur either.
  - TypeTextStep was confirmed in source: $80 ends a string.
  - $BF8A-$BFFF is a uniform $FF run.
  - 16:$99D3 is preceded by $80, ends at the first $80 after 12 bytes, and is byte-identical
    to 3:$BC77-$BC82.
- Accepted in full. The claim was extended by carving out the shared string 16:$99D3-$99DE,
  because its start is a table target and its end is the TypeTextStep terminator. The
  surrounding bytes of region 112 stay generic, and no block structure is claimed for them.
- Kept generic: the rest of region 113 from $A2EE and of region 116 from $AE35. Entry-7 ids
  $0D, $0E, $17 and $18 are not used by the bounded scripts, but A and C bound the table.
- Not done: entries 0, 1, 5, 6, 8 and 9. They are low prospect: there are null or odd words,
  so A is unavailable, and the gain would be labels only. Deferred as in r04-a.

### ExitSearchMode / 4-byte exit records (re-checked; for commentary)
- In SearchAreaExit, when ExitSearchMode != 0 the code stores AreaSpawnListId = $FF and
  AreaEntryMode = 2.
- ReadAreaEventAndSpawnList branches away when AreaEntryMode == 2, before the record reads.
- So bytes 4/5 of 4-byte exit records are not read on the normal SearchAreaExit path.
- Only EvtCmd_F2_TakeExit (TransitionMode1, mode 1, first record of the page) could read
  +4/+5 under that layout. F2 does not occur in the bounded scripts of entries 2/3/4/7.
- Source: r04-a. Re-checked against the pass-004 reading source.

## Round 6 disassembly (pass-006)

### L017: event-script/text extents of entries 0, 1, 5, 6, 8, 9, 10 and 11 (verified, applied)
- Re-ran the r05-a tools: blockext2.py (entries 0 1 5 6 9 10), blockext2.py with POS14=1
  (entry 8) and stagemap.py. Their outputs are identical to the saved blockext2.json,
  blockext2_e8.json and stagemap.json.
- Handler facts re-read in the pass-005 reading source (commentary/source/game.asm):
  - EvtCmd_E7_Purchase reads sel, then either posA or posB, but only for sel 0-3. All the E7
    selectors in these scripts are 0-3.
  - EvtCmd_E8 and EvtCmd_FA each read one argument.
  - EvtCmd_DF writes AreaEventScript and EventScriptActive. RunEventScript continues the
    current script only for value 2; value 1 restarts through StartAreaEventScript; other
    values stop. So DF id,x with x != 2 ends the current script.
  - PlayersSelectButtons_Loop stores CutsceneScriptPos $14 (AreaMusicOrKind 9, B button).
  - DrawStageMapText: records are 3 bytes, $FE skips one byte, $FF ends a list, and the
    text-pointer table $877B is hard-wired.
  - EntryActorTable (28:$9100) ids are 7-10, 12-14 and 16-22 (fallback $C9). They cover every
    entry-8 id not used by the scripts except $2C.
  - D7, EF, DB, F0 and F1 argument counts were spot-checked against the r04-a length table.
- Independent re-check (analysis/round-06/tools/l017check.py). It has its own byte-coverage
  walker, $80 string splitter and pointer-table length rule, and takes the proposed physical
  ranges from leads.json. Results:
  - Each N gives a table end equal to the first script.
  - The decoded scripts cover each script range exactly, except the three single $FF bytes
    after a halting DF (16:$9AAB, 16:$9ABD, 17:$A463). These are inside the block and would
    end the script if it were resumed.
  - Text tables: the lowest forward target equals the table end. String starts equal the
    in-block targets, the last byte is $80, and the MessageId domain is within 0..N-1.
    Out-of-block words point only to 16:$99D3.
  - Entry 11: the union of list text numbers and script ids is 0..12.
  - No Code region overlaps a proposed range.
  - 16:$9775-17:$B25A is tiled with no gap by the L017 regions and the L014/L016 regions.
- Decision: accepted in full; no extent narrowed.
  - Presentation choice: 16:$99D3 (region 1906) is kept as its own region, described as
    stage-1 message 3 (shared by stages 2/5/6/8 and entry 9). Stage1TextStrings is therefore
    split into 1911 (part 1) and 1907 (part 2).
- Kept generic, with no structure claimed: 16:$9429-$9774 (112), 15:$A159-$AE5D (88),
  15:$B69C-$BFFF (1931, starts with a word list) and 12:$88CB-$8A54 (1935).
- Caveat for commentary: D6's no-match fallback $C9 exceeds the interior text table. The
  scripts do not reach that path.
- Reachability is not claimed beyond earlier scenarios. The structure is static.
