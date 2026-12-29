# Investigation ledger

Current map: pass-006 (100.00% classified, 0 bytes unknown, 2239 regions, 2118 labels). The sections are a log in time order. Names and counts in a section are those of its pass; where a later pass made a statement wrong, the line says so.

## Round 1 disassembly
- Method: recursive static tracer with bank-pair state, reviewed dispatch counts (tools/dispatch.json), walkers for sound, VRAM scripts, levels, metasprites and animations (tools/formats.py), hand tables with located readers (tools/datadefs.py). The walkers tile their ranges without conflict.
- Check: 13,121 observed opcodes (13,351 since pass-002, with the same result), none outside a static instruction start. This is evidence of consistency, not proof for unexecuted code.
- Correction: $05A6/$05A7 was first read as boss life. It indexes the metasprite property table, so it is the player's pose. Earlier "life" readings and the label at 9:AB3B were wrong and are replaced. Object life is $06F0,X.
- Correction: $58 is also a scene counter in stages $0E and $13, so it does not by itself mean a boss was defeated.

## Weakest evidence (all classified; reopen on contrary evidence; pass-001 counts, later ones in brackets)
- 657 code bytes [648 in 40 regions since pass-002] in fragments with no caller found; classified from clean decode between flow ends (tools/dispatch.json, "uncalled"). 
- 557 bytes of metasprite offset lists and 21 bytes of sound-sequence format with no reference found.
- 4,172 data bytes [3,779 since pass-002, not counting the 557 above] without a direct absolute reader; reached through computed pointers or bounded by neighbours.
- CHR bank roles come from bank selection and visual inspection; no claim is made for individual unused tiles.
- 40,512 of 53,736 code bytes [40,255 of 53,748 since pass-002] are Static only: decoded from control flow, not seen executing.

## Open questions
- Real purpose of state $20/$21, a leftover ending-like state; no caller found.
- Answered in round 2 redirect: the stage-specific shop tile of stage $07 sells a life refill for 30 gold, as table $0C:9DF9 says.

## Round 1 redirect: is the classification right?
Attempt: analysis/redirect/round-1-integrity/. Scripts: integrity.py, pointers.py, inline.py, heads.py, hidden.py, xram.py (static), rt.py (runs), propose.py and dryrun.py (proposal). The map was not changed.

| check | hits | true errors |
|---|---|---|
| Code regions decode exactly, official opcodes only | 0 | 0 |
| 13,121 observed opcodes on a Code instruction start | 0 off | 0 |
| Branch, JMP and JSR targets on an instruction start | 0 off | 0 |
| Code running into data | 38 | 0: 36 inline-data calls, 2 always-taken branches |
| Dispatch entries on an instruction start | 1 off | 0: state $08, palette data |
| Code without inbound reference | 78 | 0 wrong kind: 25 jump-table slots, 10 returns after inline words, 30 uncalled entries, 13 single returns after a jump; all read |
| Absolute data operand inside Code | 9 | 1: $0E:CCF3; others are index bases, mapper writes or another bank |
| Calls to the 9 return-address routines followed by data | 36 of 36 | 0 |
| Jump or call bytes at a data region edge | 1 | 1: $06:8079 |
| Data region whose first byte no reader covers | 5 | 1: $02:9F7F |
| Data decoding as a routine (strict / relaxed) | 4 / 86 | 0: tiles, attributes, music, records |

- New: ReplacementMetatiles (named IntactMetatiles since pass-002, for example AreaA_IntactMetatiles) holds the look of an intact tile; the id in the map is the broken look. $0540 bits start at one and are cleared by breaking.
- New: bank $09 spawn data tiles $AFB1-$BE43 exactly as 12 header tables, 12 point arrays and 8 room maps.
- Uncalled code (657 bytes, 37 regions): code is supported for all; no caller is known, except that $06:859A-85D7 is called through $06:8079.
- Unreferenced data (578 bytes): data is supported; no reader is known.
- 4,172 bytes without a direct reader: data is supported. All have a named computed-pointer reader or an inline pointer, except the padding and header bytes, the bank id bytes, JMP $0000 slots, $0F:E27C and the fragment $00:9872.
- Boss D: the earlier watch was too short. UpdateBossEnd works as read.
- Effects $15/$17 and BGM $0B: no gameplay writer; both TEST MODE pages reach them (numbers up to $40 and $10).
- $6E: read twice by the NMI, no writer except memory clears. $05E6/$05E7: written once at $0F:E3EC/$E3F1, no reader. This is a static result.
- Limit: the toolkit's aggregate trace gives opcodes only, so observed data reads were not compared with the map.

