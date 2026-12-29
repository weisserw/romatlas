# Investigation ledger

## Machine and image

MMC1, 16 pages of 16 KiB PRG, CHR RAM, battery RAM. Page 15 is fixed at $C000; page n appears at $8000. File offset = 16 + page*0x4000 + (cpu & 0x3FFF). NMI $C0D5, reset $C000, IRQ/BRK $C13F.

## Structure

| page | Code | Data | Text | Image | Padding | unknown |
|---|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 | 0 |
| 0 | 183 | 13406 | 1707 | 0 | 1088 | 0 |
| 1 | 485 | 14578 | 1307 | 0 | 14 | 0 |
| 2 | 177 | 10059 | 5852 | 0 | 296 | 0 |
| 3 | 243 | 10234 | 1087 | 1872 | 2948 | 0 |
| 4 | 3 | 1 | 0 | 15328 | 1052 | 0 |
| 5 | 3 | 1 | 0 | 16128 | 252 | 0 |
| 6 | 3 | 3241 | 0 | 12480 | 660 | 0 |
| 7 | 3 | 2439 | 0 | 13872 | 70 | 0 |
| 8 | 3 | 1729 | 0 | 8944 | 5708 | 0 |
| 9 | 3 | 11793 | 0 | 1984 | 2604 | 0 |
| 10 | 12 | 4148 | 0 | 10816 | 1408 | 0 |
| 11 | 3 | 3817 | 0 | 11344 | 1220 | 0 |
| 12 | 75 | 6180 | 241 | 5712 | 4176 | 0 |
| 13 | 1292 | 4199 | 0 | 0 | 10893 | 0 |
| 14 | 6 | 12359 | 150 | 256 | 3613 | 0 |
| 15 | 5774 | 9834 | 281 | 48 | 447 | 0 |
| total | 8268 | 108034 | 10625 | 98784 | 36449 | 0 |

1. **Native code** is small: system layer and interpreter in page 15, audio driver at 13:$8000-$8508, hex-neighbour helper at 1:$8003, module entry jumps. Roots: vectors, service table $C16E (30 words), opcode tables $F6B7/$F7B7 (256 handlers) and $F8F4 (47 words).
2. **Interpreted program.** `JSR $EEB4` enters a stack/two-register virtual machine; a signed frame word and bytecode follow inline. Fetch loop $EEF8. $08/09 primary, $0C/0D secondary, $02/03 software stack, $04/05 frame, $06/07 instruction pointer. `$B7 nn` selects 32-bit operations. `$D7` jumps if non-zero, `$D8` if zero; `$CF` returns. 468 procedures are mapped as a 3-byte Code region plus a `<name>_Bytecode` Data region. `analysis/r1vm.py` disassembles them and `analysis/r1decomp.py` gives C-like text using `analysis/r1names.json`.
3. **System calls.** Bytecode calls native $F8B7(selector, ...), which copies arguments to $50 and executes BRK; the IRQ handler dispatches through $C16E.
4. **Data** extents come from decoded consumers (page, address and count arguments of uploads, copies and tile maps; record strides; directory entries). Most neighbouring blocks meet exactly.

| pages | content |
|---|---|
| 0 | main loop, setup, seasonal events, succession, endings; scenario override tables |
| 1, 12 | battle engine; battle UI, victory picture, one animation |
| 2, 3 | player commands; state screen, diplomacy, computer players |
| 4-6, 7 | 81 stored portraits with directory 6:$BC28; composite portrait parts and 190 recipes |
| 8, 9 | font, country map, title; Koei screen, window art, 58 battlefields of 14x12 |
| 10, 11 | animation player and 22 of 23 animations (directory 10:$8574) |
| 13 | audio driver, 40 song pointers at $9003, streams, instruments, 3 noise kits |
| 14 | initial save-RAM image, 256 officer names, 58 state geography records, province names |

RAM records: officers $6001+17n, masters $7107+48n (14), states $73A7+22n (58), defender/attacker units $7CE9/$7D75.

