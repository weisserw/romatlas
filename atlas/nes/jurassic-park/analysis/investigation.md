# Investigation ledger

## Round 1 disassembly

### Banking contract
Reset sets MMC3 with $8000 bit 6 clear. $C0B6 (A=n) maps PRG banks 2n/2n+1 at $8000/$A000; banks 14/15 stay at $C000/$E000.
Each physical bank therefore has one CPU address. $C0B6 saves A in $0326 and trampolines $D1CA-$D4xx save/restore it.

### Control-flow tables (extent evidence)
- $83D0 bank 4, 81 entity types; the first target $8472 is the end of the table. Sweep of types 1-80 dispatched every handler tried.
- $AF5F bank 11, 24 entries; first target $AF8F equals the table end. $AB8B, 4 entries, indexed by $0584 (0-3).
- $82C0 bank 12, 7 title states; first target $82CE equals the table end. $85ED, 3 used entries.
- $8014/$801C bank 10: 8 sprite renderers. Music tables $8BB5-$8BCA, $8B93-$8BB3, $8659.
- IRQ/NMI handlers go through ($000C)/($000E); targets come from immediate pairs stored to $0C/$0E/$11.

### Data formats
- LZ ($D453): bit 0 = 8-bit literal; 1,0 = copy 2; 1,1 + 3 bits = copy 3-9, or 8 bits + 9, zero ends. 10-bit distance. 26 maps and all metatile sets decode and abut their neighbours.
- Area header tables in bank 11 ($BB2F-$BC8A), 26 areas; exits at $BCD6 (target, lock flag, x, y; target $FF falls back to another path).
- Lock flag byte indexes $07AB; $FF means unlocked. Checked live: 9->21 failed with $07AB=0 and worked with $07AB=1.
- $E6AA: 22 (type,parameter) game steps; $E6D7: step to continue from.
- PCM at bank 8 $804F runs to $A3B7; DPCM samples run from $E700 to $FFB0.
- Music command $90 jumps to native code embedded in pattern data at $A6F2 and $AFB4.

### Remaining unknowns
0x04711 and 0x09bb1. No branch, table or data reference targets either. An empty stub and a stray byte both fit, and a lone RTS is not enough evidence under evidence-policy.md.
Compare $8AB0/$8B26, classified as code because the same "jmp over rts" idiom occurs in two parallel routines.

### Judgements worth reviewing
- Orphan routines (D1-003) rest on structure only, confidence 0.8.
- Unreferenced generic data was checked by a bounded decode scan (tools/orphans.py), which is a heuristic.
- Table extents for consumer-anchored tables run to the next proven object; the last entries may be unrelated data.

## Round 1 redirect (attempt r1-a1)

Input: `round1-disassembly`. Map, state and commentary were not changed. Scripts, logs and proposals: `analysis/redirect/r1-a1/`.

### Lone $60 bytes: $8701 (0x04711), $9BA1 (0x09bb1), pair 5 $AB93 (0x16ba3)
- Census (gaps.py, rts.py): these are the only unreferenced one-byte runs between proven code. All three are $60.
- Two more unreferenced lone RTS are already Code ($8AB0, $8B26). $8472 and $AF8F have the $AB93 layout (RTS right after a jump table) and are referenced.
- Nothing targets the three bytes: no branch, call, table word, immediate pointer, PHA/RTS dispatch or direct read. LZ padding is $00 and even-aligned, so padding does not explain them.
- Proposal P1 treats all three as unreached Code. It is an inference (about 0.8), not proof.

### Corrected premises
- C1-003: the "period table" is 98 period words ($8A91-$8B54), 6 unexplained bytes ($8B55-$8B5A), the ASCII driver signature ($8B5B-$8B8D) and 5 zeros.
- $A000, $C000 and $E000 regions cite MMC3 register writes as data reads. $AB8B is the ammunition fire table. $E4DE is an exact copy of area 0's palette (pair 0 $A4B4).
- $801C/$8024 in pair 5 are two tables, not one.
- Terrain $50 is open on the ground and blocked in the air ($B900). The commentary says the reverse at `@lowObstacle` and pair 5 $B8BC; the bot walked through it.
- $038D is the player's map row, compared with ConsoleRows $A55D in the lab (area 8). It is not a gate card. D1-006 had this wrong.

### Code without a caller, data without a reader
- 177 instructions depend on the 15 orphan roots. No call, jump or pointer names a root, except the uncalled trampoline $D3A6 -> $80B3. They share live RAM and I/O (only $17 in WaitNewFrame is their own), so the code classification stands.
- $CFFC (25 bytes) and ShapeHeights still have no reader.

