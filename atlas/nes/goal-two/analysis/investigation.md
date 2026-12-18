# Investigation ledger

## Round 1 (pass-001, corrected in pass-002)

Addresses below are PRG offsets (file offset minus 16) or bank:CPU.

1. **Code.** Vectors NMI $DFED, reset $FC6F, IRQ $E22B. MMC3 banks are switched in even/odd pairs at $8000/$A000; banks 14/15 are fixed.
   Far calls go through $E8AE with $52 = table index and $53 = bank. Banks 0, 4, 6, 8, 10 and 12 start with their own bank number and an entry table.
   Inline word tables follow calls to $EC6E and $E710. IRQ handlers come from the 8-entry table at $E237. The traversal ended with no illegal opcode, overlap or unresolved bank.
2. **Unreferenced code.** Gaps were decoded only when a complete official-opcode routine filled the exact space and its branches and calls landed on known instruction starts.
   No caller was found for 1,437 bytes, so reachability is open (R1-L02).
3. **Data extents.** Regions are cut at indexed operands, immediate zero-page pointer loads and pointer-table targets. Strong closures:
   screen descriptors 100EE (24 x 10 bytes, first target equals table end), screen data ending at 12836, sound songs/headers/streams 086FE/0877A/0887E-09A74,
   pitch nametables with bank table 1CB13/1CB63, 24-team tables 1CECB-1DCDB, bracket rows 0F7D6/0F856-0FC16, metasprite table 0A1F7 (128 entries).
4. **CHR.** All 128 pages rendered as 2bpp tiles and inspected; pages $33 and $7F are uniform.
5. **Contradiction check.** Sampled read traces (match plus menu states 0-15) were compared with code regions. Of 15,667 pairs, 4,035 fell in code. 60 have no recorded reader (first
   reads of a sample). The rest are: 2,303 from control-flow instructions and 1,424 own/next-byte fetches; 226 page-cross dummy reads, each with the same
   reader also reading address+$100 in data; and 22 at the NMI/IRQ entry points (interrupt fetch credited to the interrupted instruction).
   No data-like read of code remains among pairs with a known reader. Script: evidence-r1/tools/check_reads.py. States 16-21 were not read-traced because the run hit its time limit.

6. **Correction in pass-002.** 15 code regions in pass-001 had empty or overstated reference evidence. Eight now carry confidence 0.9 and say which entry bytes
   have no located caller; seven (IRQ handlers and the two dispatchers) now name their real route. Boundaries and kinds did not change.

## Limits

- Many data regions are identified by consumer and extent, not by game meaning. Four small regions (30 bytes) are generic remainders with confidence 0.9.
- The prefix 04000-046FF has no located consumer (R1-L01).
- Scenario results from patched RAM show observed execution, not natural reachability.

## Round 1 redirect (attempt r1-a, input pass-002, map unchanged)

Plan, methods and results: analysis/redirect/r1-a/plan-and-results.md. Unknown complement: empty.

1. **R1-L01 resolved.** The bank 2 prefix is the bank number, a pitch screen and an overview page; $8300-$83C0 is shared. This replaces the limit stated above.
2. **R1-L02 rejected as a search.** All indirect jumps are resolved and none reaches a caller-less routine. Reachability stays open.
3. **R1-L03, L04, L05 resolved.** See analysis/leads.json for outcomes and analysis/scenarios.json for routes.
4. **Two data tails are code.** 09:ABE4-ABF6 and 0A:916A-916E, proposed in R1-L06. A scan of all PRG data found no other candidate.
5. **Game slips.** Six probable slips checked and three new ones found (KeeperParries, ReplaceDismissedA/B, Formation433_Zones).

Remaining unknowns: callers of the unreferenced routines, users of CHR pages $28-$2B, $3C-$3F and $7E, the reader of 0C:87AF, the purpose of $0617.

## Round 2 disassembly (input pass-002, output pass-003)

R1-L06 was checked again against the bytes, the neighbors and the consumers. Script and log: analysis/evidence-r2/.

1. **09:ABE4-ABF6 accepted as code.** The table at 09:ABD4 is 16 bytes: the only located writers of $0615 and $0616 clear them (the reset code) or toggle
   bit 7 (09:AA25, 09:AA38), so X is 0, 4, 8 or 12. The 19 bytes are eight official instructions that write the four cells 09:ABAE writes, and end in RTS
   exactly where the pointer table 09:ABF7 starts.
2. **0A:916A-916E accepted as code.** 0A:90DB masks the facing with 7 and multiplies by 4 before 0A:9113 reads the table, so it is 32 bytes.
   The 5 bytes are LDA #0, STA $A0, RTS and end at known code (0A:916F).
3. **Callers.** No matching address word in PRG refers to either routine. The few values inside the 09 range are in other banks and belong to unrelated code or
   data, the one branch match is in a data table, and no immediate address pair was found. Reachability stays open.
4. **Bank 2 split accepted, still data.** $8000 holds the bank number, as in the other numbered banks; the pitch streamers read $8000 to save the bank.
   $8001 is the pitch pointer for row 3, column 5 (row bank 2), and 30 x 32 bytes end at $83C0. $8300 follows from the overview streamers' bases
   ($8700 less $0400, $8B00 less $0800). Both screens use $8300-$83C0, so it is its own region. The bytes around $8300 are uniform, so that
   boundary rests on the consumers and the round 1 read traces, not on the content.

Unknown complement: empty. The remaining unknowns listed above are unchanged, with two more caller-less routines.

## Round 2 redirect (attempt r2-a, input pass-003, map unchanged)

Methods and results: analysis/redirect/r2-a/plan-and-results.md. Unknown complement: empty. No classification question was opened.

1. **Cards.** A bench exchange moves cards between the wrong entries (R2-L01). Confirmed, with an effect in a match.
2. **Offside scene.** The fade starts in the frame that first shows the flag (R2-L02). The scene shows four people, not one linesman.
3. **Reset.** Cold in the knockout rounds (R2-L03), and also after the password entry screen and after the cup.
4. **CHR pages $28-$2B, $3C-$3F and $7E.** The leftover CHR viewer can select them; nothing used in play does. This replaces the round 1 statement that no located code does.
5. **Screens.** Headings read; the "waving figures" are thrown objects.

Remaining unknowns: callers of the unreferenced routines, the reader of 0C:87AF, the purpose of $0617.
