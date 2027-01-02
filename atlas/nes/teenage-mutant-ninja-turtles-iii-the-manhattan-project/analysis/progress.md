# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly
Initialized input, no checkpoint or leads. Baseline and first pass pending.

### Disassembly round 1 · incomplete · pass-002

No supplied leads. [Baseline](baseline-verification.json) verified once. [Pass-001](pass-001-verification.json) captured the unchanged empty map after the annotation process terminated. Retained for history only. [Pass-002](pass-002-verification.json) is the current classified checkpoint. Internal map.load/validate/save/export and stock validate/generate/verify passed. [Map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), map SHA-256 bb35cd31ce953285db150836cdf1deec4f9ebe1b74c68b46886bf3f36b1f60b5, byte-identical ROM SHA-256 d6dc27e16afd5d2ad151c0d593908aff9e59c9f710d2c559d5f13c856350560e. [Toolkit findings](toolkit-issues.md) cover button arrays and annotation cost. No toolkit changes.

[Gameplay](gameplay.md) and [scenario ledger](scenarios.json) preserve idle, menu, Beach, surf, later combat, final boss, ending and cast routes. Trace files store physical ROM roots, CPU aliases and actual PRG contexts with bounded summaries. The initial 200-frame tracing probe hit its 30 s timeout after 85 frames and was discarded. Later short samples intentionally retain aggregates only, with zero aggregate drops. Of 12,730 unique instruction bytes observed, 8,371 appear in controller-only runs. The others are from edited states. RAM IRQ trampoline coverage excluded. Scene transitions and banked state dispatch gave substantial independent evidence. Further fights and credits repeat known systems without a specific link to remaining bytes.

#### Evidence and reproducible review

- [Vector probe](pass1/vectors.json) from reset $F7A8 under [0,1,30,31] and NMI $F814 under [30,12,13,31] yielded 27 candidates with no diagnostics before mapper barriers. IRQ $00E3 is RAM. $E9FA installs JMP from the $EA20 word list, whose handlers acknowledge IRQ and end in RTI. The header and CHR partition follow inspected iNES fields, dedicated pattern ROM and the $F5A6 MMC3 CHR updates.
- [Flow](pass1/flow.py) and [decode helpers](pass1/decode.py) extend these seeds and observed contexts by official instruction lengths, branch and call worklist, with inline barriers and explicit stops. $8283 and audio $AED4 pop the return, double the selector and jump through the inline word. Table bounds use neighboring code, handler contracts and control structure. Scene dispatch $F9D0 ends at $F9F8 before pause handling. Bank 13 $DC5E drops the caller return, so $CCF0 is indexed position data, not fallthrough. No unresolved overlap or invalid-opcode conflicts in accepted paths. Static views assert local CPU mapping only. $86A5 onward selects paired PRG through $86F9/$8705 with R7 then R6, fixed 30 at $8000 and 31 at $E000. Standalone slot changes also occur, notably music in 26, so follow observed bank contexts rather than carrying mappings through arbitrary calls.
- [Further dispatch](pass1/extra.py) and [entry list](pass1/contracts.json) show the handler networks. Bank 0 $B7D4 uses nested lookups, bank 1 $DA35 invokes fixed $849C with vectors at $DEC0 onward to pair 2/3 or 12/13, bank 4 $A0B8 and bank 10 $A001 follow state lists. Validate handlers by shared object X indexing, state stores, calls into fixed wrappers and branch/return joins. [Standalone entries](pass1/extend.py) cover compatible actor helpers, sound selection, PPU updates and debug menus including bank 12 $A329 onward matching $48 dispatch at $FA00. [Build](pass1/build.py) preserves exact duplicate code at bank 23 $DD9D onward matching fixed $FD9D with corresponding RAM accesses, branches and fixed absolute targets. Similar tail overlaps at 11/19 and 13/21. No execution implied for these copies. Scripts document the initial empty-store batch, not a resume command.
- [Gap review](pass1/check.py) checked absolute and indexed references and competing code runs. Inspected pointer fields, lookup literals after unconditional transfers and repeated layouts in large data blocks. Banks 16–19 have dense coordinate and tile records, 20–25 have large repeated tile maps and lists, 26–29 contain audio-like command runs and pitch patterns, and bank 31 begins with packed non-instruction bytes. These observations justify non-code without full schema claims. Matching copied code was separated before annotation. Reopen on contradictory flow.

#### Redirect questions