## Round 2 disassembly: review of the redirect leads
Attempt: analysis/disassembly/round-2/ (review.py: parsers written for this check; changes.py: difference from pass-001; vv.py: listing). Result per lead: analysis/leads.json.

- Null slots: code. Opcode and position on the jump-table grid decide, not decoding alone. Applied to all four slots; bank-id zero bytes and look-alikes in level data and tiles stay data.
- $02:9F7F: code. Table base, routine end, the value and twelve equal cases agree. Weak point: it is one byte that nothing reaches.
- Names follow their parents: the step labels of the staff roll and the skyline ending were swapped as well. Fixed.
- $03:BA7A: green for normal gravity, blue for reversed gravity, red while jumps reverse gravity ($08:9C99 tests colour $05). The commentary text says something else.
- $09:AC3E: five beam places and one launch order, not four places and four orders.
- Corrections to earlier notes: the red room colour does not mean reversed gravity; terrain lists hold X before Y.

Remaining weak evidence: 648 code bytes in 40 regions without a caller (now including the four null slots; $06:859A left the group), 578 data bytes without a reader. Not repeated here; see round 1.

## Round 2 disassembly, second batch: names from the commentary
Attempt: analysis/disassembly/round-2-names/. Match by physical start only. positions.py assembles the commentary source with debug information (the image equals the ROM) and takes each label's file offset from there; make_names.py writes the name list; compare.py checks the result.

- No unit starts at a different byte than its region. Where the source has only a local label or none at a region start (continuations of a routine, inline words), no name was taken.
- One source name sits one byte before its table ($02:9F7F) and was not used.
- Level and spawn names agree with the area table at $0E:DF57 for 89 of 104 regions. The other 15 are explained: the last area has no index of its own, and the boss rooms are stages of their own.
- Read sample: 151 code regions, only the beginning of the longer ones (analysis/disassembly/round-2-names/sample-read.txt). Wrong: $03:B5FB (template in Y, not A). Words for what a sprite, sound or CHR sheet looks or sounds like come from the commentary and were not checked again.
- RAM names in the copied comments carry their address, for example ObjAngle ($0610).

## Round 2 redirect: names, two bug tests and the integrity checks again
Attempt: analysis/redirect/round-2-review/. Input pass-003. The map was not changed.

| check | round 1 | pass-003 | true errors |
|---|---|---|---|
| Code decodes exactly, official opcodes only | 0 | 0 | 0 |
| 13,351 observed opcodes on a Code instruction start | 0 off | 0 off | 0 |
| Branch, JMP and JSR targets on an instruction start | 0 off | 4 off | 0: the four null slots, JMP $0000 |
| Code running into data | 38 | 39 | 0: new is $0E:CCF1, always taken |
| Dispatch entries on an instruction start | 1 off | 1 off | 0: state $08 |
| Code without inbound reference | 78 | 79 | 0: $06:859A left, $02:9F7F and $06:8079 came |
| Absolute data operand inside Code | 9 | 8 | 0: $0E:CCF3 left |
| Inline-data calls followed by data | 36 of 36 | 36 of 36 | 0 |
| Jump or call bytes at a data region edge | 1 | 0 | 0 |
| Data region whose first byte no reader covers | 5 | 4 | 0: $02:9F7F left |
| Data decoding as a routine (strict / relaxed) | 4 / 86 | 4 / 86 | 0: strict hits at the same places, relaxed count equal |

