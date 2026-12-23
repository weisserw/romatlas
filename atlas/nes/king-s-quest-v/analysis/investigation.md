# Investigation ledger

## Round 1
- **Code boundary (verified).** 6502 code exists only in banks 0, 28, 29, 30, 31. Bank-aware recursive descent from vectors, bounded jump tables and task pointers gives 9853 instructions. Toolkit traces fetched 6020 distinct opcodes, none outside it. This does not rule out unreached code elsewhere.
- **VM (verified).** Dispatcher `$CB35` reads bytecode through `LDA ($EA),Y` at `$CB3B`; 256-entry table at `$CB4D/$CC4D`. Bytecode is PRG 0x1402-0x8DCD.
- **Room records (verified header).** 89 records, all entered and displayed. Scripts run at VM `$156F` with A0 as absolute pointer; redirecting A0 played the ending.
- **DMC samples (corrected).** Bank 28 `$85EE-$860D` copies four bytes from descriptors at bank 29 `$B31B` to `$4010-$4013`. They cover `$F580-$FD70`. The samples starting at `$F580` and `$F700` begin inside bank 31 code; why is unresolved. `$FD71-$FF6B` has the same waveform form but no descriptor.
- **Trailers (rejected as classified).** 12 bytes first given labels, then returned to unknown because their role is not evidenced.
- **Routines without callers (unresolved).** 19 seeds, listed in codewalk.py STAT; classified as code from structure only, about 340 bytes.
- **Analysis aid.** A private Python 6502 model (`vmdis.py`) was used to find readers and script addresses. Its results are not toolkit observations, and it did not supply Observed provenance.

Open leads are in leads.json.

- **Process note.** An early, too-wide temp-file listing printed part of another session's output. Nothing from it was used.

## Round 1 redirect (input checkpoint pass-002, attempt analysis/redirect/r1-a1)
- **Trailers (new method, supported).** The 12 unknown bytes are {address, length} headers of the segment that follows. $8000+$3B7C and $C000+$37FC equal the ends of bank 28-29 and bank 30-31 content; length $40 equals $FFC0-$FFFF. Open: the third address reads $FF80.
- **Bytecode (resolved).** 10,540 instructions, none invalid, 979 of 979 targets aligned. vmsweep.py's 12 failures were its own length errors.
- **Room data (decoded).** Script opcode table at PRG 0x8E50; 6022 commands without error. Header bytes 5-6 are the room's init bytecode address. There are 93 rooms, not 89.
- **Text (corrected).** 1105 messages, each with a portrait byte, not 1290.
- **Picture packs (corrected).** 30 packs; GfxPack_2198A is two, split at 0x222E1. Pack 0 covers PackParameters.
- **Sprites and songs (verified).** 14 sets, every byte explained except 336 bytes of bank overrun copies. Song order rows match the pattern counts in 31 of 32 songs; song $19 counts 9 but has 8 rows (probable original bug, not played).
- **DMC (inference).** The $FB00 sample continues into 0xFD71-0xFF6B past its descriptor length: unplayed tail. The code segment's own length ends at $F7FC, so it was placed over the first samples; why remains unknown.
- **Original bug forms.** Bytecode never uses StoreToAddress, single-bit StoreToByteOffset, port reads into a flag, FD table calls or bit-indexed word offsets. Address shifts are used 12 times, and none of the following code reads the wrong flags. PickObjectAt and MaskSpriteBehindScenery are native and were not checked.
- **Gameplay.** Duel, ending and credits completed after an edited room entry (scenarios.json). Artificial entry; not evidence of natural reachability.
- **Execution.** 6745 of 9853 instructions observed; all are static instruction starts.

## Round 2 disassembly (input pass-002, output pass-003)
- **Review method.** The round 1 scripts were rerun, then checked with a separate song walker, bytecode reader lookups for each undecoded table, and an actor parser. `analysis/tools/apply_r2.py` holds the assertions.
- **No hidden code (verified within limits).** No replaced byte is in the static code closure or among the 6745 observed opcode fetches. Unreached code that nothing refers to cannot be excluded by this test, but the replaced ranges decode as data apart from the bytes listed as role unknown.
- **Segment headers.** Data status is firm for all three. As a header, 3FFBC has a matching length and a wrong address ($FF80).
- **Actor definitions (correction).** The second byte may be other than FF; the next word is then a bytecode address (7 of 7 are instruction starts). Some definitions end with a four-byte direction table whose offset is in script command 1B. The proposal had split these wrongly.
- **RoomTable (mostly resolved).** The bytes are scripts, room offset lists and grids, palettes, message lists, motion paths and position lists, each with a located reader. One 9-byte script and two actor definitions have no reference. 1226C is unresolved.
- **Song $19 (correction).** Round 1 called the count of 9 a probable bug that explains bad pointers. The song loops in its last row, so the count is never used up. Checked by reading EffectLoopSong and by an artificial run.
- **Song rest bytes (correction).** The two bytes before each song's order list are normally its long rest. This includes 0x386CB, which the commentary says has no known use. Songs $0C and $0F do not use theirs.
- **Header bytes 5-6.** 89 of 93 rooms hold a bytecode address; the other four hold 0.
- **Message operands.** 484 script message operands are valid. Two in command 34 at PRG 0xFD71 are not message starts; unexplained.

