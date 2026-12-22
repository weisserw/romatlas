# Disassembly progress

[Terminal handoff](terminal.md) — pass-004, classification incomplete. Earlier entries describe intermediate states.

## Round 1 — disassembly in progress
Input initialization, no prior checkpoint or leads. Baseline pending. Scratch absent, 22 GiB free.

Baseline verified identical, map digest 4b7b94845b8e8b3927945b0c89630c6d77f2348092fc8fdfc79665c6573c50a4. Title, file selection and cut scenes observed. Intro return shortcut to field validated, then map transitions and menus. See traces/intro.json and traces/field.json, same-build local snapshots. Structural batch pending.

## Round 1 disassembly handoff, incomplete

ROM classification: 94.07% (246625 / 262160 bytes classified; 15535 bytes unknown).

23819 code, 222806 data including header and CHR. All 820 classified regions have evidence. Of 8867 distinct instruction bytes observed, 6520 have natural fetches and 2347 are artificial only. Remaining code is static. Editorial review pending.

|Physical 8 KiB|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|6|8012|8018|174|
|PRG 2|0|8192|8192|0|
|PRG 3|6|6492|6498|1694|
|PRG 4|0|8192|8192|0|
|PRG 5|6|5246|5252|2940|
|PRG 6|0|6604|6604|1588|
|PRG 7|6|8186|8192|0|
|PRG 8|1096|7096|8192|0|
|PRG 9|9|8183|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|6|3719|3725|4467|
|PRG 12|6049|1919|7968|224|
|PRG 13|3442|1484|4926|3266|
|PRG 14|7179|982|8161|31|
|PRG 15|6014|1027|7041|1151|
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

### Evidence and verification
Loaded empty internal state, inspected MMC1 vector slots and ran static discovery (300 instruction budget, 26 candidates with no diagnostics before bank barriers). Baseline and [pass-001 verification](pass-001-verification.json) byte-identical. map.validate, save and export successful. Map SHA256 9fae48ba9da9a7afa71fa628ddd250b51fc5b24e4088349f0a5e681a8e632a91. [Routes](scenarios.json), [gameplay](gameplay.md), [exact residuals](r1/unknown.txt) in hex physical half-open pairs. No incoming leads, none rejected. [Toolkit](toolkit-issues.md) — no toolkit issues found.

[Graph and checks](r1/batch.py) used traces/round1.json (capacity-zero aggregated contextual instruction roots, no aggregate drops). Deduplicate 4392 physical starts after context resolution. Ignore trace edges across windows. Compare natural and edited address contexts separately. 6502 flow followed direct calls and branches, excluding three forced branch fallthroughs and inline streams. $F55B independently established via matching $F59E stack and PPU protocol with alternate nametable and $F63E expansion. $F72A/$FED6 pop return word and tail dispatch. Handler word spans determined by adjacent routines or lookup arrays and checked coherent handler flow with no opcode overlaps. $F747/$F76B save MMC1 bank via $F699, index lower window, restore via $F6B6. Fixed PRG pair 14/15 after reset, lower bank entries via dispatch and local calls. Unused lower slots null on fixed static views. No natural-use claim for replica stubs or static alternatives. All regions submitted by map.annotate.

Verified map row roots and run counts with matching next offsets and consistent per-area width. Exit lists include suffix sharing at 135A1/135A7. Ten JSR $F59E streams decode exactly 1024 bytes each. Inspected direct indexed operands, bank directories, repetition and call signatures before generic data. Mixed tile, sound and packed sequence blocks lack full semantic splits. Retain those classifications subject to conflicting code evidence.