Eleven isolated $60 bytes have no established entry after direct traversal. Several repeat immediately after tail calls while others follow RTS, with another independent routine next. Test shared handler ending conventions, pointer minus-one and neighboring branch targets. One apparent $B00B reference at 7:$C3BC needs operand alignment review. Bank 12 $A768 borders the title/debug data. At 13:$DE6E–6F the exact suffix shared with bank 21 begins inside that bank's STA $0304 operands at $DE6D. The preceding opcode in 13 differs. Check whether contiguous residual bytes or the preceding table establish a non-code fragment without claiming a complete STA. These are research questions, not ready execution recipes. No supplied lead required disposition. Do not treat isolated valid decoding or absence of a caller as decisive. Editorial pass should inspect all current source and flag boundary concerns.
ROM classification: 100.00% (524291 / 524304 bytes classified; 13 bytes unknown).

| Physical page | Code | Non-code | Classified | Unknown | Traced code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 00 | 3127 | 5065 | 8192 | 0 | 297 |
| PRG 01 | 4114 | 4078 | 8192 | 0 | 1179 |
| PRG 02 | 7268 | 924 | 8192 | 0 | 127 |
| PRG 03 | 7181 | 1011 | 8192 | 0 | 1393 |
| PRG 04 | 7560 | 632 | 8192 | 0 | 451 |
| PRG 05 | 7669 | 523 | 8192 | 0 | 192 |
| PRG 06 | 7819 | 368 | 8187 | 5 | 355 |
| PRG 07 | 6184 | 2007 | 8191 | 1 | 1177 |
| PRG 08 | 6142 | 2050 | 8192 | 0 | 267 |
| PRG 09 | 7060 | 1131 | 8191 | 1 | 0 |
| PRG 10 | 6075 | 2117 | 8192 | 0 | 48 |
| PRG 11 | 4157 | 4035 | 8192 | 0 | 15 |
| PRG 12 | 4057 | 4133 | 8190 | 2 | 231 |
| PRG 13 | 5091 | 3099 | 8190 | 2 | 0 |
| PRG 14 | 2032 | 6160 | 8192 | 0 | 713 |
| PRG 15 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 16 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 17 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 18 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 19 | 1203 | 6989 | 8192 | 0 | 0 |
| PRG 20 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 21 | 2871 | 5321 | 8192 | 0 | 0 |
| PRG 22 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 23 | 239 | 7953 | 8192 | 0 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 25 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 26 | 3733 | 4458 | 8191 | 1 | 2430 |
| PRG 27 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 30 | 6965 | 1226 | 8191 | 1 | 2445 |
| PRG 31 | 4838 | 3354 | 8192 | 0 | 1410 |
| CHR 00–31 each | 0 | 8192 | 8192 | 0 | 0 |
| Total | 105385 | 418906 | 524291 | 13 | 12730 |

2063 regions with evidence, 129 labels. All code has CPU views. Editorial review pending.

Open file intervals, decimal 8 KiB bank and hexadecimal CPU alias
- 0CCB3–0CCB3 06.ACA3
- 0CD02–0CD02 06.ACF2
- 0D01B–0D01B 06.B00B
- 0D6D2–0D6D2 06.B6C2
- 0D9C5–0D9C5 06.B9B5
- 0E494–0E494 07.C484
- 126E9–126E9 09.C6D9
- 18778–18778 12.A768
- 197DB–197DB 12.B7CB
- 1BE7E–1BE7F 13.DE6E
- 34268–34268 26.A258
- 3CDB8–3CDB8 30.8DA8

## Round 1 · commentary
Input pass-002, no lead IDs. Full current-source review in progress.

Round 1 commentary reviewed pass-002 without modifying classification. [Scope and source examples](../commentary/progress.md), [review](../commentary/review.json), [remaining meanings and questions](../commentary/uncertainties.md), [fresh byte-identical rebuild](notes1/verification.json), [refreshed reading](../commentary/reading-after.asm). No incoming or outgoing lead IDs. Current-source work covers all 2,075 scaffold entries. Editorial audit pending. Redirect retains twelve intervals totaling 13 bytes.

Round 1 commentary second review refreshed the full inventory and reading after revising stage comments, labels, mapper writes, local aliases and successive record fields. The current source digest in [stock verification](notes1/verification.json) supersedes the initial draft. The build remains byte-identical to the pass-002 input. See [updated examples](../commentary/progress.md). No map classification change or lead IDs.

Round 1 commentary queue follow-up traced producers against FlushPpuQueue, revised the encounter strip sweep and the options control selector, refreshed source references and verified the complete listing. See [source examples](../commentary/progress.md) and [latest result](notes1/verification.json). No new structural claims.

Round 1 commentary accepted for redirect. [Full inventory handoff](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md). Verified source SHA-256 5b43c577817de13c55fac1581169a6ec71b87f94df2238fa680bcc12a7ada376, pass-002 unchanged, no leads consumed or produced. Coordinator inspected delay and palette cadence, hit carry and return stack, cast record stride, descriptor field reads, strip reversal and options queue. Repairs rechecked in reading copy. Some simple descriptions and ambiguous fields remain mechanical.

