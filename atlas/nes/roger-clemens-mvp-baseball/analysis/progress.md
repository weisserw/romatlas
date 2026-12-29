# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no verified checkpoint or incoming leads. Baseline pending.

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

## Round 1 — commentary active
Input pass-001 (87dd353e…), current map hash and physical complement independently checked. Disassembly incomplete, percentage reported. No incoming redirect leads.

### Coordinator check of pass-001 PRG totals

All offsets include the header. Non-code includes text. Observed is a subset of code. The header is 16 bytes of data and each of the 32 CHR banks has 8,192 image bytes.

|8 KiB PRG|Code|Observed|Non-code|Unknown|
|---|---:|---:|---:|---:|
|0|0|0|8192|0|
|1|178|0|8014|0|
|2|0|0|8192|0|
|3|945|211|7246|1|
|4|634|470|7558|0|
|5|1073|16|7119|0|
|6|0|0|8192|0|
|7|3795|731|4397|0|
|8|1066|18|7126|0|
|9|2057|112|6135|0|
|10|5585|932|2606|1|
|11|3047|574|5145|0|
|12|6105|515|2086|1|
|13|2894|634|5297|1|
|14|7754|2095|437|1|
|15|7033|3606|1159|0|

### Round 1 commentary — pass-001

[Current-source readability](../commentary/progress.md) complete for classified
ranges. All 1,031 scaffold entries carry review records, including notes for
the five singletons in [redirect questions](../commentary/uncertainties.md).
[Final commentary verification](../commentary/verification.json) byte-identical,
[reading copy](../commentary/reading-after.asm) refreshed. Structural classification
still lacks the same five bytes. Final editorial audit pending. No new toolkit
findings, prior [NES-01](toolkit-issues.md) nonblocking.

## Round 1 — redirect active
Input pass-001, verified commentary 736a09f4…, five singletons in commentary/uncertainties.md. No previous redirect IDs.

### Redirect 001 handoff
pass-001 87dd353e…, commentary 736a09f4…. [Review](redirect/r1-returns/review.md) and [leads](leads.json) R1-01 to R1-05. Comparative controls plus stack contracts support review as detached RTS. Five proposed Static, zero new accepted, all five still unknown. No new toolkit issue. Disassembly review next.

## Round 2 — disassembly active
Input pass-001 87dd353e…, redirect R1-01 through R1-05 for independent verification. Preserve pass-001 commentary.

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

## Round 2 — commentary active
Input pass-002 013762e1…, R1-01 through R1-05 accepted Static only. Prior reviewed source 736a09f4….

Round 2 [commentary](../commentary/progress.md) completed on pass-002, source 877e293e…, verified byte-identical with reading copy refreshed. All ranges reviewed including R1-01 through R1-05, no new leads. Acceptance audit pending.

## Round 2 — redirect active
Input pass-002 013762e1…, current commentary 877e293e…. Check residuals and close the lead ledger.

### Redirect 002 • pass-002

[Audit and handoff](redirect/r2-credits/review.md) confirms zero unknown, all five prior leads verified Static. Newly identified [credits shortcut](scenarios.json) reached staff text and skip normally. [R2-01](leads.json) ready for disassembly review of 46 directory bytes, 147 text bytes and 223 additional fetched code bytes. Zero newly classified bytes. No map changes, no new toolkit issues. Editorial acceptance pending.

## Round 3 — disassembly active
Input pass-002 013762e1…, R2-01 credits and coverage review. Preserve reviewed pass-002 commentary.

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

## Round 3 — commentary active
Input pass-003 c71c13ce…, prior source 877e293e…, R2-01 verified. Classification percentage reported.

### Round 3 commentary handoff

[Readability complete](../commentary/progress.md) across pass-003. All 1,054 regions and 1,461 units reviewed. Staff directory, ten lines, title masks, skip logic and trace splits updated. No new structural question or deferred source. [Verification](../commentary/verification.json) byte-identical, source c18fc607…, reading copy refreshed. [NES-01](toolkit-issues.md) remains the sole confirmed issue, no blocker. Ready for redirect. Final editorial acceptance pending.

## Round 3 — redirect active
Input pass-003 c71c13ce…, source c18fc607…, all six leads verified. Review current ledger and unresolved claims.

### Round 3 redirect handoff

[Closure checks and evidence](redirect/r3-closure/review.md) on pass-003 c71c13ce…, source c18fc607…. 393,232 classified, empty complement, 10,137 Observed code bytes reconciled. Six verified, zero proposals or changes. Decoder and scoring pointers resolve all 34 packed screen boundaries within existing Data. Editorial notes in handoff. Progression reviewed through championship and credits. [NES-01](toolkit-issues.md) confirmed, nonblocking. Final editorial and verification pending.

### Round 3 final editorial acceptance

[Editorial review](../commentary/editorial-audit.md) addressed all redirect findings. [Final audit](../commentary/audit.json) passed on 1,054 regions and 1,503 units. Source a0769fda… rebuilt byte-identically and [reading copy](../commentary/reading-after.asm) refreshed. No pending source or structural work. [NES-01](toolkit-issues.md) confirmed, nonblocking.

## Terminal handoff — pass-003, whole ROM complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

The coordinator checked contiguous evidence-bearing physical ranges and identical
internal, exported, checkpoint and commentary baseline hashes. Both configured
store and map validators passed. Of 42,171 code bytes, 10,137 have observed
fetch coverage including assisted scenarios. Static code includes all five
detached returns. All six [leads](leads.json) verified. See the [last redirect](redirect/r3-closure/review.md),
[gameplay](gameplay.md), [rebuild](pass-003-verification.json),
[editorial acceptance](../commentary/editorial-audit.md) and
[remaining uncertainties](../commentary/uncertainties.md).
The final source SHA256 is a0769fda9175b5e3d7bd17098d7980951ba382bc12406bae5416acb722897eb9.
All reviewed units partition their regions. The reading copy matches the current assembly.

[Archive options](../archive-options.json) preserve additional research and prior
handoffs. The seven omitted paths are six duplicate instructions and the scratch
copy of the first pass report reproduced above. The US 1991 metadata follows
the cartridge match in gameplay research and the fielding description in the
[manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Roger-Clemens-MVP-Baseball-Game-Manual.pdf#page=17).
No archive, cleanup or publication performed. Scratch 104 KiB, free 21 GiB.