### Next investigation
Main residuals have interleaved program fragments within otherwise data-heavy banks. Compare physical 03F4F, 07934, 0A694, 0C6E0, 16E80, 1B2D7 and 1E964 with their own local pointer bases and neighboring caller/stack contracts. Some routines use $7Cxx objects and unlike current engine expect other fixed calls. E9BB area even resembles an alternate reset. Determine valid contiguous code boundaries, not just whether current game invokes it. Do not extend map compression beyond verified rows. Compare partial routines with local homologs such as ED57 vs F70D, test branch joins and physically truncated ends. Secondary unresolved short gaps include orphan menu code and returns. No further ordinary input gain expected for embedded fragments. Gameplay future tests could trace exit condition flags in cave 27 and event prerequisites for intermediate bosses. Artificial epilogue reached, direct terminal shortcut lacked dependent scene state. Preserve snapshots.

## Round 1 — commentary in progress
Input pass-001 verified by coordinator against ROM, map and internal classified intervals. No inbound leads consumed. Percentage reported.

## Round 1 commentary handoff, pass-001

Current classified readability complete, no deferred source. All 854 ranges reviewed including 34 unknown gaps, 1007 unit records. [Source scope and results](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) byte-identical. Source SHA256 2fb0eb09e2db982ee95a3585553ccbd703807e4d65b8a5c0148ecfea77cad3cc. No phase-one map changes, 15535 bytes remain unknown. Final editorial audit pending. No inbound leads. [Redirect questions C1–C5](../commentary/uncertainties.md) cover cursor and fare tables, alternate selection, palette and video helper paths, frame and scroll alternatives, and mixed tails. Interpretations of specific effect names and mixed record boundaries remain uncertain. 22 GiB free and 4 KiB scratch. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect in progress
Input pass-001, C1–C5 and disassembly residuals. Source hash, frozen state and map, review statuses and reading copy matched. No naming diagnostic.

## Redirect 1 after pass-001
[Handoff](redirect/r1/handoff.md) and [ledger](redirect/r1/ledger.json). Map unchanged, 15535 unknown. Nine ready leads propose 15523 bytes. Static only, see claims.md for localized weaknesses. Final loop and representative extra battles reached artificially. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 — disassembly in progress
Input pass-001. Redirect 1 produced R1-01 through R1-09 from C1–C5 and fragment investigation. All nine submitted for independent review.

## Round 2 disassembly handoff, incomplete

ROM classification: 100.00% (262147 / 262160 bytes classified; 13 bytes unknown).

31612 code, 230535 data including header and CHR. All 938 classified regions have evidence. Of 8867 distinct instruction bytes observed, 6520 have natural fetches and 2347 are artificial only. Remaining code is static. Editorial review pending.

|Physical 8 KiB|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|142|8046|8188|4|
|PRG 2|0|8192|8192|0|
|PRG 3|279|7910|8189|3|
|PRG 4|0|8192|8192|0|
|PRG 5|1080|7108|8188|4|
|PRG 6|722|7470|8192|0|
|PRG 7|6|8186|8192|0|
|PRG 8|1096|7096|8192|0|
|PRG 9|9|8183|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1342|6850|8192|0|
|PRG 12|6225|1967|8192|0|
|PRG 13|6347|1845|8192|0|
|PRG 14|7203|988|8191|1|
|PRG 15|7161|1030|8191|1|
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

### Verification and lead decisions

Preserved 820 pass-001 entries. Added 7793 code and 7729 data bytes, all Static. Initial label order mismatch across leads 06 and 08 caught by inspection and corrected from frozen input before checkpoint. See [checks](r2/audit.py), [results](r2/check.log), [annotations](r2/apply.py), [redirect evidence](redirect/r1/claims.md), [physical subdivisions](redirect/r1/ledger.json) with amendment below. Each code view resolves its physical bytes. Relative targets align except file CCFB to CD38 and 1E9B6 to 1E955 in conflicting data. Local calls into overwritten material are recorded as conflicts, never followed as entries. No execution claim across mapper stores or foreign calls.

