# Investigation ledger

## Round 1 disassembly
Method: ROM-specific bank-aware traversal (analysis/tools/static.py) from vectors, segment headers and data-driven handler lists, with data extents derived by re-implementing each consumer parser (analysis/tools/build_map.py, tables.json). Regenerate with `python3 analysis/tools/apply_map.py`.

ROM structure
- Bank 7 fixed. $DFE0(A) = PRG select, $DFAA/$DFC5 = CHR 4K banks. Banks 0-3 = Skyscraper screens top to bottom (index $7B), bank 4 = Match Play, bank 6 = sound data + menus/score board/staff roll.
- Bank 5 is byte-for-byte identical to bank 6 (16384 bytes). No PRG select of 5 was found; classified by identity, reachability not claimed.
- Every lower bank starts with 13 pointers: nametable, collision map, collision masks, rollover list, impact list, enter, redraw, init, per-frame, collision parameter map, conditional tile records, two count-byte pointers. Collision lists are (y0,y1,ptr) and (xmax,id,handler), FF-terminated.
- $DDA9/$DD9A/$DDA0/$DDA3/$E06B take a 2-byte inline pointer after JSR: inline-data barrier for any discovery.
- Sound: 45 SFX at $8000, 12 songs at $80B4, interpreter $E7E4; all streams walked by grammar.
- Each lower bank ends with a reset stub at $FFF5 (SEI / INC $FFF6 / JMP $C000).

Checks
- Toolkit static-only discovery, 4341 instructions: none outside classified Code. All 7966 observed opcode addresses are static instruction starts. No indexed/absolute data reference lands in code (except mapper-reset INC $C000), no call lands in data.
- An early gameover/drain2 run set $7B=3 while PRG bank 2 was mapped and executed misaligned code at 2:$873B. That was an invalid patch; its coverage was deleted and the scenario redone through a normal scroll transition. checkpoint pass-001 carries a few Observed tags from it; use pass-002.

Weak-evidence classifications (roles inferred from grammar/adjacency, no reference found)
- Sound stream tails and unreferenced phrases inside $80CC-$9E67: 167 bytes in bank 6 (and the bank 5 copy). Four SFX headers without table entries ($8168,$817A,$8192,$8198).
- 0:$8E0B,$8E20,$8E25 attribute records (15 bytes); sprite lists 1:$8B3C, 2:$8919 (10 bytes each); fill record 6:$A85E (5 bytes).
- 13 caller-less routines, 239 bytes, classified as code on coherent decoding and clean exits; reachability unresolved.
- FF padding: uniform runs only.
Overlapping decode: 15 BIT-skip tricks (for example 0:$8728) map the skip opcode as the instruction; the hidden instruction is inside its operand.

Unknown ranges: none.

## Round 1 redirect
Scripts and logs: analysis/redirect/r1/. "Not found" means not found in the classified code, not unreachable.

Correction to the round 1 list above: 1:$8B3C and 2:$8919 do have readers (1:$8B26, 2:$8904 load the pointers). They are 5 bytes each.

Control flow (xref.py, closure.py, stackcheck.py)
- Six indirect jumps exist. Their targets come from the bank headers, zone lists, the award table and conditional tile records, all listed. No RTS dispatch: the only unbalanced return is the dropped return at 0:$83CC (PickTargetLetter).
- One dispatch leaves the tables: bank 4 map row 3, columns 4-7 and 24-27, tile and parameter $F0. The jump goes to 4:$A5C8 (tile data). With a patched ball position the game crashed and reset. The ball centre must be at Y $23 or higher up; the ceiling surface stops it near Y $28 and one step moves at most 3 pixels. Five shots at the ceiling at full speed did not reach it.

Caller-less routines: no caller found for any of the 13.
- Code is supported for 11: 0:8944, 2:84BA, 4:8D20, 6:A54A, 6:A56A, 6:A7BF, 7:C36D, 7:C379, 7:D6E1, 7:DE83, 7:E55A (with 7:E560). Each has balanced stack use, known variables or calls, and a clean exit. 4:8D20 is not a ninth entry of the table before it: that index is 1-7.
- 6:A931 (DEX) and 7:F0BD (RTS) are single bytes. Position is the only support.
- 0:$8959 is read only by the caller-less 0:8944.

