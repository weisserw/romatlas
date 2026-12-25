
## Round 2 disassembly handoff from pass-001a to pass-002

All four leads verified as structural claims, Static. [Prior research and routes](redirect/r01-native/results.md), [annotation recipe](r2map.py), [reserved dispatch test](r2trap.py), [stack results](r2dispatch.log). Physical hex offsets half-open. High windows use ROM where specified, fixed 30/31 and sample RAM5 at $6000. Unspecified slots are unconstrained. No natural use inferred.

* R01-column. Rechecked file 261E E9 D1 8E 04 following argument pushes, CF immediately before 2EE1, and the complete 6502 path. Slot 1 bank 1 stays while service 3 swaps slot 2 for F3 then restores from 070E. Four bytes from software stack +2, two source bases A3C4/B2C4, wait on $5204 bit 6 then 30 stores into ExRAM with Y increment 32 and page carry. Service $12 scroll, $7AA5 equal $30 special case else subtract $10 then shift left three. All three JSRs to 8F79 push ordinary return before synthetic RTI frame to 8F85 and RTS. This rules out script continuation at 2EE1..2F97. At 2F97..2FC0 permutation 0..37 bracketed by FF after leading zero. Opposed prompt scans and the 1-based lookup at revised source L8279 doubling into bank 20 B720 pairs distinguish fief order from more instructions. Split adjacent year, error and repeated format strings plus palette-like groups through 3124. No exact palette usage assumed.
* R01-entry and R01-null. Compared all 32 bank prefixes. Ten four-byte asset headers at 10+2000*b for b=18..27. First three of 21/22 match 0/3/8/30/31, shared JMP E10C to fixed E414 veneer. CallMappedBank pushes FA5D before indirect window entry, restoring at FA5E. Independent of incoming slot for these JMPs. Both conditional aliases retained. Asset access alone would also fit data, but target and return protocol exactly match working program convention. Eight other prefixes share 4C0000 before aligned, dissimilar arrays. Dispatch rewrites $0000 as Link on every selection, so stable RAM routine incompatible with ordinary invocation. Scenario copy also transfers that prefix as data. Classify null placeholders. Reopen only with distinct upload contract or contradictory execution evidence.
* R01-reserved. Recombined EC29/ED29. 80,91..9F,CE,EB..FE all select EB95. FF alone selects EB96. File 3EBA5..3EBA7 isolated between indirect transfer and jump back to E458. Paired BRK and skipped signature explain exact alignment, unlike arbitrary sentinel data. Artificial cmd.snap test first hit NMI after one operation (r2trap.log), so restored and advanced 2200 operations per case, no buttons, [2,13,30,31], RAM5. Set ScriptPC at 06 to 0400, opcode there to 80 or FF, PC E458. Up to 26 operations. Stack 01DB..DD B4 97 EB with 80, FF34 RTI and EB97 JMP back with SP DD. FF stacked B4 98 EB, CLI then CPX, repeated interrupt returns to EB9B with A1 9B EB (break flag clear). The predicted later BRK/RTS path was not reached in this trial. FF does force execution of the signature under artificial input but lacks supported alternate handler semantics. Revisit if independent FF control contract appears. No unchanged retries warranted.

Reused scenario evidence including ordinary battle deployment, artificial victory and terminal screen. More gameplay would not discriminate the remaining semantic alternatives. 2043 prior aggregate instruction starts, no new natural trace coverage. Verified contiguous physical partition with no Unknown, map.validate, saved state and current export, [checkpoint map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Disk 22G free, scratch 316K. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Classification complete. Overall incomplete pending revised source migration, full commentary and editorial verification. Replace PossibleBankCall and old prefix and trap uncertainties, keep FF qualification.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
Code 19363 non-code 373869 Observed bytes 4164 regions 3008 with evidence 3008 labels 53

| Physical bank | Code | Data incl. graphics and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 204 | 7988 | 8192 | 0 |
| PRG 01 | 269 | 7923 | 8192 | 0 |
| PRG 02 | 195 | 7997 | 8192 | 0 |
| PRG 03 | 135 | 8057 | 8192 | 0 |
| PRG 04 | 207 | 7985 | 8192 | 0 |
| PRG 05 | 63 | 8129 | 8192 | 0 |
| PRG 06 | 132 | 8060 | 8192 | 0 |
| PRG 07 | 120 | 8072 | 8192 | 0 |
| PRG 08 | 4272 | 3920 | 8192 | 0 |
| PRG 09 | 1079 | 7113 | 8192 | 0 |
| PRG 10 | 165 | 8027 | 8192 | 0 |
| PRG 11 | 2067 | 6125 | 8192 | 0 |
| PRG 12 | 373 | 7819 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 126 | 8066 | 8192 | 0 |
| PRG 15 | 60 | 8132 | 8192 | 0 |
| PRG 16 | 123 | 8069 | 8192 | 0 |
| PRG 17 | 0 | 8192 | 8192 | 0 |
| PRG 18 | 0 | 8192 | 8192 | 0 |
| PRG 19 | 0 | 8192 | 8192 | 0 |
| PRG 20 | 0 | 8192 | 8192 | 0 |
| PRG 21 | 3 | 8189 | 8192 | 0 |
| PRG 22 | 3 | 8189 | 8192 | 0 |
| PRG 23 | 0 | 8192 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 0 | 8192 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 0 | 8192 | 8192 | 0 |
| PRG 28 | 1003 | 7189 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 2151 | 6041 | 8192 | 0 |
| PRG 31 | 6613 | 1579 | 8192 | 0 |
| CHR 00–15, each | 0 | 8192 | 8192 | 0 |
