# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Initialized workspace, no input checkpoint or incoming leads. Baseline pending.

## Pass 001 · disassembly incomplete

Baseline [verification](baseline-verification.json) established once. No incoming leads to retry. [Checkpoint verification](pass-001-verification.json) reports byte-identical ca65 rebuild of generated/pass-001 from maps/pass-001.json, matching maps/current.json and analysis/state.json after map.validate. Map SHA-256 8e97b84230e70104003bc7e58df84b1da2e9036736942bc7391d129ff3cd2cad. 933 regions with evidence, editorial review pending. [Toolkit report](toolkit-issues.md) has one confirmed documentation/API mismatch NES-1, no blocker. No suspected bugs or missing features reported.

[Progression](scenarios.json) and [research](gameplay.md) link the exact replays. Neutral startup after a failed input form, then correct P1 arrays from intro.snap through transformation and normal gameplay. Timed out on an initial 80-frame continuous trace at 30s, used bounded windows instead. No aggregate drops in retained samples, detail discarded by design. [Physical fetch index](d1/fetch.tsv) links first selected context per instruction to retained JSON, including artificial samples. 5381 observed ROM instructions spanning 11202 bytes. 32528 additional static code bytes. These are sample totals, no extrapolation of reachability. RAM execution separate.

Bank 13 $B3C3 advances $068B when $7A is 4. From jump.snap at [5,6,14,15] this exposed intermissions and the satellite ending. Branching at the round prompt from round.snap and changing $068B before A produced representative play in all six rounds, including boss arenas. See d1/play{1,3,6,8,11,12}.png and matching RAM and trace JSON. For credits, bank 12 $8531 decrements $84, $8631 advances $DB:DA into the $870D sequence. Set remaining count 1 and later counter $0108 to consume the $FF terminator at $8816. After B see d1/sound.png. Success here establishes artificial execution only. Distinct later systems visited, repeated early input gave little additional evidence. No claim of a natural clear.

[Static traversal](d1/cfg.py) and [instruction parent index](d1/flow.tsv) preserve supports. Initial analysis.pointers vector check and discover_context budget 2000 gave 34 candidates, no diagnostics. Reset $F747 initializes RAM JMP at $01FD, NMI $F8B1 has interrupt save sequence. Additional bounded traversal followed local direct edges, compatible returns and branches, stopping at indirect transfers, invalidating unrelated switch slots after calls and treating paired MMC3 selectors 6/7 as switching only their respective low windows for reviewed continuations. Fixed $C000/$E000 under the game's PRG mode. Static views omit unneeded switchable slots. Observed context priority, zero overlapping or invalid candidates after alignment review. Helper list in d1/helpers.py records additional coherent siblings and contracts. Corrected four 11-byte random selector blocks starting file $12860 and the $1FD1D stack helper after overlap diagnostics. IRQ siblings start at $E900/$E93C/$E96D/$E9A2 by register-save alignment and RAM trampoline writes, followed by $E9D5 scroll dispatch.

The 8 scheduled entry points follow $F7BA slot limit, $F820 addresses and $F830 selectors masked to physical bank indices. Tasks have coherent state and return conventions. Further d1/tables.py dispatch arrays are bounded by adjacent code or sibling tables and indexed JMP consumers. $BB82 and $EE63 words are pushed for RTS, hence encoded target minus one. Stage records, PPU scripts and audio streams have pointer runs, repeated rows and fixed and variable record patterns. Checked operand bases, adjacent routines, bank boundaries and conflicts against traversal. Banks 0–7 before $FDCC show repeated tile sequences, coordinate lists, audio and screen records. Apparent call runs repeat as E5 music events or sprite coordinate tuples. Long decodes there reduce to repeated values such as E8/70/D0, unlike the bank 7 tail. Generic blocks preserve non-code boundaries without asserting individual table layouts. Header and CHR physical extents from iNES and repeated planar tile structure.

