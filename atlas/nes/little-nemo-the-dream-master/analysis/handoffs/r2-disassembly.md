# Round 2 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

## Result
Lead R1-META-01 was checked against the ROM and applied in full. One related error it did not list was fixed too (CHR banks $14/$15). No bytes were newly classified, and there are no new or open leads.

## Checkpoint
- Input: maps/pass-002.json, sha256 dbe6918f20f678931d477da6defca4680e9991b97fef61cf1150ee5824ee6d4f
- Output: maps/pass-003.json = maps/current.json = analysis/state.json, sha256 63ef7c860d64e64c32ecf7e8d1786295d8072e3659328a34aea84a52114dc785
- generated/pass-003, analysis/pass-003-verification.json: byte_identical true; map.validate ok
- ROM unchanged: 6d9958dc0d3b72baa852d6fcd74fcba94e6e8b1ebdd00ef9c0437fa9da0a3ab3
- commentary/source/game.asm unchanged: 03deb48d927fe7cf4a864dfba1accca9cb2de1d533a49e54801838d1511db7aa

## Changed records
Compared with pass-002: 81 of 922 records changed, 841 are identical, one was added and none removed.

### Lead and related corrections
| Id | Label | Physical (end exclusive) | Change |
|---|---|---|---|
| 372 | sub_08_B769 | 71545..71647 | shortened from 167 to 102 bytes; evidence |
| 923 (new) | sub_08_B7CF | 71647..71712 | second part of the old region, 65 bytes (Block_Smash) |
| 418 | Fill_09_1FF6 | 81926..81936 | Data to Padding; evidence |
| 590 | Fill_13_1FF4 | 114692..114704 | Data to Padding; evidence |
| 813, 814 | Chr_12, Chr_13 | 149520..151568 | evidence: table 14:$D1DE |
| 819, 820 | Chr_18, Chr_19 | 155664..157712 | evidence: wheel code at 0:$B52E |
| 425 | SprFramesA | 82920..88442 | evidence: the 4 bytes at 87618 |
| 431 | SprShapes | 94464..98264 | evidence: the 94 bytes no frame uses |
| 815, 816 | Chr_14, Chr_15 | 151568..153616 | evidence: removed the wrong $D1DE reference (not in the lead) |

### Trace evidence, now fully observed (Static to Observed)
All added opcodes come from redirect runs with edited RAM (tags art-r1-*). They show that the code runs, not that normal play reaches it.

| Id | Label | Physical (end exclusive) | Opcodes added |
|---|---|---|---|
| 38 | Update_45 | 7371..7453 | 2 |
| 41 | Update_46 | 7538..7660 | 40 |
| 46 | Update_47 | 7823..7850 | 4 |
| 75 | Spawn_5A | 15962..16029 | 29 |
| 79 | Spawn_5C | 16118..16185 | 29 |
| 81 | Spawn_5D | 16191..16268 | 33 |
| 98 | Spawn_14 | 23202..23265 | 26 |
| 166 | Spawn_2E | 37938..38018 | 32 |
| 168 | Update_2E | 38024..38221 | 67 |
| 169 | Spawn_2F | 38221..38315 | 38 |
| 188 | sub_04_BBC9 | 39897..39986 | 38 |
| 222 | Spawn_25 | 46345..46409 | 25 |
| 228 | Update_21 | 46791..46812 | 1 |
| 237 | Update_29 | 47332..47379 | 11 |
| 238 | Spawn_2A | 47379..47445 | 28 |
| 253 | Spawn_19 | 53686..53762 | 31 |
| 259 | sub_06_B453 | 54371..54421 | 24 |
| 275 | Spawn_2C | 55301..55384 | 36 |
| 278 | sub_06_B87E | 55438..55441 | 1 |
| 299 | Spawn_3C | 56611..56730 | 6 |
| 334 | sub_07_B71E | 63278..63361 | 33 |
| 335 | sub_07_B771 | 63361..63454 | 11 |
| 361 | sub_08_B1A6 | 70070..70135 | 26 |
| 363 | Spawn_06 | 70237..70306 | 28 |
| 371 | sub_08_B71E | 71470..71545 | 30 |
| 381 | sub_08_BED8 | 73448..73484 | 15 |
| 714 | sub_15_EB08 | 125720..125825 | 10 |

### Trace evidence, still Static (evidence text only)