## Findings of note

- 2:$B687 is an unreferenced 10-entry pointer table to ten half-width katakana diplomacy strings, left from the Japanese version.
- 13:$9EC2 is an instrument record no song selects (same 4+64 layout as its neighbours).
- Tiles at 14:$B3C6 draw "Produced by Kou Shibusawa", an endless screen after Quit or a declined replay. An early reading as "The End" was wrong.
- The save code uses a second PRG RAM bank (services 21 and 22). The input's iNES 1.0 header gives 8 KiB, so the banks alias; see toolkit-issues.md and R1-L4.

## Weakest inferences

- Bytecode semantics rest on reading the opcode handlers. Boundaries are strong (no bad decode, no overlap, live fetches agree) but only about 1,000 opcode starts were seen live, so most procedures are statically inferred.
- Procedure names come from decompiled behaviour and message text. Some helper names are interpretations.
- `JMP $0000` in unused module-entry slots is Code by analogy with the executed slots; none was executed.
- Several state/officer flag bits are inferred from use, not all tested. The scenario table columns are confirmed by live records.
- Unreached VM epilogues (0:$8138, 1:$953A, 1:$9EB7, 12:$A22F) are Data by position and opcode form.

## Residual

None. The last byte, 0x3C254 (page 15 $C244, banks [-,-,30,31]), was accepted in round 2 as Code, Static, confidence 0.75, without a reachability claim. It is an inference from context and the weakest classification in the map: [review](evidence/r2-byte-review.md). Earlier it was unknown ([round 1 review](redirect/r1-a01/rejection-review.md)).

## Bounds checked before accepting fills

`$FF` runs were accepted as Padding only between a classified region and the next module or page end, with no operand or pointer into them. Other bytes between regions are zero terminators or alignment.

## Redirect r1-a01

Details: [findings](redirect/r1-a01/findings.md).

- All columns of the scenario tables match live records of scenarios 2 to 5.
- 50 artificial calls of eight formula procedures agree with the comments.
- The load routine accepts a save staged from an independent model of `SaveGame`.
- 13 procedures, the unreached returns and one instrument have no reference in the whole PRG.
- `redirect/r1-a01/vmcall.py` calls any procedure of the game with chosen arguments (artificial).

## Round 2 sample review

No kind or boundary changed. Checks were made on the ROM bytes and the decoded consumers.

| claim | check | result |
|---|---|---|
| `JMP $0000` slots as Code | All 15 hold `4C 00 00`. Ten sit at $8000, where service 7 executes `JSR $8000` and where pages 0, 1, 2 and 10 have a real jump. The other five start a module after a fill, with the module's content at +3. | Keep. The five inner slots have no known consumer and rest on form and position alone. None was executed. |
| Unreached returns as Data | Each follows an unconditional interpreter jump and ends in `CF` directly before the next procedure. Two also hold a valid jump back into the same procedure. | Keep. They are interpreter code, so Data for the 6502. |
| Padding | All 21 regions are $FF only and end at a module, a page or the title block. The other two $FF runs of 24 bytes or more begin inside data: the period table ends after 16 + 73 + 16 pairs, and the save image ends at the copied length of 8191 bytes. | Keep. |
| Pages 4 to 11 | The 81 portrait entries tile pages 4 to 6 without a gap and all start on region starts. Upload counts and addresses in the decompiled calls match the tile regions of pages 7 to 9. All 23 animation headers give the address and tile count of an Image region of that length, including pages 10 and 11. Five chance `20 lo hi` matches with a kernel address in non-code regions, all in tiles. | Keep. |
| Page 13 | Used notes are 35 to 76, inside the real part of the period table. The fill starts after a complete last pair. | Keep. |
| Bytecode as Data | 468 of 468 regions equal their decoded extent exactly. No invalid opcode, no overlap. | Keep. |

Labels now follow the commentary source. Old and new names: [r2-renames.json](evidence/r2-renames.json).