### Reachability
- Draw6x4 ($8E5F) is naturally selected: area 7 row triggers create Stegosaur and Dimetrodon, size class 6. 525 of 551 opcodes ran.
- With these traces and the terminal gate screen, 13672 of 17355 opcodes (78.8%) have been fetched, up from 74.7%. analysis/observed.json was not changed; the additions are cov_*.json in the attempt directory.
- FloatingHazard (type $1B) has no spawn record, trigger or writer that yields it.

### Rejection review of the residuals
| Claim | Decisive evidence and its scope | Combined constraints | Strongest rival | Outcome |
|---|---|---|---|---|
| Three lone $60 are RTS | No reference: rules out a known entry, not the RTS role | One-byte size, same value 3/3, code on both sides or a table before, two accepted twins, no padding of that value | One-byte constants or assembler leftovers that happen to be $60 | Proposal P1. The policy says a lone return opcode is not enough; the case rests on the population. If a reviewer finds that insufficient, keep all three unknown. No further ROM test is known. |
| 15 orphan roots are data | Complete control flow and live-RAM use contradict it | No caller either | Leftover routines, which are still code | Keep Code, unreached |
| $CFFC-$D014 has a role | No reader in code or pointer tables | A rising 0-$18 ramp, not instructions | Unused table | Keep generic Data |
| $8B55-$8B5A are periods | $19,$8E,$04,$07,$02,$04 do not continue the falling period series; no index reaches them | Sits between the periods and the signature | Unused constants | Generic Data (P4) |

## Round 2 disassembly: decision on the lone $60 bytes (P1)

Decision: P1 rejected for all three. $8701 (0x04711) and $9BA1 (0x09bb1) stay unknown. $AB93 (0x16ba3) changes from Data to unknown.
An unused RTS remains the most likely reading, but it rests on the opcode value plus missing references. evidence-policy.md does not accept that. Measurements: `python3 tools/lone_returns.py`.

### Are $8AB0 and $8B26 the same situation?
No. A `jmp` ($8AAD, $8B23) in the preceding handler skips each of them, so an encoded operand fixes both bounds.
- The ROM has 78 `jmp` that skip 1-16 bytes. The other 76 skip only code. The two other one-byte cases ($AC4D, $AE52) are RTS reached by branches.
- The other 35 entity init handlers with a separate update handler fall through into it after `inc $03DA,x`. Only these two have `jmp` + $60, and their code is near-identical, so they count as one case, not two.
- They stay Code (0.8, unreached). Their evidence no longer cites each other.
- No jump skips the three P1 bytes, so this argument does not carry over. Calling all five one idiom reused the opcode as its own proof.

### Site by site
| Byte | What fixes the bounds | Test for RTS | Result |
|---|---|---|---|
| $8701 | RTS at $8700, routine $8702 | A separate RTS after an RTS is proven in two places ($8E4A, $B922), both by branches. No branch or table names $8701 | unknown |
| $9BA1 | RTS at $9BA0, entity handler $9BA2 | Same. The routine at $9C87 has the same ending with no extra byte | unknown |
| $AB93 | end of table $AB8B, handler $AB94 | $8472 and $AF8F are empty handlers named by their own tables (7 and 2 entries). The three tables without such an entry ($82C0, $85ED, $8659) have no RTS after them. No $AB8B entry names $AB93, so the layouts predict no stub here | unknown |

### Is generic data better supported?
No. $60 is not visibly non-instruction content, nothing reads the bytes, and the shortest proven data run between code is 4 bytes. The old Data entry for $AB93 cited only that traversal did not reach it, which proves nothing. WeaponIndex is 0-3, so the $AB8B reads stop at $AB92.

### What would overturn this
- For code: a branch, table word or built pointer to one of the bytes, or another build or a related Ocean game in which the same byte is a referenced return.
- For data: a read that reaches the byte.
Counting more returns in this ROM would not help.

### Proposal review
- The music split was rerun and gives the same 300 objects. The 17 command lengths agree with the handler code. "Tile exactly" was too strong: 14 objects have unread trailing bytes, SfxInstruments is a separate table, and MusicPattern10 shares its tail with MusicPattern11.
- P14: the label UnusedPalette claimed non-use; it is now MainGatePaletteCopy.
- ShapeHeights remains an inference: seven of eight values match and nothing reads it.

## Round 2 redirect (attempt r2-a1)

Input: `round2-disassembly`. Map, state, input and commentary were not changed. Files: `analysis/redirect/r2-a1/`.

### C2-001: bomb in the player's own area
Confirmed at runtime (be_b.log; an open-loop replay agrees). At the explosion health goes 255 -> 0 while lives stay at 2. 31 frames later mission 3 starts again in area 3, with its eggs and access flags reset, and health still 0. The first hit then costs a life.
If the player is invulnerable at that moment, KillPlayer does nothing: the mission restarts with his health unchanged (be_a.log). The runs wrote no RAM; their start snapshot came from play with health held at 255.

