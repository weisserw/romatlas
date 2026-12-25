# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized state, no checkpoint or prior leads. Baseline pending.

## Round 1 disassembly — pass-001, incomplete
ROM classification: 79.85% (209325 / 262160 bytes classified; 52835 bytes unknown).

40292 code, 169033 other including 16 header and 131072 CHR. All 1375 regions carry evidence. 47 labels. Commentary pending. Trace union 8025 physical instruction starts covering 17161 bytes, includes artificial tests. No prior leads. See [scenarios](scenarios.json), [method](map1.py), [diagnostics](map1.log), [gaps as decimal half-open file offsets](gaps1.json). Baseline and pass both validated and rebuilt byte-identically, see [baseline](baseline-verification.json), [verification](pass-001-verification.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|Bank|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|686|3462|4148|4044|
|PRG 01|3094|29|3123|5069|
|PRG 02|201|4407|4608|3584|
|PRG 03|1799|7|1806|6386|
|PRG 04|1646|3567|5213|2979|
|PRG 05|1487|3072|4559|3633|
|PRG 06|3746|9|3755|4437|
|PRG 07|2725|34|2759|5433|
|PRG 08|72|13|85|8107|
|PRG 09|7712|24|7736|456|
|PRG 10|1211|4670|5881|2311|
|PRG 11|200|7624|7824|368|
|PRG 12|1766|3236|5002|3190|
|PRG 13|122|6912|7034|1158|
|PRG 14|7156|25|7181|1011|
|PRG 15|6669|854|7523|669|
|CHR 00|0|8192|8192|0|
|CHR 01|0|8192|8192|0|
|CHR 02|0|8192|8192|0|
|CHR 03|0|8192|8192|0|
|CHR 04|0|8192|8192|0|
|CHR 05|0|8192|8192|0|
|CHR 06|0|8192|8192|0|
|CHR 07|0|8192|8192|0|
|CHR 08|0|8192|8192|0|
|CHR 09|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

[Investigation](investigation.md) records vector, mode-table and bank-call evidence, game routes, artificial shortcuts and remaining uncertainties. Next commentary on pass-001, then redirect on PRG8 mapping, indirect handlers and PRG1/13 scenes. No lead IDs on input. [Gameplay notes](gameplay.md).

Round 1 disassembly closed at pass-001, no lead IDs produced. Commentary active on pass-001.

Round 1 commentary closed on pass-001. [Scope and verification](../commentary/progress.md) cover all classified source, including corrected shared exit names and mode-dependent fields. [Redirect questions](../commentary/uncertainties.md) cover PRG 6 inline lists, menu and scene mappings and PRG 8. [Reading copy](../commentary/reading-after.asm) refreshed after [byte-identical verification](commentary1-verification.json). No structural change or new lead IDs. No new toolkit issues found.

Round 1 redirect active on pass-001 and commentary1, no input lead IDs.

Round 1 redirect complete on pass-001/commentary1. No input IDs. [r01-flow results and recipes](redirect/r01-flow/results.md) derive bank-aware dispatch closure, artificial score and ending evidence, and inspect all residual patterns. [Ready](leads.json) R01-flow 29,831, R01-records 23,003 and R01-spacer 1 byte for combined independent disassembly review. Map unchanged. No new toolkit issue.

## Round 2 — disassembly active
Input pass-001, R01-flow, R01-records and R01-spacer from r01-flow.

## Round 2 disassembly

Pass-002 structurally complete. Commentary and editorial review pending.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

68655 code, 193505 other including 16 header and 131072 CHR. All 2061 regions carry evidence. 61 labels. Commentary pending. Trace union 8559 physical instruction starts covering 18396 bytes, includes artificial tests. Three ready leads verified. See [scenarios](scenarios.json), [method](map2.py), [diagnostics](check2.py), [gaps as decimal half-open file offsets](gaps2.json). Baseline and pass both validated and rebuilt byte-identically, see [baseline](baseline-verification.json), [verification](pass-002-verification.json), [frozen map](../maps/pass-002.json), [source](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|Bank|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|3195|4997|8192|0|
|PRG 01|5395|2797|8192|0|
|PRG 02|2100|6092|8192|0|
|PRG 03|4896|3296|8192|0|
|PRG 04|3438|4754|8192|0|
|PRG 05|2591|5601|8192|0|
|PRG 06|6371|1821|8192|0|
|PRG 07|7709|483|8192|0|
|PRG 08|2562|5630|8192|0|
|PRG 09|7718|474|8192|0|
|PRG 10|2905|5287|8192|0|
|PRG 11|484|7708|8192|0|
|PRG 12|3700|4492|8192|0|
|PRG 13|1157|7035|8192|0|
|PRG 14|7572|620|8192|0|
|PRG 15|6862|1330|8192|0|
|CHR 00|0|8192|8192|0|
|CHR 01|0|8192|8192|0|
|CHR 02|0|8192|8192|0|
|CHR 03|0|8192|8192|0|
|CHR 04|0|8192|8192|0|
|CHR 05|0|8192|8192|0|
|CHR 06|0|8192|8192|0|
|CHR 07|0|8192|8192|0|
|CHR 08|0|8192|8192|0|
|CHR 09|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

[Lead outcomes](leads.json) against [redirect](redirect/r01-flow/results.md) and pass-001. All verified with no open retry unless new contrary control evidence emerges. [Checks](check2.py) and [mapping](map2.py) recompute physical bounds, CPU slots, instruction starts, observed identities, alternate decodes, branch and trampoline targets. The mapping script requires the original pass-001 store. No change to old regions. Reran graph with G,A,X. Reviewed static roots against slot-local loads/stores, register setup, repeated actor and bank transitions and continuation boundaries. No conflicting fetch or durable competing code found in earlier data. Long decodes e.g. 16573 are address arrays with repeated high byte mistaken for immediate LDA. 42434 and 122918 are alternating packed patterns. The sole nonterminal continuation into data, file 122891, necessarily branches after LDA #$25.

* R01-flow +29831. Accepted 28363 code (993 bytes with new artificial fetch evidence) and 1468 inline. 67 $8501 lists and 72 trampoline words. Verified destination handling including fixed $8xxx mapped through 14 even when A/C change. Inline boundaries meet handlers, next parallel dispatch or distinct indexed rows. At 69670 the five handlers point backward and the following B020 pointer/count block has its own nested record structure. PRG7 static routines use the [14,6,7,15] actor contract. Other static views constrain required slots only. Existing Static annotations retained even when later covered by a trace.
* R01-records +23003. Reviewed 183 spans and address references. Actor C075 has 104 words under doubled selector, including PRG6 BFE4, followed by busy flag code. All 85 sound rows pass voice stride and range. Split ED4C at EDAA where all 19 six-byte record starts match the set of 47 pointer destinations. Kept mixed runs generic without asserting an index domain. Commentary should refine working labels, especially $83D6 and $8404 (paired offsets for conversion with 240-unit wrap, axis names uncertain), and the two $0606-selected PPU drawing lists in PRG3 (order of use unconfirmed).
* R01-spacer +1. FC02 +2 +10 and FC08 +2 +4 both reach FC0E after Y setup. JMP FE16 ends at FC0D exclusive. Only literal at 39027 is ORA $03FC. All five indirect JMP families have accounted-for table/inline sources. A computed entry to execute EA with prepared Y lacks a supporting mechanism and offers no separate behavior. Accept likely inert data without a fill-purpose or historical directive claim.

Reused [checklist](scenarios.json) including artificial playoffs, password vs final score transition and forced scene advance after repeated stadium frames. No remaining structural question benefits from more gameplay. Natural ladder, credits and selector reachability remain unconfirmed. Prior traces plus redirect give 8559 of 31375 physical starts. Further work is full current-source commentary, editorial review and verification. No new toolkit issues.

Round 2 disassembly closed at pass-002, all three R01 leads accepted. Commentary active on pass-002 with pass-001 carryover.

Round 2 commentary closed at pass-002. [Handoff](../commentary/progress.md) and [verification](commentary2-verification.json) cover 2061 reviewed regions and 2480 units, refreshed reading copy. No lead changes. Round 2 redirect active at pass-002, zero unknown, no ready inputs.

Round 2 redirect closed at pass-002/commentary2. [Handoff](redirect/r02-review/results.md) includes grid editorial corrections, new artificial timer expiration route and exact trace union 8578 starts / 18436 bytes. No input, added or updated ready IDs. All R01 leads remain verified, zero unknown, no map changes. Final editorial audit and verification pending. [Report](toolkit-issues.md) — no toolkit issues found.

Round 2 final editorial acceptance active at pass-002, incorporating r02-review.

## Terminal handoff — round 2, pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The physical partition covers 68,655 code bytes, 62,433 data bytes including the header and 131,072 CHR bytes. Each interval carries evidence. Store and portable map validation both passed. The two files, frozen commentary inputs and [pass-002 map](../maps/pass-002.json) have SHA-256 82c99e292801a30964b1b0b768af8688424a97a0cacd07f26073e3ee9349beea. [Checkpoint verification](pass-002-verification.json) and [final source verification](../commentary/verification.json) both reproduced the original. Input SHA-256 remains 2d0c1e9d60241510dcd40f8a8492680f6cbd232d658ad5461d87e7b5196ce83f.

[Editorial acceptance](../commentary/progress.md) incorporated the [last redirect](redirect/r02-review/results.md). [Audit](../commentary/audit.json) passed on 2,061 ranges and 2,486 units. Confirmed complete code-unit partitions, current source hash and refreshed [reading copy](../commentary/reading-after.asm). All three [lead IDs](leads.json) verified, no remaining classification proposals. The skipped byte at file 130077 is an inference from control flow. Execution coverage is 8,578 of 31,375 instruction starts covering 18,436 bytes including RAM-assisted scenarios. Natural playoff completion and staff credits remain unconfirmed. See [limitations](../commentary/uncertainties.md) and [routes](scenarios.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Document selection](../archive-options.json) preserves both redirect plans and results and first-round handoffs. Only the redundant prior commentary instruction copies are omitted from additional Markdown. The final audit supersedes earlier pending statuses. No archive, cleanup or publication performed.