| Id | Label | Physical (end exclusive) | Opcodes added |
|---|---|---|---|
| 18 | sub_00_B4F9 | 5385..5491 | 11 |
| 34 | Spawn_44 | 7073..7228 | 66 |
| 37 | Update_44 | 7240..7371 | 13 |
| 42 | Spawn_47 | 7660..7785 | 55 |
| 83 | Spawn_5E | 16274..16331 | 3 |
| 100 | Update_14 | 23271..23455 | 28 |
| 103 | Update_15 | 23569..23607 | 15 |
| 129 | Update_3E | 30870..31054 | 33 |
| 130 | sub_03_B93E | 31054..31203 | 37 |
| 131 | Spawn_40 | 31203..31353 | 53 |
| 134 | Update_40 | 31370..31532 | 1 |
| 165 | Update_2B | 37743..37938 | 2 |
| 171 | Update_2F | 38321..38390 | 22 |
| 186 | Update_42 | 39558..39712 | 4 |
| 187 | sub_04_BB10 | 39712..39897 | 4 |
| 224 | Update_25 | 46415..46648 | 91 |
| 234 | Update_28 | 47050..47266 | 51 |
| 255 | Update_19 | 53768..53931 | 48 |
| 256 | Spawn_1A | 53931..54078 | 52 |
| 258 | Update_1A | 54084..54371 | 109 |
| 262 | sub_06_B4CE | 54494..54559 | 27 |
| 277 | Update_2C | 55390..55438 | 17 |
| 281 | Update_2D | 55575..55763 | 33 |
| 284 | sub_06_BA2A | 55866..55877 | 4 |
| 301 | Update_3C | 56736..56833 | 3 |
| 333 | Update_08 | 62871..63278 | 32 |
| 360 | Update_02 | 69691..70070 | 62 |
| 362 | sub_08_B1E7 | 70135..70237 | 26 |
| 370 | Update_07 | 71004..71470 | 97 |
| 373 | sub_08_B810 | 71712..72065 | 17 |
| 374 | sub_08_B971 | 72065..72592 | 48 |
| 375 | sub_08_BB80 | 72592..72873 | 3 |
| 377 | sub_08_BCE2 | 72946..73012 | 23 |
| 378 | sub_08_BD24 | 73012..73189 | 3 |
| 380 | sub_08_BE01 | 73233..73448 | 61 |
| 464 | sub_12_84DF | 99567..99657 | 6 |
| 667 | sub_15_E16B | 123259..123369 | 4 |
| 669 | sub_15_E219 | 123433..123513 | 3 |
| 671 | NpcMessage_Run | 123738..124060 | 42 |
| 689 | Spawn_0A | 124637..124764 | 15 |
| 699 | Update_0A | 124818..124889 | 2 |
| 780 | sub_15_FD67 | 130423..130555 | 16 |
| 781 | sub_15_FDEB | 130555..130671 | 22 |

## Per-bank counts
Only PRG 9 (10 bytes) and PRG 13 (12 bytes) differ from round 1.

| 8 KiB bank | Code | Data | Text | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| PRG 0 | 3011 | 4823 | 0 | 358 | 0 | 0 |
| PRG 1 | 3374 | 4755 | 0 | 63 | 0 | 0 |
| PRG 2 | 1120 | 6473 | 505 | 94 | 0 | 0 |
| PRG 3 | 2804 | 5078 | 0 | 310 | 0 | 0 |
| PRG 4 | 2194 | 5502 | 0 | 496 | 0 | 0 |
| PRG 5 | 2191 | 4685 | 0 | 1316 | 0 | 0 |
| PRG 6 | 3351 | 4633 | 0 | 208 | 0 | 0 |
| PRG 7 | 4478 | 3622 | 0 | 92 | 0 | 0 |
| PRG 8 | 3853 | 4079 | 0 | 260 | 0 | 0 |
| PRG 9 | 0 | 4542 | 3640 | 10 | 0 | 0 |
| PRG 10 | 348 | 7844 | 0 | 0 | 0 | 0 |
| PRG 11 | 0 | 8136 | 0 | 56 | 0 | 0 |
| PRG 12 | 2186 | 6006 | 0 | 0 | 0 | 0 |
| PRG 13 | 0 | 8150 | 0 | 42 | 0 | 0 |
| PRG 14 | 7883 | 281 | 28 | 0 | 0 | 0 |
| PRG 15 | 5334 | 2730 | 128 | 0 | 0 | 0 |
| CHR 0 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 2 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 3 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 4 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 5 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 6 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 7 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 8 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 9 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 10 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 11 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 12 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 13 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 14 | 0 | 0 | 0 | 0 | 8192 | 0 |
| CHR 15 | 0 | 0 | 0 | 0 | 8192 | 0 |

## Verification
- evidence/r2-apply.py checks each lead claim against ROM bytes before it edits. It also checks that every trace entry's file offset, address and bank agree.
- evidence/r2-diff.py produced the change counts above and the bank counts.
- redirect/r1/orphans.py and bankctx2.py were run again and agree with the lead.

## For the commentary phase
- **Carry over:** all names, comments and notes. No label, address or instruction changed, and no comment is invalidated by the map edits.
- **Region headers:** 30 headers in game.asm no longer match the map. 27 change from Static to Observed, 2 from Data to Padding (UnusedTailBank9, UnusedTailBank13), and the region 71545..71712 needs two headers, split before Block_Smash.
- **Where headers come from:** tools/annotate.py reads commentary/phase1-state.json, a frozen copy of pass-002. Running it as it is brings the old headers back.
- **Text corrections:** apply the 14 in handoffs/r1-redirect.md. The two padding rows no longer wait for the map.

## Left as is
- 62 code records understate how many opcodes were seen in natural play; evidence text only. See investigation.md.
- tools/chr.py still has the wrong value $14 for table $D1DE. Fix it before any rebuild with build_map.py, which would also discard this pass.
- Toolkit: no new issues. One earlier feature request is in analysis/toolkit-issues.md.