## Round 1 · redirect
Input pass-002, 13 bytes open. No incoming lead IDs.

Round 1 redirect complete on pass-002. No incoming leads. [R01-fragment](leads.json) ready for independent review of two Static Data bytes at $1BE7E–7F. No bytes accepted here. Unchanged 524291/524304, 13 bytes in 12 intervals. [Evidence, review and progression assessment](redirect/r01-boundaries/review.md), [exact complement](redirect/r01-boundaries/report.txt), [selector and duplicate comparison](redirect/r01-boundaries/fragment.txt). Eleven isolated $60 roles remain ambiguous. Independent source and selector checks found no further actionable avenue. No ROM, source or map changes.

## Round 2 · disassembly
Input pass-002. Review R01-fragment. Carry prior progression and rejection evidence forward.

### Round 2 disassembly · pass-003 · incomplete

**R01-fragment verified.** Resumed pass-002 with map.load. [Selector test](redirect/r01-boundaries/fragment.txt) reproduced. Independent raw PRG 13 search found the same 16 JSR/JMP operands for $DDF4. Decoded with [30,12,13,31], the helper triples A and reads $DE56/57/58,Y. Selector 7 ends at $DE6D with height +8. The next 402 bytes occur exactly twice in the image, starting at $1BE7E and $2BE7E. Predecessors differ ($08 versus $9D). In [30,20,21,31] the latter store terminates a one-tile command with $FF at $0304,X. TXA through RTS advances $26 by five in both copies. [Reference checks](redirect/r01-boundaries/report.txt) show no aligned entry. Starting at $DE6E would introduce an exceptional unofficial NOP without queue setup, and $DE6F overlaps TXA. The matching operands and two independent boundaries support generic **Static Data** at file $1BE7E–7F only, confidence 0.96. No complete store, extra record, execution or original placement intent inferred. Neighboring records and shared tail already mapped. Retry only on contradictory evidence.

map.annotate added ID 2064. All 2063 previous regions compare equal by ID. All 2064 regions have evidence and all code has CPU views. Internal validation, save, export, stock validation and [byte-identical rebuild](pass-003-verification.json) succeeded. [Map](../maps/pass-003.json) SHA-256 483a4456c0c2e98cbb770f8c8be1034e131f847bf91fd558b0af409cfea85f9e. [Generated source](../generated/pass-003/game.asm) awaits commentary, especially the old Unknown description at $1BE7E.

ROM classification: 100.00% (524293 / 524304 bytes classified; 11 bytes unknown).

| Physical page | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 3127 | 5065 | 8192 | 0 |
| PRG 01 | 4114 | 4078 | 8192 | 0 |
| PRG 02 | 7268 | 924 | 8192 | 0 |
| PRG 03 | 7181 | 1011 | 8192 | 0 |
| PRG 04 | 7560 | 632 | 8192 | 0 |
| PRG 05 | 7669 | 523 | 8192 | 0 |
| PRG 06 | 7819 | 368 | 8187 | 5 |
| PRG 07 | 6184 | 2007 | 8191 | 1 |
| PRG 08 | 6142 | 2050 | 8192 | 0 |
| PRG 09 | 7060 | 1131 | 8191 | 1 |
| PRG 10 | 6075 | 2117 | 8192 | 0 |
| PRG 11 | 4157 | 4035 | 8192 | 0 |
| PRG 12 | 4057 | 4133 | 8190 | 2 |
| PRG 13 | 5091 | 3101 | 8192 | 0 |
| PRG 14 | 2032 | 6160 | 8192 | 0 |
| PRG 15 | 0 | 8192 | 8192 | 0 |
| PRG 16 | 0 | 8192 | 8192 | 0 |
| PRG 17 | 0 | 8192 | 8192 | 0 |
| PRG 18 | 0 | 8192 | 8192 | 0 |
| PRG 19 | 1203 | 6989 | 8192 | 0 |
| PRG 20 | 0 | 8192 | 8192 | 0 |
| PRG 21 | 2871 | 5321 | 8192 | 0 |
| PRG 22 | 0 | 8192 | 8192 | 0 |
| PRG 23 | 239 | 7953 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 0 | 8192 | 8192 | 0 |
| PRG 26 | 3733 | 4458 | 8191 | 1 |
| PRG 27 | 0 | 8192 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 6965 | 1226 | 8191 | 1 |
| PRG 31 | 4838 | 3354 | 8192 | 0 |
| CHR 00–31 each | 0 | 8192 | 8192 | 0 |
| Total | 105385 | 418908 | 524293 | 11 |