## Round 2 redirect (input pass-003, attempt analysis/redirect/r2-a1)
- **Classification challenge (stands).** No code-versus-data decision or bound was contradicted. All padding runs are uniform, except the two known mixed ones at 0x3FF7C (17 zeros, then FF) and 0x3FFE7 (9 zeros, then EA). No code operand points into padding or an unknown-role region. The three indexed bases just below such regions belong to the 32-entry song tables and the sprite set table.
- **DeltaWaveform_FD71.** Samples can start only at multiples of 64, so none starts at $FD71: it is a tail of the $FB00 sample or filler. It has the same data form. Not proven.
- **CHR ROM.** Banks 0-119 are named by the 30 packs (four each), 120-147 by room pictures, $94-$FC by the 14 sprite sets, $FE and $FF by the window code. $FD is all FF and has no known user. One Image region is correct; splitting it would only add labels.
- **Messages (correction).** There are 1106 messages, not 1105. $665B lacks a terminator and runs into $6669. The round 1 sequential decode hid $6669 and $6678 and produced a nonsense message at $666B. The two operands called invalid earlier are valid.
- **Sprite bugs (confirmed, artificial states).** See L14 and L15.
- **S1.** Checked: response groups and $70B1/$70B2 use the tool number; inventory bits and PasswordItemRules use the item number. The map evidence has no wrong wording. Both the powered wand and Mordack's wand are tool 1, so a tool 1 group answers to either.
- **S7, S8.** Resolved (L16, L17).
- **S10.** Resolved: all 93 room pictures end cleanly after 774 symbols with zero padding; the 775th is read from whatever follows.
- **S2.** The low nibble of header byte 7 is 3 in 90 rooms, 4 in two and 5 in one. No reader found.
- **S3.** The group lookup routines read bytes 0 and 3-6 only, never the $FFFF word.
- **S4, S5, S6, S9, S12.** Nothing new. S6: `00 FF 00 00` has the form of an actor header without motions; no reference found.

## Round 3 disassembly (input pass-003, output pass-004)
- **L12 (confirmed, own decoder).** Decoding in sequence gives 1105 records and ends exactly at the region end, but it includes $666B and misses $6669 and $6678. With those starts corrected there are 1106, and the only overlap is $665B into $6669, by two bytes. All 542 message operands found in room scripts are among the 1106 starts. That $665B lost its terminator is the reading of its text; its intended end is inferred.
- **$665B, possible reference (rejected).** The word at PRG 0xE146 (RoomHandlers_0E132) equals $665B, but it is a bytecode address. Response flag bit $10 marks a message in all 93 rooms: 375 of 375 flagged words are message starts and all 274 unflagged words are bytecode starts. This response is unflagged. No message reference to $665B is known.
- **L13 (confirmed).** The saved coverage has every instruction start of the 19 regions, but mixes natural and edited-state runs and keeps no source per address. Five replays without edits (boot, and look, travel, walk, inventory from g0.snap; toolkit flag artificial=false) reproduced 18 regions in full.
- **L13 exception.** In sub_30_DBF4 the first instruction, $DBF4 `LDX #$12`, was fetched only in the round 1 coverage, whose source run is not recorded. It is Observed, but its natural execution is not shown. The other 10 were fetched in the travel replay.
- **Bank context.** Coverage records physical offsets, so the ROM bank of each fetch is certain. Stops at $A02D, $B09E, $B0F1 and $C9AA showed the expected banks (0 at $A000 for the bank 0 entries; 30 and 31 in the fixed slots). Stops at $DA0A, $E4FB and $E61B did not trigger within budget, so those contexts were not sampled at entry.
- **New coverage.** The replays added 92 instructions to the saved set.
