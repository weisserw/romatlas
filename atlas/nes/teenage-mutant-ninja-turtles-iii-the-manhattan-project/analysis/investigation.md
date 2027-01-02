# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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
