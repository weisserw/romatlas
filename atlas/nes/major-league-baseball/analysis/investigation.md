# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly 1 • pass-001

No incoming leads. CNROM fixes PRG slots [0,1,2,3]. CPU addresses convert to file offsets by subtracting $7FF0. All ranges half-open.

* Vectors $FFFA select $849B (register saves and NMI work), $8000 (hardware reset and stack), $8519 (RTI). $8093 doubles $0303, loads $80AB + index into $E0/E1 and calls JMP ($E0). State stores, coherent title/menu/field/score handlers and the controller prologue at $80C1 bound 11 words. [Static discovery](d1/discover.py) used max_instructions 30000, pages of 800, no observed edges. One unresolved indirect site $80A8. 11,755 candidates, 25,690 bytes agree instruction-for-instruction with the [independent traversal](d1/local.py) using toolkit opcode lengths. No overlaps, unexpected unofficial decodes or branch targets into data. [Candidate keys](d1/candidates.json) are decimal CPU starts with lengths.
* Additional static code consists of nine absolute JMP veneers copied from $8962 to $0320 by $8956 (PRG alias for decoding only), four bytes $932A..932E saving X and selecting five iterations before shared $932E wait and balanced restore, and 222 bytes $FCB9..FD97. $FC39 doubles a nibble, pushes high/low bytes from $FF1E then RTS adds one. Non-FFFF entries land at coherent ($B4),Y audio handlers with channel fields and parser continuations. No claim every selector occurs.
* [Gap inspection](d1/check.py) and [region evidence](state.json) cover indexed constants, tile runs, packed events, bit masks and bounded records. Unreferenced $CDCC and $D180 patterns remain generic non-code. CHR 0 and lower CHR 1 are tile planes. CHR 2 has $A8F1 stat offsets, six-byte indexing at $B255 and $A925 selection offsets. CHR 3 has title graphics, music, layout, club strings and packed roster resources. Some internal groupings and fill purposes remain unresolved.
* **NES-01** blocks representing uploaded code. $893B, $884E and $886F select CHR 1 PPU sources $1C00, $1D67 and $1E7B. $87C9 queues work, $872A selects the bank, primes $2007, copies to RAM in chunks of at most 32, then restores display bank. $8811 jumps to $0367. $8869/$886C and $888A/$888F/$8894 call menu entries. [Comparisons](d1/copy-check.json) at f240, f331 and f397 after ordinary Start/A (title, a0, a3) show zero differences throughout all listed instructions and PRG veneers. Rows contain snapshot, file start, exclusive end, RAM start and mismatch count. [Instruction index](d1/overlays.json) and [comparison recipe](d1/compare.py) preserve evidence. File $BC10..BD33 (291 bytes) maps at $0340, $BD77..BDCC (85) at $0370, $BE01..BE8B (138) at $03FA and $BE8B..C00D (386) at $0370 in a later overlay. The last two touch physically. Intervening title parameters, heading, palette and trailing zeros are classified. These three gaps are instruction payloads. Do not call them generic data. The adapter rejects uploaded execution views. Further gameplay cannot resolve this representation gap.
* [Scenarios](scenarios.json) separate ordinary and patched runs. Regular lineup and All-Star menu by controller. Writing $0303 too late left the menu active, while shortening $0150/51 entered the World Series demo. [Batting](d1/result.ppm.png) and [ninth defense](d1/defensePlay.ppm.png) used $8AE8 after the score display, skipping the remaining delay. Initial artificial state 6 diverted to incomplete lineup setup. [Terminal branch](d1/terminal.py) resumes at $8A29 after that check, with synthetic $80A4 return matching JSR $80A8. $8A37 switches sides, $8A5E checks the ninth, $8A8C sets $0103 to $0C and $9304 waits for Start. [GAME SET](d1/ninth.ppm.png) and reset PC $800C observed. No natural late-game claim. Untraced stretches plus separate fetch samples. Snapshots under d1/snapshots. Details intentionally dropped at zero capacity. Aggregate loss zero in retained samples.

ROM classification: 98.63% (64652 / 65552 bytes classified; 900 bytes unknown).

| Physical unit | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG 0 | 7638 | 554 | 8192 | 0 |
| PRG 1 | 7594 | 598 | 8192 | 0 |
| PRG 2 | 6325 | 1867 | 8192 | 0 |
| PRG 3 | 4386 | 3806 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 7292 | 7292 | 900 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Incomplete. All 155 internal regions carry Static evidence. Total 25,943 code and 38,709 non-code. File gaps [BC10,BD33), [BD77,BDCC), [BE01,C00D) hex are verified uploads with unsupported views. No incoming leads. [Scenarios](scenarios.json) retain 566 unique ordinary ROM instruction starts plus 34 RAM starts and 2,622 artificial ROM starts, counted independently with overlap possible. No aggregate drops. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Internal map.validate passed, state saved, maps/current.json exported. Map SHA256 80de1d0237fbaa5042c45025862c0cc407d40380c1a0cdb8a7621e35e04231b5. One blocking missing feature [NES-01](toolkit-issues.md), no confirmed or suspected bugs. Editorial review pending.

## Redirect 1 • pass-001

[Exact ledger and rejection review](redirect/r1-overlay/review.md). All 900 missing bytes are instructions, including the common row helper at $0356. No supported Code view for CHR uploads. [Configured binary checks and six-entry static walk](redirect/r1-overlay/check.txt) confirm NES-01 and match 428 starts. [Additional ordinary controller test](redirect/r1-overlay/short/trace.log) selects concealed preset options. No new unknown interval or actionable classification lead.