Remaining single-byte file offsets are $0CCB3, $0CD02, $0D01B, $0D6D2, $0D9C5, $0E494, $126E9, $18778, $197DB, $34268, $3CDB8. [Prior review](redirect/r01-boundaries/review.md) still applies. [Matched tails](redirect/r01-boundaries/comparison.txt) have independent branches into their returns, absent here. [Frame comparison](redirect/r01-boundaries/frames.txt) has earlier mismatches and cannot resolve $A768. Distinct return contracts or an independent lookup boundary could change these decisions. [Gameplay](scenarios.json) already covers water, later scenes, transformation, final battle and ending cast. Remaining fights and cards repeat known systems without a link to these gaps. No new inputs or edits. Prior unique fetched ROM bytes remain 12,730 including 8,371 controller-only. [Toolkit report](toolkit-issues.md) retains one suspected input bug and one missing batch feature. No new finding or blocker.

## Round 2 · commentary
Input pass-003. R01-fragment accepted. Preserve round 1 and recheck carried review.

Accepted [round 2 commentary](../commentary/progress.md) on pass-003 after checking the frame step and CHR selection, signal triples and copied queue tail, and split-row selector. [Verification](../commentary/verification.json) byte-identical, source a25ae21730721f5976224b423cd04826fb6a82eb0eb60e06cf0dfa0b60db0769. Review carried from [round 1](round-1/commentary/progress.md) with affected sections revised. No new lead IDs.

## Round 2 · redirect
Input pass-003. R01-fragment already verified. Review remaining singletons against prior findings.

### Round 2 redirect · rejection review accepted

Pass-003 unchanged. [r02-frames](redirect/r02-frames/review.md) produced no new or revised lead IDs. [Ledger](leads.json) retains the sole accepted lead R01-fragment. No investigation in flight. I checked the [physical complement and branch comparisons](redirect/r02-frames/results.txt), [original reference scan](redirect/r01-boundaries/report.txt), [matched tails](redirect/r01-boundaries/comparison.txt), [frame comparison](redirect/r01-boundaries/frames.txt) and the source for StepDebugFrame. These support stopping incomplete.

* The ten code gaps follow eight tail jumps and two returns. The repeated $98 setup before 09.C6D9 also occurs before three proven exits, but the corresponding branches skip the setup to reach those exits. D6A7 shows the same setup without such a slot. At C6BB the branch skips the gap itself. The duplicated suffix of the routine ending at 06.ACA2 likewise establishes only the first return. The placements are compatible with redundant returns and with separator bytes. The independent evidence for the surrounding handlers does not distinguish those interpretations. This differs from the clipped store, where two independent boundaries isolate an operand with no corresponding opcode.
* The eleventh byte at 12.A768 is at unchecked index $9A. The sprite directory continues through $9B. Both candidate CHR pages contain patterns for every tile tested. The 29 matching values with a nine-frame shift already place frame $9A at index $91. This weakens a direct frame correspondence without implying a precise last index. Reading $60 artificially would also work for the following opcode. Neither a required final field nor a standalone return is independently established.
* A bounded independent directory, a distinct exit contract or a newly delimited copy could reopen these questions. The existing references and [progression record](scenarios.json) give no further discriminating route. No unsupported reachability requirement was applied.

## Final acceptance · pass-003

Stock store and map validation passed. Internal state, frozen state, baseline commentary map, current map and pass-003 map share SHA-256 483a4456c0c2e98cbb770f8c8be1034e131f847bf91fd558b0af409cfea85f9e. See [checkpoint verification](pass-003-verification.json).

Editorial qualification for r02-frames/results.txt: the minimum test filters out words below $A64B. $A84B is the first referenced list after the directory. The interleaved words at file $2065B + 2 × ID give $A001 for $AE and $F8C0 for zero. This does not change the two words $BECD and $BEEE at $9A and $9B or establish a debug limit.

### Terminal handoff · incomplete classification

ROM classification: 100.00% (524293 / 524304 bytes classified; 11 bytes unknown).

The percentage rounds up. The exact complement is unchanged from the round 2 per-bank report above. Independent interval counting confirmed 105,385 Code, 156,724 Data, 40 Text and 262,144 Image bytes with evidence and no overlaps. No new execution since pass-002. [Final editorial review](../commentary/editorial-audit.md) confirms that $F8C0 at the biased zero index is the last two fields of frame $FF, with 255 supported standard pointers. The [audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed on source 81d826c5388ab12b57ab6cabf55884f3ec6982828b3a1e7d3b60bc3e44c64562. Reviewed 2,075 regions and 3,342 units including the explained gaps. Verified the [reading copy](../commentary/reading-after.asm) against the current assembly. Some field names and behavior descriptions remain mechanical. [Toolkit issues](toolkit-issues.md) remain nonblocking.

[Document selection](../archive-options.json) keeps the earlier handoffs, counts, plans and rejection reviews, omitting only three byte-identical historical instruction copies from the additional Markdown. [Release sources](gameplay.md) support the game profile. No archive or publication performed. Local evidence and checkpoints retained. No ready leads or blocked work remain.
