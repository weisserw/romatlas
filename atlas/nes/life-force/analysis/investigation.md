# Investigation ledger

## Round 1: how each format was bounded
| Structure | Location | Decisive evidence |
|---|---|---|
| Bank switching | 7:E618-E641, id table 7:FFD0 | writes a value equal to the ROM byte; each bank's first byte is its number |
| Inline jump tables | after each JSR $EF1A | handler reads words after the JSR; table ends at its lowest handler |
| Object state tables | 7:D595 (128 types), lists in banks 5/6/7 | D578 indexing; bank from 7:E6B4. Most lists end exactly at their first handler. Twelve types were bounded by review (FORCE in static.py) |
| PPU/pattern streams | 7:E6E0/E6EE (14), 7:F107 (5) | F094 grammar with FF terminator; most streams abut the next |
| Stage maps | 7:C27D/C289/C295/C2A1, banks per 7:E681 | screens are 56 (horizontal) or 64 (vertical) bytes, 16-byte metatiles, 1-byte attributes; sizes meet exactly |
| Spawn lists | 7:C2AD, banks per 7:E692 | DE88 record walk to FF |
| Metasprites | bank 3 via 7:C271; tile pairs via 7:C263/C26F | F767 record lengths |
| Sound | headers 3:A683, ids 1-46h; streams 3:872C-A682 | full parse of all 70 entries with the driver's command grammar, no conflicts, 5 bytes left over |
| Raw pattern uploads | 0:9067, 0:96DF, 4:B1CD, 5:B453 | every byte read by the uploader at 7:ECFB |
| Attract inputs | 7:F892 | F83B reads button/duration pairs |

Other tables sit between code regions. Their evidence field lists the reading instructions and how many bytes were read.
Generic data (no known consumer): four single zero bytes in bank 3, four zero bytes at 7:C0F9, the $FF bank tails, and two sound-stream fragments (3:8B31, 3:8CE4).

## Rejected or corrected during the pass
- 7:C257 is a six-entry per-stage table in six different banks, not one same-bank jump table.
- 1:AF3E is a 12-entry table; the general rule would have stopped it early.
- Code after flag-constant branches (for example 7:FAB3) is data; following it produced overlaps.
- Writing $30 while a toolkit frame boundary falls inside stage loading corrupts vertical stages. Set $30=n-1 and $4E=1 during play instead. Log: evidence/toolkit-run1-midload-poke.log.

## Remaining unknowns
(State after round 1. Superseded in the map by "Round 3 / user-authorized fallback" below; the question itself is still open.)
R1-L1 (5:8220) and R1-L2 (7:EF6D): lone $60 bytes beside code with no reference of any kind. See leads.json.

## Round 1 / redirect
| Attempt | Question | Outcome |
|---|---|---|
| [R1-A1](redirect/R1-A1-residual-rts/README.md) | Are the two $60 bytes code or data? | Proposed as code (RTS), reachability unknown. Still unknown in the map until disassembly reviews it |
| [R1-A2](redirect/R1-A2-play-tests/README.md) | Commentary questions, later loops, stage 1 boss | Hatch write to $14xx not reached; headings 0-3 confirmed; type $51 = hidden capsule; no way into battleship state 4; three sine tables unread |
| [R1-A3](redirect/R1-A3-table-splits/splits.json) | Composite tables | 63 regions, 217 parts listed for an optional split |

## Round 2 / disassembly

### Review of R1-A1: 5:8220 and 7:EF6D as RTS (both rejected, both stay unknown)
Rechecked from the saved map with analysis/tools/review_residuals.py. Confirmed for both bytes: value $60, exact instruction boundaries on both sides, and no branch, JSR, JMP, operand or known pointer entry naming the byte. The search covers all 16977 instructions, and no other byte in the ROM is unknown.