Data without a reader: 0:8E0B/8E20/8E25, 6:A85E and 6:B256 parse as upload records; 4:806F holds $0341/$0345 as split pointers; 7:E7D5 holds 1,2,4. Data is supported, no reader found.

PRG bank 5: all 44 calls of $DFE0 pass 0-4, 6 or a saved copy of $037B, and only $DFE0 writes $037B. NMI passes 6 or $037B. Bank 5 is not selected by classified code. Reset selects bank 6 before anything reads $8000. If a board powers on with bank 5 at $C000, its stub at $FFF5 resets the mapper and jumps to $C000; this depends on hardware and was not tested.

Sound (soundsim.py runs every effect and song through a model of the interpreter)
- $057F: no direct, indexed or indirect write reaches it, and it is not cleared at start. No effect or song uses duration $1F, so its value never matters.
- Requests: constants plus three tables with closed indices cover all effects except $0D,$13,$19,$1A,$1F,$20,$22,$26. $19 and $1A share headers with requested effects, so their streams do play.
- 358 bytes of the sound block are not read from any table entry (four headerless streams, end markers after jumps, fragments). They follow the command grammar.
- Effects $14, $15 and $1E read note periods past the table end, from InitSound code. Seen at run time for $15 and $1E.

Unintended-behavior list: all eight entries match the code. Extra detail for 4:924D: the left timer starts at 0, so its first second lasts 256 frames (measured).

## Round 2 disassembly
Script: analysis/disassembly/r2/edits.py (pass-002 to pass-003). Region list: analysis/disassembly/r2/diff.txt. No gameplay was run.

Map text checked against the readers
- 0:9096 is X[7] then Y[7]: 9070 loads Y from 909D, 9073 loads A from 9096 and moves it to X. The index wraps at 7.
- 6:AA02 is top[38] then bottom[38]: A8CE fills the first row of a two-row record, A8D4 the second. The upload routine adds 32 to the VRAM address after each row (7:DE6C).
- 1:8B3C, 1:8B41, 2:8919 and 2:891E all have readers. The redirect named only the first of each pair.
- 4:8FA0 and 4:8FBD were described as frame table entries. They are not in that table; 4:8E1E and 4:8E2E load them directly.
- A scan compared the reader addresses cited for data regions with the operands there. It covered only citations of code addresses, and turned up no other wrong reader.

Single bytes, now Unknown (3 bytes)
| Byte | For code | Against, or missing |
|---|---|---|
| 6:A931 = CA, and the bank 5 copy | DEX would fall into A932, which uses X | No caller, pointer or reader. The only caller of A932 (A31A) passes X directly and counts up, so X-1 has no known use. The twin routine at A819 has no such prefix |
| 7:F0BD = 60 | A complete RTS after the last routine | No caller, branch, pointer or reader. No other RTS directly follows an RTS in classified code |

Data is not shown either: nothing reads these bytes. Leftover code is the more likely reading, but nothing in the ROM confirms it. A caller, a reader or build information would settle it.

Confidence values (a judgement scale, not a measurement)
| Value | Used for |
|---|---|
| 1.0 | reader or execution path known |
| 0.9 | structure well supported, but no caller; or only part of the region lacks a reader; or uniform FF fill |
| 0.8 | short caller-less routines, SFX headers without a table entry, 3F 00 end markers, the 6:B256 header |
| 0.7 | role by format only |
| 0 | Unknown |

Bank 5 copies carry the same values as bank 6. Other bank 5 regions stay at 1.0: their structure is proven by byte identity, and reachability is not claimed.

## Round 2 redirect
Files: analysis/redirect/r2/. `run.sh` rebuilds the tools and repeats the long runs (runs.txt). sim.c is a small 6502 model that runs the game's own code. It matched romatlas in every frame of three input-only replays (300, 300 and 1262 frames: ball positions, speeds, states, random seed). Hits from it would still need a romatlas replay; there were none.