Redirect priority is the duplicate bank 7 sound wrappers and MMC3 setup. Compare $FDCC–FEC0 against $1FDCC–1FEC0. Entire routines match in sequence, but mapper 4 fixes bank 15 at $E000. Determine support for a structural CPU alias for the copy without asserting live selection, especially absolute jumps into fixed code. Remaining short gaps are isolated RTS, branches or possible alternate entry prefixes. Check sibling exits, skip branches and register preconditions against generated code, especially paired post-JMP returns in bank 12 and sound or sprite helper prefixes in bank 15. Direct CFG alone did not resolve these. Keep unsupported intervals unknown.
ROM classification: 99.89% (261864 / 262160 bytes classified; 296 bytes unknown).

|Physical group|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|7947|7947|245|
|PRG 8|4422|3765|8187|5|
|PRG 9|7416|769|8185|7|
|PRG 10|7322|868|8190|2|
|PRG 11|6663|1522|8185|7|
|PRG 12|1815|6372|8187|5|
|PRG 13|2669|5521|8190|2|
|PRG 14|6564|1626|8190|2|
|PRG 15|6859|1312|8171|21|
|CHR 0–15 each|0|8192|8192|0|
|Total|43730|218134|261864|296|

Unknown physical offsets inclusive, hexadecimal. 0FDCC–0FEC0, 10A77–10A7B, 12CA8, 12E49, 13115, 1311F, 13E94–13E96, 146E7, 14754, 16132–16134, 1692E, 1702A, 17072, 17768, 18139, 1814E, 18178, 181A2, 1870A, 1B33E, 1BDE5, 1DD85, 1DDEB, 1F356–1F359, 1F3C8–1F3CE, 1F40B–1F40E, 1F6BF–1F6C4.

New ROM instruction starts by scenario in ledger order. 461, 433, 424, 1238, 32, 162, 1465, 453, 564, 126, 23.

### Round 1 · commentary active
Input pass-001, map and state SHA256 8e97b84230e70104003bc7e58df84b1da2e9036736942bc7391d129ff3cd2cad. Coordinator confirmed unique coverage and reported 99.89% before commentary.

### Round 1 · commentary handoff