### Values that cannot occur
Each result comes from listing every decoded writer (domains.py, refs.py). They assume no stray write outside these variables.
- Spawn-state bit 6: the writers store 0, $1F, $20 or $80, count down below $20, or clear bit 7. Bit 6 is never set.
- CullRemoves: DrawEntities does set it to 1 (the notes said no caller does), but it culls through CullEntity. The routine that tests it, DrawPlainEntity, is called by DrawTitleSprites and DrawTextCursor, which clear it, and by DrawPlainEntities, which has no caller.
- Terminal page 4: every call to the terminal first sets ScreenArg to 0, 5 or 6. The terminal itself then stores only 0, 2, 3, 8-$0C, the help pages $0D-$11, and 1 or 7 from the two menu boxes. The 4 that a game step stores there selects a briefing text.
- FloatingHazard ($1B): no spawn record, trigger result or constant store gives $1B, and the handler of type $1A never increments its type.
- Way-out terrain $40 does not exist in area 2. That area ends through its third door (flag 2, target $FF); this was run.

### Data without a reader
- $8B55-$8B5A: only a period index of 98 or more would read them. The bound over orders, patterns, arpeggios and effects is 72 (notes.txt), random notes stop at 64, and the tempo hook adds at most 15 steps in a T. rex fight and fewer in a stampede.
- $CFFC-$D014: no operand up to 255 bytes below it except a `jsr`, and no immediate pointer pair. Words in unrelated data that happen to hold such a value were not followed.

### Recheck of the round 2 split
recheck.py works from the ROM and the map without the round 1 scripts. Result: no boundary is wrong.
- Spawn lists, exits, briefing and terminal pages, title frames, and the spark, rock, hop and path tables: each table's lowest target is the byte after it, and the records end where the regions do.
- Music: all 300 table targets start a region. Command lengths were not derived again.
- Metasprites: the only bytes no list names are the known 72 and 144. They are twelve 3x3 frames in mirrored pairs, so their format is now known.
- ShapeHeights: a second match, ShadowOffsetY plus 8 in seven of eight classes. The role is still an inference.

### Terminal rejection review of the residuals
Decision: the round 2 rejection is sound. All three bytes stay unknown.

| Byte | Candidate claim | Decisive evidence | What it rules out | Combined constraints | Strongest rival | Why the inference is insufficient |
|---|---|---|---|---|---|---|
| 0x04711 (pair 1 $8701) | unused RTS | No branch, call, table word, built pointer or read names it; the RTS at $8700 ends the routine before it | A known entry or reader, not the RTS role | One byte between two proven routines; the same value at all three sites | A stray or leftover byte | Only the value $60 supports RTS. Proven double returns ($8E4A, $B922) are branch targets; this one is not |
| 0x09bb1 (pair 2 $9BA1) | unused RTS | Same; bounded by the RTS at $9BA0 and handler $9BA2 | Same | Same; the twin routine at $9C87 has no extra byte | Same | Same, and the twin speaks against a fixed idiom |
| 0x16ba3 (pair 5 $AB93) | empty handler after a table | FireHandlers has four entries and none names it; its index is 0-3 | A handler reached through this table, and a fifth table entry | $8472 and $AF8F have this layout, but their own tables name them | A leftover byte | The layout predicts a stub only where a table entry names it |

- Is the rejection too broad? In one respect: three equal bytes do make three unrelated data constants unlikely. They do not separate an intended RTS from a leftover byte, and evidence-policy.md says an unreferenced return opcode is not enough by itself. Resubmitting P1 with a probability would be the same argument again.
- Generic Data fails too: $60 is not visibly non-code, and nothing reads the bytes.
- Untried tests: none inside this ROM. Execution cannot help, because nothing leads to the bytes. Another build, or a related game with the same driver, could decide $8701; neither is available here.

## Round 4 disassembly: user-authorized fallback for the three residual bytes

Retained conclusion: 0x04711 (pair 1 $8701), 0x09bb1 (pair 2 $9BA1) and 0x16ba3 (pair 5 $AB93) are now generic Data in the map, provenance Manual, confidence 0, no label. The user authorized this for these bytes only, as an exception to structural proof.

- This is a coverage decision, not a finding. No new evidence was gathered.
- The rejection review above still stands as the evidence assessment, including its statement that generic Data is not proven. Unused RTS or leftover byte remains open.
- The conditions under "What would overturn this" (Round 2 disassembly) still apply. Such evidence should replace the fallback.
- Do not cite these regions as evidence or precedent for classifying other bytes.