| R1-A1 argument | What it shows |
|---|---|
| Nothing reads the byte as data | Rules out known data use. Nothing executes it either, so the missing references count equally against live code and live data |
| 39 of 40 JMP+$60 and 2 of 3 RTS+$60 are live | Those 41 are code because a branch targets them. The two candidates lack that property, so the counts do not carry over |
| No other one-byte data island in banks 5-7 | True there, but islands are found through their readers. Bank 3 has four unread single bytes ($00) classed as generic data |
| $60 is rare in data | The value of the byte again, not a further fact |
| Exact bounds | Shows where the byte is, not what it is |

What remains is the value, the position and no reference: the unreferenced return opcode that evidence-policy.md calls insufficient on its own.

- **5:8220, rejected.** Nothing local adds to this. The nearest uncalled code in bank 5 is at ABED. A leftover from changing `JSR $E3B8 / RTS` into `JMP $E3B8` would explain it, but the ROM has no trace of such an edit.
- **7:EF6D, rejected.** This is the stronger case: uncalled entries EF55, EF59 and EF6E are close by, and at DF8D an RTS sits directly before a routine that branches back to it. But those entries were accepted because they run into or mirror live code. EF6D does neither, and the routine after it has its own RTS at EF7A.
- **Competing reading:** a stray byte that is neither executed nor read. Nothing in the ROM separates that from a leftover RTS. Generic data is not supported either: $60 is a plausible instruction and is not a fill value here (fill is $00 or $FF).
- **Judgment:** RTS is still the likeliest reading. This is a decision about sufficiency under the policy, not a finding that the byte is data.

Correction to R1-A1: one instruction can read arbitrary bank 5 bytes. SmallRockAppear (5:8857, `lda ($38),Y`) uses the frame counter and $39 as a pointer to get random numbers. It read 41 code bytes at 5:8030-81A8 in the auxiliary runs. It would reach 8220 only with $39 at $81 or higher, which was not seen. Such a read says nothing about the role of the byte.

### R1-L3: table splits (all applied)
Each boundary was checked in analysis/tools/split_tables.py:
- Most starts are named by an instruction operand, with no executed reader using both sides, or by an entry in a pointer table.
- HunterHeadings (6:B2B9) follows a table of exactly 16 bytes (index masked to 0-3); 6:B35F reads its second column.
- The sine tables 7:E939, E951 and E9A9 have no known reader. Their bounds rest on format: every byte equals floor(A*|sin|), and the wave restarts at each boundary.
- FlameTiles: block counts and picture pointers cover exactly 4:B62C-BFF2. The last 13 bytes of bank 4 are $FF fill and are now a separate region.

### Spot check of pass-001 (no misclassification found)
- Code: all 25 code regions with no executed instruction were listed; the larger ones and a sample of the rest were read. They decode without unofficial opcodes and are reached through state tables or live branches, or are the uncalled entries already recorded.
- Data next to code: the only regions with no byte read are the $FF tails of banks 2, 6 and 7, 7:C0F9 (four zeros), 7:C802 (operands at C7EA-C7FC) and 7:D695 (state words). All fit their class.
- Code that runs up to data: 20 places. Ten are `JSR $EF1A` with an inline table; the others are branches that are always taken. For 6:8969 this rests on the script bytes, since no command byte is $80.

## Round 2 / redirect
| Attempt | Question | Outcome |
|---|---|---|
| [R2-A1](redirect/R2-A1-residual-review/README.md) | Was the rejection of 5:8220 and 7:EF6D sound? | Yes, with two of its arguments corrected. Both stay unknown |
| [R2-A2](redirect/R2-A2-two-player-rank/README.md) | Does player 2's missile raise the firepower rank? | No, only player 1's |

## Round 3 / user-authorized fallback
5:8220 (file 82480) and 7:EF6D (file 126845) are now generic Data, meaning unknown, in checkpoint pass-003 (provenance Manual, confidence 0.1).
The user authorized this for these two bytes only. It is not a finding, and no new evidence was gathered.

"Stays unknown" in the round 1 and 2 sections above no longer describes the map, but the reasoning there still holds:
neither code nor data is proven, and an unreferenced RTS is the likeliest reading. Do not cite the Data class as evidence.