- Names: 52 map labels differ from the source, not 49; three CHR blocks were missing from the list. Decision for each: sync.json. CHR $11:A000 has a wrong name in both places: bank $08 is selected only for the area selection page.
- Metatile bits: stage load fills $0540-$055F with $FF ($0F:E4AB), breaking a tile clears its bit. "Intact" is right, "changed" is the opposite.
- State $12 is entered only by Start on the title ($0E:CD7D). The game-over run went through $14, $15, $47, $19.
- $02:8699 and $06:84D6 hang the game when all sixteen shot slots are busy. Both were forced; natural samples used at most 5 slots.
- $0E:CB50 is read past its end in every boss fight. The bytes behind it are executed code, so bounds and kind stand.
- Uncalled code, new argument: 225 of 226 memory operands are also used by reachable code, all 93 control targets are instruction starts, and all 14 one-byte gaps behind a flow end hold $60.
- Correction during the work: the step field of behaviour $3F is a word offset. Step $16 is the drip, step $2C the ember spawner. A first run with $16 tested the wrong object and was discarded.

## Round 3 disassembly: label sync
Attempt: analysis/disassembly/round-3-sync/. All 52 names of sync.json were compared with the code, data or tiles; no name was rejected.

- CHR $11:A000: the page was run. Its heading reads STAGE SELECT, although the letters in the tiles (S T A G E L C R) would also give STAGE CLEAR; the R is not used there. The pictures of areas A to E come from this block too.
- CHR $11:B000: "explosion and rubble shapes" was wrong. Read as 8x16 sprites, through all 66 metasprite records that select the block, it holds the hero statue, flames and debris of the introduction, the warp-out figure, READY? GO!! and a man walking and falling. The last figure is the unmasked last boss (see the CHR check below).
- CHR $12:8000: no area picture is stored here. The picture records use tiles $01-$77 (bank $08) and $80-$B7 (bank $5E).
- CHR bank $5E: a picture of the last area (a rocket), not the hero statue. No metasprite record selects the bank.
- Lesson: sprite blocks viewed as 8x8 tiles in a contact sheet mislead. The CHR check below repeats this for every block.

## Round 3 disassembly, second batch: all CHR blocks
Attempt: analysis/disassembly/round-3-chr/. All 87 CHR regions were drawn and compared with their users: bank writes in code, stage records, the five animation tables, object definitions and raw-tile draws.

- Banks $22-$2E: no conveyor. Floors that move the player exist only in stages $03, $09 and $12, which use bank $32. The four phases show flames, gear wheels and a large valve wheel.
- Bank $70: the machine that throws drones, not a wreck. It is loaded in the stages that place this object, except in the last area.
- Bank $74: the water splash, not flames. It is loaded in stages $05, $06 and $11.
- Bank $77: the gunner of the wall openings; no hatch is drawn. Bank $7A: an explosion, no splash.
- Banks $1A and $1E: a cheering crowd and a fire in two phases, no water. The routine at $0F:E20F was named after water too.
- Bank $0F: the unmasked last boss (object animations $52-$55 and $5A).
- Metasprites with bank 0 keep the bank that is loaded. Their look depends on the stage; loaded.py draws them with every candidate.
- Not settled: the standing figure in bank $63 has no known user. The evidence text of bank $04 names the ending as a user; only $0E:CCAE selects it. Evidence texts were left alone in this batch; corrected in round 4.

## Round 4 disassembly: commentary's sync list
Attempt: analysis/disassembly/round-4-sync/. All 30 labels and 148 of the 149 comments of commentary/tools/map-sync.json were compared with the code, tables or pictures (listing.py, xref.py). No label was rejected; two comments were wrong and are corrected.

- $08:88F6: the grenade blast stops hostile shots too. $0D:A52B makes the test for all four weapon slots, and the blast's three pictures have damage 1 in the table at $08:8A19. With the suit only the punch slot is tested.
- $09:A109: map row 4 of area A is not empty. The room map and the spawn map both have the shaft room in column 1; only the columns to its right are empty.
- Thirteen new comments named RAM without an address. The map has no RAM symbols, so the address was added, as in all other map comments.
- $0E:C605 to $C6E4: confirmed as the entry to an area's second part. State $35 is set at five places, all in the ToSecondPart routines of areas A to E.
- $0D:AF51, $0E:C1FB, $0F:F785 and $0F:FB44: the new comments agree with the operands; the old ones did not or said too little.
- Not repeated: the emulator runs behind statements about looks (introduction, entrances of bosses E and F, wiped credits, gravity at the top of a jump). The code does not contradict them. The ending pictures were compared with the round-3 frames.
- $08:889C is only a continuation text and follows its parent's new name.
