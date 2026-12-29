# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 — paired MMC3 bank walk and residuals

No incoming leads. Verified static roots and controller coverage, not a natural
reachability proof. Internal offsets in scan1.py and map1.py are PRG-relative,
add $10 to obtain physical offsets. Map and capture offsets already include it.
analysis.discover_context static-only from physical $1FFBD PC $FFAD initial
[0,1,14,15], budget 100 gave 20 candidates and no diagnostics before the
mapper boundary. $FFAD sets up PPU/APU then MMC3. Fixed $CF43 RTI and $CF44
save/dispatch/restore NMI match vectors. $E3F7 shadows pair number at $0106
then loads R6/R7 with 2p and 2p+1. R6/R7 slot mode fixed by selectors $06/$07.
For static fixed code assert only [null,null,14,15]. Within a switchable pair
use [2p,2p+1,14,15], including instructions crossing $9FFF. Fixed calls to
lower slots require identified pair selection, including $C58A after pair 1.
The 49 contiguous fixed JMP stubs $C000..C092 route to routines with valid
stack exits. NMI uses $84 at $C124 and $7E at $C2CB. Latter indexes three
parallel 64-byte arrays at C2E4/C324/C364 with pair 7 bypass, slot 5 null.
Repeated LDX/LDA table/STA $48,$49/JMP ($48) and JSR to indirect jump stub
patterns give additional entry contracts (including $E19D and $A409 in pair
4 for the latter). Music commands $F431 select via masked high bits and $F481,
$F813 dispatches channel types. Split pointer spans from differences between
low/high bases and code frontiers. Targets independently checked as coherent
paths, not accepted on address alone. scan1.py expand(roots) walks direct
calls, jumps, both branch arms and continuations, halts at returns/indirect
jumps. Switchable continuations require same-pair return. No conflicting
starts or illegal-path diagnostics. 19,513 instruction starts, 4,576 recorded
across scenarios, every observed start agreed. Aggregate drops zero, zero
detail capacity intentional. A reached PC alone was never counted.
Adjacent static fragments include paired two's complement $BB94/$BB9E in p1,
$A75B in p6 clearing two nametables with $2006/7, p3 $BDD2 duplicate edge
test as p6 $8336, p6 $8ABF in a sequence of incremented mode/argument
tail jumps to $8930, $A612 timer setter adjoining decrement, $F280 audio
flag setter among matching setters. p4 $9B1E decrements selector before
$9B30 and stores the indexed value to $B9 like adjacent setters. p3 $B772
calls the local input delay setter $AF9B before rejoining $B775.
Reachability of these static fragments remains open.

Checked gaps against read operands, entry graph, nearby branches, repeated
layouts, samples across large blocks and locally dense code-like runs. This
recovered e.g. p1 $BA30 within an apparent data gap. Physical Data records
retain individual lookup references where available. Low-bank tile runs,
sprite-like tuples, screen streams, roster names and word arrays distinguish
non-code without claiming exact record extents. Short printable or opaque
tails after routine boundaries treated as residue when no viable instruction
path, e.g. EX at $800E, -- at $1800E and 69 6C before vectors at $20008.
CHR classified by iNES geometry, planar pattern storage and MMC3 CHR selector
routine, not a claim every tile is displayed. No PRG/CHR alias conflation.

Controller route and snapshots in scenarios.json. $FA07 checks season $030B,
$0312 bit 5, final flag $072B, wins $0300 >=3 and $063B >= $063C. Applied
that state to field snapshot then observed $FA48 and trophy. $81F0 tests
$0312 high bits for postseason and uses $030A game index, with team IDs
$0315/16. Artificial October schedule confirmed. Neither artificial run is a
password or natural championship route. Regular-season and password alternatives
added confirmation but no uncovered graph starts. No need to repeat play for
the isolated residual bytes.

Physical unknowns and CPU aliases (each one $60 after unconditional JMP)
are $07FC9 p1:$BFB9 after JMP $C006, $14EC7 p5:$8EB7 after JMP $98EA,
$1923E p6:$922E after JMP $9C5C, $1A13F p6:$A12F after JMP $A092 and
$1CD5B fixed:$CD4B after JMP $E3F7. Repeated form suggests vestigial
return epilogues. Direct flow and traces do not distinguish such returns
from residue. Redirect can test repeated routine-end conventions and
independent entry contracts, including indirect or split dispatch use.
No claim of dead code. See progress.md and pass-001-verification.json.

### R1 disassembly — pass-001 verified, incomplete

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

Internal state 42,166 code (9,914 Observed and 32,252 Static), 88,761 Data,
156 Text and 262,144 Image. Classified/unknown by physical 8 KiB PRG bank

|Bank|Classified|Unknown|
|---|---:|---:|
|0,1,2,4,5,6,7,8,9,11,15 each|8192|0|
|3,10,12,13,14 each|8191|1|
|CHR 0–31 each|8192|0|
|iNES header|16|0|