- R1-01 verified 170. Four indexed FF streams and parallel mask tests. Lone 56 plausibly INC operand and A0 1F A9 plausibly truncated setup between last stream and reset replica. No preserved control join or bounded format.
- R1-02 verified 1691. B9C2 timer and BF93 update survive separately. Thirty palette words cover all 21 aligned sets through 07F5B. Prior 83 and following 8F D3 cannot be joined to intact instructions. Other D38F calls support a lost opcode hypothesis only.
- R1-03 verified with correction, 2936. A8F0 addresses 23 full 34 grids and a partial 44 before AB90. All 51 unique list targets give 4n+1 bytes ending FF. The following 60 has no matching local entry. Overflow branch lands after it. Redirect's failed JSR 5088 interpretation only rules out uninterrupted code. Repeated C139 setup using $20/21 (compare CBAC..CC0A) supports A9 68 85 20 A9 50 85 21 A9 58 at 0AE05..0AE0E. 0AE10 starts 17 aligned pairs before 17 words at 0AE32. All 17 sorted targets fit a one-byte nibble dimension and two bytes per grid cell, ending exactly at 0B0B1. This supports generic data from 0AE10. Hold 85 at 0AE0F where STA would consume first coordinate. Isolated 8E at 0B0B1 matches operand in repeated 85 8E call patterns but preceding grid ends in 00. A9 at 0B20F loses operand to directory. No extension without boundary evidence.
- R1-04 verified 1588. Four dispatch targets and indexed ramps, delay, tile and destination fields align. Preserve broken call suffix up to 0CD00 followed by local words.
- R1-05 verified 4467. Fifty exact eight-byte steps before B1F4, then packed selectors and FF streams. Slot updates share $7Dxx arrays with 03 and BF38 targets align.
- R1-06 verified 233. Immediate origins for cursor, box and cell readers, three fares, two inline command targets and five result words checked against filtered list loops and joins.
- R1-07 verified 231. Complementary palette, queue, scroll, carry and frame paths. ED57 matches F70D over 29 bytes. Isolated C19E RTS and F70C RTI could be stubs or spare bytes. Only C19E word at file 093C4 sits among descending values in another area. No F70C word. Parallel NMI-enable body at 1ECFF ends in RTS then TYA/PHA instead of RTI. Check for a distinct stub contract if new evidence emerges.
- R1-08 verified 3266. $6C/D staged for two, four and seven ten-byte records, three five-byte bounds, six surviving action words before code and ten masks bounded by CMP 0A. Seventh selector does not establish a seventh word.
- R1-09 verified 940. 27 STA pages then INX/BNE, reset, PPU and bank stack pairs and paired register saves. Upper local view only.

Reused [scenarios](scenarios.json) and [gameplay](gameplay.md) including redirect's Dragon, Hydra and complete epilogue loop. The unsuccessful terminal shortcut was superseded by that route. No new runtime gain sought through unchanged scenarios. Execution counts reflect pass-001 accepted fetch coverage. No retry of these structural checks warranted without new constraints on [ten seams](r2/unknown.txt) (hex physical half-open). Current commentary remains pass-001 pending fresh review.

map.validate, map.save and map.export successful. [Checkpoint verification](pass-002-verification.json) byte-identical. Map SHA256 a89f941e2681b79aaac35817f2b50c408f744cca1cf1991490229251f9ce72e9. 22 GiB free, 4 KiB scratch. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary in progress
Input pass-002. Coordinator verified internal counts and map and ROM digests. Percentage reported. Preserve pass-001 commentary.

## Round 2 — commentary handoff and redirect in progress
Pass-002 unchanged. [Commentary](../commentary/progress.md) verified byte-identical, 948 regions and 1290 units reviewed, reading copy and frozen inputs matched. C6–C8 produced for redirect from R1-01 through R1-09. See [questions](../commentary/uncertainties.md).

## Round 2 redirect handoff, incomplete