Pass-001 frozen baseline prepared and verified. [Commentary progress](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [fresh verification](../commentary/verification.json) cover all current source. 960 entries reviewed, including 27 unknown intervals. 20,040 instructions, 330 symbolic handler words. Source SHA256 a99be1d9719bc7bd505e59447165dd3e3005d582460bc01d1868fa4891853812 linked byte-identically to the original. No classification, replay, state or checkpoint changes. [Redirect questions](../commentary/uncertainties.md) include the APU store template, mirrored wrappers and alternate prefixes. Distinguish PadLeftDone from PadNeutral for the four direction tails. The previous physical coverage table remains current. Final editorial audit pending. [Toolkit report](toolkit-issues.md) unchanged, one confirmed API/documentation mismatch NES-1 with workaround, no suspected bugs, missing features or blockers.

### Round 1 · redirect active
Input pass-001 with verified current commentary above. No incoming lead IDs.

### Round 1 · redirect handoff

Input pass-001 unchanged. [Leads](leads.json) R1-01 through R1-11 ready for independent disassembly review. [Exact complement](redirect/p001-a/ledger.json) 27 intervals, 296 unknown of 262160, 261864 accepted, zero newly accepted. [Analysis and recipes](redirect/p001-a/log.md) propose 249 Static data and 47 Static code bytes, including separate review of the lowest-confidence spare return at B01A. No candidate execution claimed. R1-11 also corrects region 791 evidence and DispatchScroll commentary. E9D5 uses arithmetic on a single stored base. No resolved direct control conflicts in [audit](redirect/p001-a/results.txt). Earlier representative visits through credits and sound test retained. No new gameplay edits, trace, toolkit issue or map changes. No outstanding promising independent avenue before review. Disk 23G free and scratch 956K at handoff.

## Round 2 · disassembly active
Input pass-001, review R1-01 through R1-11. Carry commentary after verification.

## Pass 002 · structural classification complete, commentary pending

[Checkpoint](pass-002-verification.json) validates and rebuilds [pass-002](../maps/pass-002.json) byte-identically. Internal save, export and checkpoint SHA256 8166855e73763fcfccdd7e3f70daf472962c83457f173f3db101cbc7d111bee8. map.load restored pass-001, map.annotate and map.validate succeeded. All 960 regions carry evidence. [Changes](d2/apply.py) add 249 Static data and 47 Static code bytes. No unknown ranges. No change to 5381 observed ROM instruction starts, 11202 bytes including artificial scenarios. Reused [scenarios](scenarios.json) through all six rounds, bosses, ending, credits and sound test. No repeated input or forced PC could distinguish the bypassed tails here. No new runtime claims, inputs or edits. [Toolkit report](toolkit-issues.md) retains one confirmed documentation/API mismatch NES-1 with workaround, no suspected bug, missing feature or blocker. 23G free and scratch 956K before and after.

All [leads](leads.json) R1-01 through R1-11 verified structurally. Physical intervals, split decisions and contexts in map evidence and [prior audit](redirect/p001-a/log.md). [Independent tests](d2/test.py) and [results](d2/results.txt) use frozen pass-001. Each row following singleton total gives file address of second instruction, surrounding bytes, original parent and next parent. No direct conflict in redirect audit. No retry warranted absent contradictory mapping, control or data evidence.

* R1-01. Verified equality through end of PRG 7 except two trailer bytes. Start at whole PHA after prior operand and return, end before matching lists. Fixed $FDBC wrappers and $FE18 setup replace R6/R7 with 2/4 or 12/13 before return, invalidating $9DBC and $BDBC aliases. Absolute fixed calls and trailer support one stored image including the shorter CHR/raster helpers even where individual operations could execute low. No CPU view attached. R1-02. Four copied bytes and patched operand confirmed against $F32E, advance.json RAM hits 22 each at $0187/$018A in [2,4,14,15].
* R1-03. Matched A pose and aligned slot cursor writes to consumption via $F3BF and Y/X center pair to directory lookup at $F3FF. File $B371 directories $9367/$A000/$A934 in [5,6,14,15]. Requires initialized capacity/flags, valid cursor and pose. R1-04. $0581 store matches fade state, bypassing exactly count and start defaults for $F6B9. R1-05. $14 doubles to $28, file $8038 channel 7 and $80F6 cursor $ABD1. X restored for $AA6C and cached selectors must restore [10,8,14,15]. R1-06. Both JMPs bypass complete operations, Y store or contact damage, and agree with separate branches into slot-preserving joins. No fallthrough through returns.
* R1-07..10. Recomputed complement from Code only. d1/build.py skips every length-one gap irrespective of value. CFG stop rules favor gaps after transfers, so placement alone has limited weight. Separate controls include direct branches to the second return at $1688C and $1694B, ObjectHandlers at $17A58, plus fetches at $1C373, $1CA9C and $1FBDD. All 19 gaps are $60, across both parities and diverse offsets. Five branch +4 skips over JMP plus a byte all end in $60, alongside 136 +3 skips. This supports selective extra exits. No regular alignment, run of fill or local parameter consumer explains these placements. A return-shaped spacer remains possible, but the same convention at independently selected exits and balanced subroutine boundaries favors displaced code. No branch or live stack transition inferred. Each requires just a pending return address at top of stack.
* R1-07. Four axis carry/borrow tails jump to $8193, distinct from neutral $81AD. R1-08. Compared exact boss and movement targets against $12D28, $14214, $14C2A and $14CBA. Threshold and Start checks occur in pairs with matching destinations and independently bounded following arms. R1-09. Allocation, restored-Y attack, companion and pause arms have independent branch or jump continuations. Grip launch clears phase before tail transfer, following $A91F independently fits a sign helper with STA preserving incoming Z and its own branch-selected double return. Credit frame loop precedes called scroll code. Ending has a close control at $1B535 with ServiceFrame then backwards JMP then targeted RTS. ConfigureScene pushes and consumes only the encoded target via RTS, leaving caller frame beneath. R1-10. Weakest case $B01A. No second exact SEC RTS CLC RTS sequence. Both branches at $B009 leave a clean frame, and $16DEC pins the following entry. The bank 11 double exits above and consistent singleton behavior support a spare return after the clear-carry arm. It preserves flags, no inferred chip computation. Commentary should distinguish the held-bit and positive-chip predicate from subsequent weapon cost logic.
* R1-11. Region 791 keeps five aligned words matching five scroll routines. Absolute ADC operands $E9E8/$E9E9 add doubled phase modulo 256 to base $E9F2 with carry into high byte. Phase one gives $E9F4. Revise current commentary accordingly. No phase domain or use of all words asserted.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

|Physical group|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|4427|3765|8192|0|
|PRG 9|7423|769|8192|0|
|PRG 10|7324|868|8192|0|
|PRG 11|6670|1522|8192|0|
|PRG 12|1820|6372|8192|0|
|PRG 13|2671|5521|8192|0|
|PRG 14|6566|1626|8192|0|
|PRG 15|6876|1316|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|Total|43777|218383|262160|0|

### Round 2 · commentary active
Input pass-002. Coordinator checked map/state digest, evidence fields, disjoint coverage, checkpoint result and reported 100.00% before commentary. Carry prior review by range, including R1-11 correction.

### Round 2 · redirect active
Input pass-002 and current verified commentary. R1-01 through R1-11 verified, unknown complement empty.

Round 2 commentary outcome preceding redirect. No new lead IDs. [Handoff](../commentary/progress.md) reports all 960 regions and 1,272 units reviewed. R1-11 and weapon predicate clarified. [Verification](../commentary/verification.json) and direct comparison passed for source SHA256 2c8c2c1c8142f56c31430a414f0bbeda89cde21a6e1f5cbd3b3d37ba7a8ebb5f. Review retained under round-1, reading refreshed, final audit pending.

### Round 2 · redirect complete
[Pass p002-a](redirect/p002-a/log.md) checked pass-002 bank views and competing indexed reads. Attack and dialogue domains exclude apparent conflicts. No new or revised IDs, zero proposed or accepted changes, zero unknown bytes. All 11 previous leads verified. Editorial audit and final verification pending.

### Round 2 · final editorial acceptance active
Pass-002 after redirect, no new leads. Check current commentary, integrate supported details and audit.

## Terminal handoff · round 2 complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [pass-002 checkpoint](pass-002-verification.json), [current map](../maps/current.json) and [internal state](state.json) have map SHA256 8166855e73763fcfccdd7e3f70daf472962c83457f173f3db101cbc7d111bee8. The configured binary validated the store and stock map. Disjoint regions with evidence cover 43,777 code bytes and 218,383 data bytes including header and CHR. Physical order matches all 960 review entries. The [lead ledger](leads.json) records R1-01 through R1-11 verified and [final redirect](redirect/p002-a/log.md) produced no additional proposals.

The [editorial audit](../commentary/audit.json) passed with 1,279 reviewed units, incorporating attack and dialogue bounds. The [reading copy](../commentary/reading-after.asm) matches [source](../commentary/source/game.asm) inside its wrapper. Final source SHA256 1189346d4e70431e1279ac90a0b0f261f55f0fd3ecdf8ed98f8d93b525c45b8b. The coordinator reran the configured toolkit verify against generated/pass-002 and commentary/source. Both returned ok and byte_identical true. Direct comparisons of image.nes concern backing input only. Linked output fidelity is established by the verifier and [current report](../commentary/verification.json).

Execution sampling covers 11,202 code bytes including [artificial progression](scenarios.json). Spare returns, especially bank 11 $B01A, are static inferences. See [evidence](investigation.md), [semantic limits](../commentary/uncertainties.md) and [toolkit findings](toolkit-issues.md). NES-1 is a confirmed documentation/API mismatch with a working array input workaround and no blocker.

[Archive options](../archive-options.json) retain both disassembly handoffs, first-pass metrics, both redirect records and the prior commentary handoff and uncertainties. Only three duplicate instruction files are marked for omission. US edition evidence is in [gameplay](gameplay.md). No archive, cleanup or publication performed. Disk free 23G, scratch 956K.