Physical unknowns $07FC9, $14EC7, $1923E, $1A13F, $1CD5B are isolated
RTS bytes following jumps. No incoming leads. See [investigation](investigation.md)
for dispatch/paired-bank contracts, static provenance and next questions.
[Scenarios](scenarios.json) include exhibition to live ball, season and
invalid password, artificial playoffs and victory. Baseline verified.
map.validate succeeded, state saved, current map exported. pass-001 verified
byte-identical against input SHA256 24da54ee5c158a1db0ae2d36901bebc6203f00be4079b4a270115664d9b9a758
with map SHA256 87dd353e8b366591e6e94a87f3618bda94b43d77a427d8dab224c99dcb532c7e
([verification](pass-001-verification.json)). [Toolkit issues](toolkit-issues.md)
has one confirmed NES-01 input contract discrepancy, no blocker. Use buttons
arrays. Handoff for commentary and redirect. Rounded percentage does not
establish completion or editorial review.

### Redirect 001
[Return review](redirect/r1-returns/review.md) compares independently bounded gaps and branch-entered controls, dispatch tables, indexed reads and stack exits. R1-01 through R1-05 ready for independent static assessment. No direct entry recovered. Five unknown remain unchanged.

### Round 2 disassembly — pass-002

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

All 1,031 internal regions have evidence. Code 42,171 (9,914 Observed, 32,257 Static), non-code 351,061. Header included. Pass-001 regions preserved verbatim.

|Physical 8 KiB bank|Code|Observed subset|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|0|16|16|0|
|PRG 0|0|0|8192|8192|0|
|PRG 1|178|0|8014|8192|0|
|PRG 2|0|0|8192|8192|0|
|PRG 3|946|211|7246|8192|0|
|PRG 4|634|470|7558|8192|0|
|PRG 5|1073|16|7119|8192|0|
|PRG 6|0|0|8192|8192|0|
|PRG 7|3795|731|4397|8192|0|
|PRG 8|1066|18|7126|8192|0|
|PRG 9|2057|112|6135|8192|0|
|PRG 10|5586|932|2606|8192|0|
|PRG 11|3047|574|5145|8192|0|
|PRG 12|6106|515|2086|8192|0|
|PRG 13|2895|634|5297|8192|0|
|PRG 14|7755|2095|437|8192|0|
|PRG 15|7033|3606|1159|8192|0|
|CHR 0–31 each|0|0|8192|8192|0|

[Redirect review](redirect/r1-returns/review.md) verified independently. Both redirect scripts matched saved results on pass-001. [Additional comparison](check2.py) and [results](check2.txt) test the alternative that $60 starts short data. Of 44 longer gaps between JMP and code none starts with $60. Two after RTS do ($18749 RightEdge, $1EC1A LastFieldTile), both nine-byte indexed lookups. No comparable consumer supports any singleton. All five one-byte gaps in the pre-annotation walk share the same return encoding, tail position and independently bounded next entry. Alignment varies and one sits inside a loop. 23 branch or dispatch targeted JMP/RTS examples also have code immediately after RTS. These constraints favor detached instruction identity over arbitrary residue even without reconstructing an edit history. No JMP falls through, no alternate entries established, no dead-code claims.

* R1-01 verified Static RTS at $07FC9 / $BFB9 [2, 3, 14, 15]. Bottom marker tails to sprite renderer $C006 with caller return intact. State 2 starts at $BFBA. No fallthrough or established entry.
* R1-02 verified Static RTS at $14EC7 / $8EB7 [10, 11, 14, 15]. Games-behind column tails to text printer $98EA with caller return intact. Separate wins call starts at $8EB8. No fallthrough or established entry.
* R1-03 verified Static RTS at $1923E / $922E [12, 13, 14, 15]. Runner slot 8 tails to hit credit $9C5C with dispatcher return intact. Slot 2 starts at $922F. No fallthrough or established entry.
* R1-04 verified Static RTS at $1A13F / $A12F [12, 13, 14, 15]. Retirement tails to tag advance $A092 with caller return intact. Eight branches resume scanning at $A130. No fallthrough or established entry.
* R1-05 verified Static RTS at $1CD5B / $CD4B [null, null, 14, 15]. Audio wrapper pops saved pair before tail to $E3F7, preserving caller return. State $2F starts at $CD4C. No fallthrough or established entry.