The three unknown bytes (single.py, single.txt, runs.txt)
- The ROM has nine other single RTS that follow a JMP. All are exits that branches just before them reach. 7:F0BD has no branch and follows an RTS.
- No other DEX or INX sits alone before a routine. The only other one-byte entry is the IRQ vector's RTI at 7:C05E.
- Between routines there is no other single byte outside the decoded code. So no build pattern in this ROM leaves one.
- WipeTextLine takes the message in X and the row in A, saves X and returns it. Its caller (6:A31A) adds 1 to X after each row. Entered at A931, the routine would return X-1, the caller's INX would undo that, and every row would show the same message. The caller therefore cannot have been written for that entry.
- No indexed operand has its base within 255 bytes below either address. Each fill in banks 0-6 starts right after data, without a marker byte.
- Access watch: 260,000 model frames of menus, both modes and the staff roll. The bytes were not read or fetched, and no address in bank 5 was. The routine before 7:F0BD did not reach its last RTS in these runs, so they say little about that byte.

Random bumper push (bumper.py, bumper.json; artificial positions and speeds)
- Confirmed on all five tables: a sum above 255 becomes -255, and one below -256 becomes 255. A sum of exactly -256 passes the test, and the multiply then treats it as 0, so the speed along the surface is lost (seen in bank 2).
- New: the push itself can be -256. When the size is 0 and the sign is negative, the code makes low byte 0 with sign byte $FF. A ball moving in the positive direction turns around at any speed. A negative speed goes below the limit and becomes 255. Over the full random cycle this is 1 hit in 8 in bank 0 and 1 in 16 in banks 1-4.
- It happens in ordinary play: natural.txt, input only, from snaps/match.json. In frame 1255 the ball goes from (-84,-211) to (206,222).
- In the random-play run 549 of 2169 pushes were -256. That share is too high because every run starts from the same random seed. Five small pushes crossed a limit.

Match Play cells with tile $F0 (reach.py, back.c, sim.c)
- The ball centre must be at Y 35 or less, over X 28-67 or 188-227. The highest contact-free centre is Y 40. One step moves at most 3 pixels per axis. The step of up to 15 pixels happens only at a flipper, far below.
- A position-only model did not rule the cells out: a ball sliding along the arch could get there. So speed had to be included.
- Backward search with speeds: 1.7 million sampled states enter a cell in one step. None has a history that starts at a contact-free position, with rounding slack up to 10 speed units. The same search finds such histories for Y 36 and Y 37.
- Forward runs of the game code from random contact-free starts: 298,716 with one ball, 170,346 with two. The highest Y was 37 and no cell was hit. Starts inside the wall do reach the cells; they are not valid starts.
- Random play: 1,036,874 frames, highest Y 37 at a frame end, no hit.
- Limit: this is sampling plus a real-number model, not a proof. A ball hit several times in a row by the other ball inside the arch was covered only by the forward runs.

## Final state
pass-003 is the current checkpoint and replaces pass-001 and pass-002. 163853 of 163856 bytes are classified. 5:A931, 6:A931 and 7:F0BD stay unknown; the rejection review is in handoff-redirect-r2.md.

## Round 3 disassembly: authorized fallback
Script: analysis/disassembly/r3/edits.py (pass-003 to pass-004). Region diff: analysis/disassembly/r3/diff.txt.

pass-004 is now the current checkpoint. 5:A931 and 6:A931 ($CA) and 7:F0BD ($60) changed from Unknown to generic Data, provenance Manual, confidence 0. The user authorized this exception to structural proof for these three bytes only. It is a fallback, not a finding: the investigation gave no new evidence, and the bytes may well be leftover code (a DEX and an RTS).

Counts: 163853 bytes classified on evidence, 3 bytes Data by fallback, 0 unknown.

The rejection review in handoff-redirect-r2.md still stands. Any of these would reopen the question:
- a caller, branch or pointer that enters one of the addresses, which would show code
- a reader that uses one of the bytes as a value, which would show data
- build information, such as original source, a listing or a linker map