Input pass-002, current commentary verified, no checkpoint or map changes. Reviewed verified R1-01 through R1-09 and C6–C8. [R2-01](leads.json) ready for disassembly. [Checks and reasoning](redirect/r2/handoff.md) distinguish noninstruction remnants from intact code using independently predicted endpoints, overlapping starts, field contracts and split-reference checks. [Ledger](redirect/r2/ledger.json) covers all 13 unknown bytes. Eight proposed Static data, zero accepted here. Hold 03FFA–03FFC, 0ADA1, 1C1AE, 1F71C. Counts, execution and [verification](pass-002-verification.json) unchanged. Disk 22 GiB free and scratch 4 KiB. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 3 — disassembly in progress
Input pass-002, R2-01 for independent review.

## Round 3 disassembly handoff, incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

31612 code, 230543 data including header and CHR. All 945 classified regions have evidence. Of 8867 distinct instruction bytes observed, 6520 have natural fetches and 2347 are artificial only. Remaining code is static. Editorial review pending.

|Physical 8 KiB|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|142|8048|8190|2|
|PRG 2|0|8192|8192|0|
|PRG 3|279|7913|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|1080|7111|8191|1|
|PRG 6|722|7470|8192|0|
|PRG 7|6|8186|8192|0|
|PRG 8|1096|7096|8192|0|
|PRG 9|9|8183|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1342|6850|8192|0|
|PRG 12|6225|1967|8192|0|
|PRG 13|6347|1845|8192|0|
|PRG 14|7203|988|8191|1|
|PRG 15|7161|1030|8191|1|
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