[Scenarios](scenarios.json) reused through live ball, season, password and artificial postseason and trophy. No new route or supported selector for the residuals. Forcing PC would only test an artificial return. All adjacent paths already mapped. [Annotation](map2.py) loaded prior state, map.validate OK, saved state and exported current map. [Checkpoint](../maps/pass-002.json) SHA256 013762e18899fcb12151d0dcd4cb5ebe2dd21e874244cb0a6af78c461e51ce2b matches both. [Verification](pass-002-verification.json) byte-identical to input 24da54ee5c158a1db0ae2d36901bebc6203f00be4079b4a270115664d9b9a758. [Toolkit issues](toolkit-issues.md) unchanged, one confirmed NES-01 input mismatch, no blocker. Structural classification complete. Update the five prior commentary uncertainties and verify current-source readability and final editorial audit before overall completion.

### Redirect 002 • pass-002

[Audit and handoff](redirect/r2-credits/review.md) confirms zero unknown, all five prior leads verified Static. Newly identified [credits shortcut](scenarios.json) reached staff text and skip normally. [R2-01](leads.json) ready for disassembly review of 46 directory bytes, 147 text bytes and 223 additional fetched code bytes. Zero newly classified bytes. No map changes, no new toolkit issues. Editorial acceptance pending.

### Round 3 disassembly — pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

All 1,054 internal regions carry evidence and abut from the header through CHR. Code 42,171 (10,137 Observed, 32,034 Static), non-code 351,061 (88,614 Data, 303 Text, 262,144 Image). 4,680 of 19,518 starts observed across natural and artificial scenarios.

|Physical 8 KiB bank|Code|Observed subset|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|0|16|16|0|
|PRG 0|0|0|8192|8192|0|
|PRG 1|178|0|8014|8192|0|
|PRG 2|0|0|8192|8192|0|
|PRG 3|946|211|7246|8192|0|
|PRG 4|634|494|7558|8192|0|
|PRG 5|1073|16|7119|8192|0|
|PRG 6|0|0|8192|8192|0|
|PRG 7|3795|731|4397|8192|0|
|PRG 8|1066|18|7126|8192|0|
|PRG 9|2057|112|6135|8192|0|
|PRG 10|5586|970|2606|8192|0|
|PRG 11|3047|588|5145|8192|0|
|PRG 12|6106|552|2086|8192|0|
|PRG 13|2895|634|5297|8192|0|
|PRG 14|7755|2200|437|8192|0|
|PRG 15|7033|3611|1159|8192|0|
|CHR 0–31 each|0|0|8192|8192|0|

R2-01 verified. [Independent checks and map edits](map3.py) with [results](map3.txt). Pair 5 [10,11,14,15] printer $9BC6 uses six indexed bases at file $15C1B–46. Page starts 0,2,4 and counts 2,2,6 exhaust ten split CPU pointers and ten split nametable addresses across $15C1B–48. Each destination fits its row. Pointer intervals through the $9CCC code boundary contain printable staff roles and names with exactly one final $FF per line, consistent with the printer's negative-byte exit. Labeled six Static directory arrays and Static Text $15C49–DB. Pair 6 [12,13,14,15] AND at $8289 indexes seven masks at file $18280–86 on release. Seventh match loads screen $0B and state $3F. Video task 3 gates the pair 5 printer. Held pad with nonzero sequence requests $2D and fade.

Reused [scenarios](scenarios.json) and [title run](redirect/r2-credits/run.txt), including first page and A skip to reset. [Physical starts](redirect/r2-credits/route.json) all match prior code boundaries, with zero aggregate drops. 104 additional starts cover exactly the 223 proposed bytes in 15 runs. Retained existing paired views and fixed upper slots. No per-fetch lower bank assumption for fixed code. The state $3F and $37 entries at $9BBF and $9BC6 remain Static. Later pages and championship continuation inferred, no continuous playthrough claimed. Exhibition, password, season and artificial postseason and trophy evidence stand. Repeating those routes or forcing printer execution offers no further classification gain. No pending lead. Reopen on contradictory consumption or new route evidence.

map.validate succeeded. Saved state, current export and [pass-003](../maps/pass-003.json) share SHA256 c71c13ce3d2a77c45e33a260c31bdb98f5f6167277e3810745d3f7b8d6cc1d1a. [Verification](pass-003-verification.json) byte-identical to input 24da54ee5c158a1db0ae2d36901bebc6203f00be4079b4a270115664d9b9a758. [Toolkit report](toolkit-issues.md) unchanged, one confirmed input discrepancy NES-01, no blocker. Structural classification complete. Commentary handoff from untouched pass-002 source 877e293e. Refresh message and title labels, split page counts from staff lines and review current source including coverage boundaries. Final editorial acceptance pending.

### Round 3 redirect handoff

[Closure checks and evidence](redirect/r3-closure/review.md) on pass-003 c71c13ce…, source c18fc607…. 393,232 classified, empty complement, 10,137 Observed code bytes reconciled. Six verified, zero proposals or changes. Decoder and scoring pointers resolve all 34 packed screen boundaries within existing Data. Editorial notes in handoff. Progression reviewed through championship and credits. [NES-01](toolkit-issues.md) confirmed, nonblocking. Final editorial and verification pending.
