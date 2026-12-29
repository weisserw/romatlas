# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly | pass-001b

No incoming leads. Exact map intervals, confidence and local data evidence are in state.json. Baseline and both checkpoints verified byte-identical, see [pass-001b](pass-001b-verification.json). ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

Physical half-open banks, classified / unknown. Header [0,10) 16/0. PRG [10,2010), [2010,4010), [4010,6010) each 8192/0. [6010,8010) 8188/4. CHR [8010,A010), [A010,C010), [C010,E010), [E010,10010) each 8192/0. Hex offsets. Effective CPU $8000–FFFF banks [0,1,2,3] throughout. CPU minus $7FF0 gives file. Header and CHR chip lengths match, with eight pattern pages subject to CHR switching. No claim every tile was used.

### Structural audit

* Reset $CCFA matches power state, waits on $2002, clears RAM and writes MMC1 reset/control. $FF40 goes through $08 initialized to $FF43, $FFB2 is RTI. Static discover_context from these vectors produced 19 candidates and an unresolved indirect window. Continued via [graph1.py](graph1.py), using the selected binary's analysis.decode at bounded offsets (mkdir -p /tmp/ss123 then run decode1.py, graph1.py's report() via import). [map1.py](map1.py) documents the initial build only. Do not overwrite later state. $CD51 loads $1C for the only direct call to $8E30, fixing last 16 KiB and enabling split CHR, lower PRG remains first. Reset INCs and serial helper family $8E30/3A/44/4E plus $800E CHR writes inspected, no PRG change in sampled traces. $8E4E follows same five-write register contract at fourth port without proven use.
* Seeds combine trace PCs, paired immediate pointer stores, menu and audio vectors, and reviewed standalone routines. $CD2B supplies $F98B. $D51B normalizes $70..D0 in steps of $10 into seven even vector offsets, $F964 similarly maps $75..B5 into five. $BB23 reads progress before increment. $EFF1 loads command handlers. analysis.pointers at D54B, F981, BB07, BB4A, F000 and FD8A checked against complete routine paths. Stack contracts include $FF73/7C/85 via pre-pushed address minus one, $A113 to $A116, $BB39 to $BB3C and $C38E to $C391. Independent PPU callbacks set $2006 pairs then write $2007 and restore or return. The $B4F2–BA27 family repeats this in parallel display/reset handlers installed via $85 and $06. $C7CE installs $C917 and joins $C81B. $AD8D loads tile indices via $8731 and prepares two successive passes through $ADAD. $8ECC parallels $8ED4 with wider mask. $FEE3 mirrors $FF00 frame handshake ending directly in RTS. Static structure here does not imply active callers. Every accepted path decoded on aligned boundaries without overlap. $E803 synthesizes absolute indexed reads and $2007 writes in RAM. $E8C7 calls RAM $0200, match2 logged RAM roots every three bytes to $0248. No ROM identity assigned.
* Gap review checked adjacent transfers, references, repeated records, embedded PPU writes and candidate internal routines. This recovered $F682 from the end of the motion stream via $F58C. Apparent calls near $8A92 are part of repeated signed sprite triples. The $DED5 event data is anchored by the $F289 channel directory read through $22 by $EC89. $8B4A was initially grouped with palette bytes in pass-001. $B3EA instead copies 24 attribute bytes to $05C0 and $B436 copies the next 32 to palette, corrected in pass-001b. No other count change.
* Sole question for redirect is physical [7E7E,7E82) = $FE6E–71. $FE6B jumps to $FE72. A5 5D F0 00 reads the main menu selector then conditionally branches to its own fallthrough. No literal $FE6E pointer found, zero branch displacement unique among reviewed conditional branches, no sample hits. Could be vestigial menu-dependent star behavior or unrelated constants. Four legal bytes alone do not distinguish the two. Check related star handler variants ($FD8A, $FD17, $FE62), independent entry conventions and record alternatives. More activity play unlikely to help. No terminal exhaustion claim.

## Round 1 redirect · pass-001b

[Decision review, exact residual and evidence](redirect/r1-title/report.md). [R1-title, R1-hook and R1-mixed](leads.json) ready together. Only unknown [7E7E,7E82) proposed Static Code. Normal matching replay resolves the earlier hook boundary. No accepted edits in redirect.

### Round 2 disassembly result · pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

All 387 internal regions have evidence and cover the file contiguously. 24,215 Code and 41,337 non-code (11,907 Data, 678 Text, 28,752 Image). 6,050 Observed bytes from 2,956 saved ROM instruction roots including assisted play. 59,502 Static. No new replay. Reused [scenario ledger](scenarios.json) covering both games, final activities, reward and return.

| Physical bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |4698|3494|0|
| PRG 1 |8091|101|0|
| PRG 2 |6024|2168|0|
| PRG 3 |5402|2790|0|
| CHR 0 |0|8192|0|
| CHR 1 |0|8192|0|
| CHR 2 |0|8192|0|
| CHR 3 |0|8192|0|

[Independent review and handoff](pass-002-review.md) · [lead history](leads.json). Verified R1-title as a skipped Static selector test at $FE6E with no entry claim, R1-hook as observed $D89F initialization, R1-mixed as pose, figure and screen data. Corrected the neighboring palette and menu source interpretation. map.validate, save and export passed. [pass-002 verification](pass-002-verification.json) confirms [generated source](../generated/pass-002/game.asm) byte-identical, ROM SHA256 5d2c0a69e65f1e9c6984025407f5a7198cbf5e1774d2f3a87883327520a91793, [map](../maps/pass-002.json) and state SHA256 a4ad47b0c4d1568e546aef8e786351bf45d79e19741eb68ef1e4f74968b46db6. Structural classification complete. Full current-source commentary and final editorial verification remain pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 2 redirect on pass-002. [Selector projection and remaining questions](redirect/r2-selector/report.md). No structural changes or residual bytes.