R2-01 verified, eight bytes of Static Data in seven regions. All 938 prior annotations preserved. [Evidence and outstanding decisions](r3/handoff.md), [placement checks](r3/result.txt#L161), [annotations](r3/apply.py), [physical unknowns](r3/unknown.txt). Every accepted byte would require an instruction overlapping established structure. Four remaining gaps each admit a whole instruction or spare data. No unchanged retry warranted. Reused [progression](scenarios.json) through bosses and terminal loop. No execution change.

map.validate, map.save and map.export successful. [Checkpoint](pass-003-verification.json) byte-identical. Current map matches pass-003 SHA256 17ceae31f7caf89dd4d17c47172990dd879bc2a6867bfd23baee4173e81e03f9. Commentary remains at pass-002 pending review. 22 GiB free and scratch 4 KiB. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 3 — commentary in progress
Input pass-003 after R2-01 verification. Preserve pass-002.

## Round 3 — commentary handoff and redirect in progress
Pass-003, percentage reported. [Verified commentary](../commentary/progress.md) 949 regions, 1313 units. Source digests, reading copy and frozen inputs matched. R2-01 integrated, [C9](../commentary/uncertainties.md) to redirect.

Redirect 3 pass-003. [C9 placement plan](redirect/r3/plan.md) after inspecting source, prior rejection evidence and progression.

Redirect 3. [Placement and semantic checks](redirect/r3/result.txt) exposed mislabeled map change data and an independent scene sprite consumer for adjacent grids. All 87 selectors, all seven panels and both event tables checked statically. No change to residual boundaries.

Redirect 3 handoff pass-003. [R3-01 and compact rejection review](redirect/r3/handoff.md). Correction ready, no new bytes proposed or accepted. 262155/262160 classified, five unknown. Reuse checks on unchanged premises. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 4 — disassembly in progress
Input pass-003. C9 yielded R3-01, an actionable consumer/label correction for existing data. Preserve the rejection review for unchanged premises.

## Round 4 disassembly handoff, incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

31612 code, 230543 data including header and CHR. All 945 classified regions have evidence. Of 8867 distinct instruction bytes observed, 6520 have natural fetches and 2347 are artificial only. Remaining code is static. Editorial review pending.

|Physical 8 KiB|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|142|8048|8190|2|
|PRG 2|0|8192|8192|0|
|PRG 3|279|7913|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|1080|7111|8191|1|
|PRG 6|722|7470|8192|0|
|PRG 7|6|8186|8192|0|
|PRG 8|1096|7096|8192|0|
|PRG 9|9|8183|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1342|6850|8192|0|
|PRG 12|6225|1967|8192|0|
|PRG 13|6347|1845|8192|0|
|PRG 14|7203|988|8191|1|
|PRG 15|7161|1030|8191|1|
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

R3-01 verified, zero gain. [Independent checks, context and rejection review](r4/handoff.md). Updated R1-03 names on 839/840 for area changes and strengthened scene evidence on 842–844 and fixed dependency 539. Reused [scenarios](scenarios.json) through bosses and terminal loop. [Four gaps](r4/unknown.txt) still allow instructions or spare data. No unchanged retry indicated.

map.validate, save and export passed. [Pass-004](pass-004-verification.json) byte-identical. State and both current and checkpoint maps SHA256 104601316f21183dd8b23ebb36540ff77054afa377ea6505a95212d248f8b416. Commentary intact at pass-003 pending refresh. 22 GiB free, scratch 4 KiB. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 4 — commentary in progress
Input pass-004. R3-01 verified, only existing classifications affected. Counts checked, preserve pass-003 commentary.

## Round 4 commentary handoff

[Current-source review](../commentary/progress.md) complete on pass-004. Preserved [pass-003](round-3/commentary/), refreshed six records and their dependencies, added 257 entry notes and remapped 1,537 units. [Verify](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No new structural claims or gameplay runs. [Existing counts](r4/totals.md), [scenarios](scenarios.json) and [four unresolved ranges](../commentary/uncertainties.md) stand. Final audit pending. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 4 — commentary handoff and redirect in progress
Pass-004 [commentary](../commentary/progress.md), R3-01 dependencies reviewed. Coordinator checked reading copy, verification hashes, frozen inputs and statuses. No new lead. Reassess prior rejection premises against corrected map.

## Round 4 redirect handoff, incomplete

[Redirect-004](redirect/r4/handoff.md) checked pass-004 against pass-003, corrected consumers, prior controls and [verified hashes](redirect/r4/result.txt). Six data annotations changed, no changed boundaries or code. Physical half-open gaps 03FFA–03FFC, 0ADA1–0ADA2, 1C1AE–1C1AF, 1F71C–1F71D. Five unknown bytes. No lead additions or updates, no proposals or acceptances. Reused existing scenario evidence. No actionable revised test. Coordinator rejection review pending. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 4 — coordinator rejection review and final editorial acceptance in progress

I accept the [redirect review](redirect/r4/handoff.md) on pass-004. I checked [actual fits](r3/result.txt#L161), [reset and reference matches](redirect/r2/result.txt#L27), [record traversal, dispatch and interrupt controls](redirect/r3/result.txt), [six changed annotations](redirect/r4/result.txt) and the adjacent assembly. The eight accepted remnants require overlap for an instruction. These five do not. At 03FFA the variable reset spacing and unlike sequence successors leave both LDY and literals viable. At 0ADA1 the last two replacement records terminate before the byte and the saved Y excludes an RTS on the carry path alone. At 1C1AE the extra middle return differs from the selected no-op and preceding test exit. The surrounding code cannot establish a data run. At 1F71C neither parallel routine includes the disputed RTI, and existing vectors establish different exits. A spare stub and data both fit. These findings bound what the tests exclude, without imposing a live caller requirement. The artificial final loop and other [milestones](scenarios.json) leave no useful new progression test for these questions. No revised proposal or productive test remains. Structural outcome terminal incomplete, final editorial and document checks pending.

## Round 4 — terminal incomplete, pass-004

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

[Final handoff](terminal.md). Structural rejection review accepted. [Editorial audit](../commentary/audit.json) passed, 949 regions, 1537 units, verified source digest ac518c41e22d09050a22b234e52388e62adb7cc693f92bd5d6902cd2a5e75bee. Current reading copy matched. Store and map validated. [Archive options](../archive-options.json) preserve additional analysis, reviews, plans and handoffs. Only superseded duplicate instruction files omitted. 22 GiB free, 4 KiB scratch. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 5 disassembly handoff, pass-005

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is map coverage under the user's explicit exception for the exact five remaining bytes. Independent structural evidence still covers 262155 bytes (31612 code and 230543 data including header, text and CHR). Five bytes remain structurally ambiguous. Total mapped data is 230548. All 945 prior regions are unchanged. The user authorized generic Data of unknown meaning on these four ranges only. Manual provenance and confidence 0.0 record the exception without claiming structural proof or execution.

|ID|Physical offset decimal|Length|Inclusive hex|8 KiB PRG|Unresolved alternatives|
|---|---:|---:|---|---:|---|
|946|16378|2|03FFA–03FFB|1|LDY #$1F or two literals before reset fragment|
|947|44449|1|0ADA1|5|RTS or spare byte after area-change terminator|
|948|115118|1|1C1AE|14|RTS or spacer between test exit and selected no-op|
|949|128796|1|1F71C|15|RTI or spare byte between NMI enable and frame wait|

[Pass-004 totals](r4/totals.md) still give evidence-backed bank counts. Each PRG and CHR bank now maps 8192 classified and zero unknown bytes, with 16 classified and zero unknown header bytes. The prior unknown column gives the Manual count per bank. [Rejection review](redirect/r4/handoff.md) and [scenarios](scenarios.json) stand. All eleven leads remain verified. No new experiments or reachability claims. Reopen only on new distinguishing evidence.

[Retained handoff](r5/handoff.md). [Guarded edits](r5/apply.py) checked the input hash and exact complement before map.annotate. Store validation, save, export, checkpoint validation and [byte-identical rebuild](pass-005-verification.json) passed. State, current map and pass-005 SHA256 cc0670d28743ff8c623c7269b7146dd9e8c5ac2b639aa46e70d69d1bf6e7f2e0. Commentary should refresh all four former gaps and preserve uncertainty. 22 GiB free, scratch 500 KiB. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 5 commentary in progress

Coordinator verified pass-005, all 945 prior regions unchanged and only four authorized additions. Classification percentage reported. Carry forward pass-004 editorial work, reconcile the four records and check current source. No lead changes.

## Round 5 commentary complete

[Pass-005 handoff](../commentary/progress.md) covers all 949 regions and 1,537 units. Four Manual Data notes retain the five-byte ambiguity. Corrected BasicNoOp and review locations. Rebuild byte-identical, reading copy refreshed. No new leads or deferred ranges. Ready for redirect and subsequent strict audit.

## Round 5 redirect closure in progress

Pass-005 inventory, phase metadata, source headings and reading copy checked. [Bank totals](r5/totals.md) reconcile. Reuse the accepted rejection review for the user exception without reopening research.

## Round 5 redirect closure complete

[Redirect-005](redirect/r5/handoff.md) confirmed the pass-004 rejection review still applies. All 945 prior records match. Five Manual Data bytes remain structurally ambiguous under the authorized exception. Map coverage 262160/262160, zero unknown. All eleven leads verified, none added, updated or ready. No redirect proposals or new reachability claims. Ready for strict audit.

## Round 5 final acceptance — pass-005

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Final handoff](r5/terminal.md) supersedes the pass-004 map status. Only 262155 bytes have independent structural support. The five authorized Manual Data bytes remain ambiguous. The coordinator accepted [redirect closure](redirect/r5/handoff.md) after comparing the exact delta with the original fits, mask and reset comparisons, change lists and return paths. No changed lead or new scenario. Store and both maps validated, checkpoint and commented source verified byte-identically, [strict audit](../commentary/audit.json) passed on 949 regions and 1537 units. [Document selection](../archive-options.json) preserves the exception and prior results. Free disk 22 GiB, scratch 500 KiB. [Toolkit](toolkit-issues.md) — no toolkit issues found.
