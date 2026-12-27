# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001b

No incoming leads. [Final counts and complement](pass1/final-counts.md) and [checkpoint](pass-001b-verification.json). The local [graph](pass1/graph.py) walks only observed roots, supported vectors, dispatch, selected IRQ and independent routine contracts. [Map builder](pass1/annotate.py) plus [small additions](pass1/extra.py) preserve physical locations. Do not rerun on current nonempty state.

* Reset $FEE7 (SEI, PPU initialization), NMI $FB3C (stack/register save, RTI), IRQ $F36D (indirect $F5) in fixed PRG15. Static discovery with reset [0,1,14,15] reported 28 candidates, 14 references, no diagnostics at budget 200. Supplemental observed discovery with three vector offsets under gameplay [14,13,5,15] reached the adapter's 1000 visited cap, with indirect $F36D and $808B unresolved. No classification inferred from that cap. Cross-check from [live samples](scenarios.json) using the toolkit OPS table and a bounded finite graph of physical PCs. Only conflict at $9FFF (see NES-1). MMC3 $FDD1 writer, $FD2D/3B sound switch/restore, $FD49 through $FDC1 bank loaders dictate effective low nibble at $A000. $8000 holds 14 in gameplay, $C000 is independently switched sample storage. Calls bypassed by static continuation assume return in caller window, supported by the save/restore trampolines. Some game logic uses PRG13 as the default window ($FF59, $FCF7) with temporary overrides.
* $807F/$808E double class numbers for adjacent null-plus-eight dispatch blocks ending before $8038. analysis.pointers hypotheses $1C026 count 8 under [14,13,7,15] agree. Handler use of $52,X and parallel arrays plus balanced tails corroborate. IRQ services save registers, manipulate PPU/MMC3 and return through restores. Separate static routines include $A6F5 PRG8 palette cycling every 8 ticks, PRG13 $AE61 mask-dependent tile path and $B334 grid scan, $8050 slot free, $80E6 actor search, $E4E1 paired calls with preserved A via $02, $E701 command queue, $E816/$F364 bank trampolines, $F945 PPU page fill, $FFBD vblank wait. No claim of actual selection for these contracts.
* Bulk inspection included direct references and screen copy routines ($F308, $F91F, $8A88), little-endian words, recurring tile sequences and masks, ordered fields, palette quartets, DMC descriptors, code and bank edges. Generic data groups include unresolved inner layouts and runout, without asserting exact tables. Review wide groups against indirect consumers in commentary. PRG13 $A0FB looks like JSR $5030 in isolation but ORA $A0FB,Y at $A133 and next handler at $A0FE support three constants. No RAM execution used.
* Natural menu, advanced and duel branches yielded broad game-state coverage. $A2 patch and victory branch tested from snapshots, with [war result](pass1/epilogue.png) and [next match](pass1/surrender.png). Sampling eventually added little versus static closure. First attempted full 180-frame trace timed out at 30s and was discarded before a new session. Use buttons arrays in NES adapter. Earlier single-button keys were ignored, producing idle credits.
* Redirect should compare leftover JMPs against bypassed conditional and join patterns, inspect standalone RTS clustering and possible references, and examine BRK interrupt stack semantics at $EA9F before classifying. These need a stronger structural argument than isolated valid opcodes. The observed split instruction is a representation issue, see [NES-1](toolkit-issues.md), not ambiguous execution. Preserve both physical parts. No toolkit modifications.
ROM classification: 99.99% (262125 / 262160 bytes classified; 35 bytes unknown).

31420 code, 230705 non-code, 846 evidenced regions, 37 labels. 10014 observed mapped bytes.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |0|8192|0|
| PRG 1 |0|8192|0|
| PRG 2 |917|7275|0|
| PRG 3 |1531|6661|0|
| PRG 4 |0|8192|0|
| PRG 5 |0|8192|0|
| PRG 6 |0|8192|0|
| PRG 7 |0|8192|0|
| PRG 8 |4522|3670|0|
| PRG 9 |533|7659|0|
| PRG 10 |5166|3026|0|
| PRG 11 |634|7558|0|
| PRG 12 |503|7689|0|
| PRG 13 |6935|1244|13|
| PRG 14 |4770|3420|2|
| PRG 15 |5909|2263|20|
| CHR total |0|131072|0|

Unclassified physical intervals [start,end) in hex, including header offsets

`1A010–1A012`, `1A188–1A189`, `1A370–1A373`, `1A6FA–1A6FD`, `1AB9E–1AB9F`, `1AE0A–1AE0B`, `1AE95–1AE96`, `1B144–1B145`, `1CA97–1CA98`, `1E00F–1E010`, `1E348–1E34B`, `1E4B6–1E4BA`, `1E752–1E753`, `1EAAF–1EABB`

 4810 sampled instruction offsets, 10017 instruction bytes including split operand.

## Round 1 · commentary

[Source](../commentary/source/game.asm) documents the class dispatch, packed grids, interrupt chains and common bank trampolines. The fourth dimension write in LoadCastleBounds is STA CastleInsetY,X. FinishCastleBounds consumes the other three values from the stack. The physical split remains unknown in the structural map. [Four questions](leads.json) cover all 35 residual bytes, with local evidence and independent checks. No other missing direct destinations found among 14,763 classified instructions. See [uncertainties](../commentary/uncertainties.md) and [review scope](../commentary/progress.md).

## Round 1 • redirect

[Input review and complete 35-byte ledger](redirect/r1/ledger.md) on pass-001b. Reconciled [leads](leads.json) exactly against internal complement, 25 proposed Static bytes split across C1-joins (12), C1-interrupt (12) and R1-queue (1). Seven other singletons remain materially ambiguous (C1-returns). The remaining three are an observed noncontiguous instruction blocked by NES-1 (C1-split). No edits to structural classifications. [Revised progression tests](scenarios.json) after prior aim snapshot shortcut showed corrupted display. [Method and changes](redirect/r1/plan.md). Selected artificial traces are local evidence only.

## Round 2 · disassembly pass-002

Restored pass-001b. [Bank-aware test](pass2/verify.py) with PYTHONPATH=analysis/pass1, [decoded comparisons](pass2/results.txt), [incoming evidence](redirect/r1/ledger.md) and [lead outcomes](leads.json). All new coverage is Static with no entry assumed. Effective windows [14,13,*,15] for PRG13 and [14,*,*,15] for fixed PRG15, * unresolved. Physical end exclusive.

* C1-joins verified 1A370–1A373, 1A6FA–1A6FD, 1E348–1E34B. Branches A359/A6E5/E333 land exactly after the redundant jumps. At A370 the other arm's BEQ enters the same decrement with FootprintIndex already set. A6F0 initializes its own Y and returns through the stage caller's stack. E33E is the extension path already used below the wave limit. The paired control boundaries and established destinations distinguish these from incidental operands. Also 1E4B6–1E4B9 pairs with E4AA as inverse rendering wrappers. E492 sets direct mode and E479 clears it, as paired around ClearBothScreens. Both preserve the caller frame and require no register arguments. No evidence for an extra exit at E4A9.
* R1-queue verified 1E752–1E753. Head test 8B/8D and E761 packet call recur with jumps over empty returns at E73E/E759. E761 returns on tile, run and unknown command paths, and the unbounded caller balances its additional push of 02. The loop repeat immediately before E742 replaces the budget BCC before E760. This exact correspondence supports a retained RTS over a separator, without extending to unrelated singletons.
* C1-interrupt verified 1EAAF–1EAB5 and 1EAB5–1EABB. ServiceSimpleVideo ends EA9E and ClearWorkingRam starts EAAB. Exact FB3C saves in A/X/Y order and inverse Y/X/A restores matching EA8B, FB58 and FC84 independently support an interrupt shell. BRK is terminal. An ordinary return at EAA6 skips the first PLA, displaces both remaining pulls and leaves saved A in RTI's status slot. No working handler or stack repair inferred. A padding interpretation alone fails to explain the complete inverse tail.
* All four destinations were mapped instruction starts. No unclassified continuation. The [rejection review](redirect/r1/ledger.md) remains applicable to seven possible returns or separators, including the bounded sprite boundary. [NES-1](toolkit-issues.md) still blocks the other three. [Scenarios](scenarios.json) cover battle, building, duel, advanced maps and artificial loss, continue and hard ending. No changed route hypothesis for these gaps, no new execution or input edits. Prior sample counts below refer to pass1, with supplementary [redirect evidence](redirect/r1/visits.txt) separate.

[Verification](pass-002-verification.json) byte_identical true. [Checkpoint](../maps/pass-002.json) matches saved state and current export. All prior regions unchanged.
ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

31445 code, 230705 non-code, 853 evidenced regions, 37 labels. 10014 observed mapped bytes.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |0|8192|0|
| PRG 1 |0|8192|0|
| PRG 2 |917|7275|0|
| PRG 3 |1531|6661|0|
| PRG 4 |0|8192|0|
| PRG 5 |0|8192|0|
| PRG 6 |0|8192|0|
| PRG 7 |0|8192|0|
| PRG 8 |4522|3670|0|
| PRG 9 |533|7659|0|
| PRG 10 |5166|3026|0|
| PRG 11 |634|7558|0|
| PRG 12 |503|7689|0|
| PRG 13 |6941|1244|7|
| PRG 14 |4770|3420|2|
| PRG 15 |5928|2263|1|
| CHR total |0|131072|0|

Unclassified physical intervals [start,end) in hex, including header offsets

`1A010–1A012`, `1A188–1A189`, `1AB9E–1AB9F`, `1AE0A–1AE0B`, `1AE95–1AE96`, `1B144–1B145`, `1CA97–1CA98`, `1E00F–1E010`, `1E4B9–1E4BA`

 4810 sampled instruction offsets, 10017 instruction bytes including split operand.

## Round 3 · pass-003 · manual exception

[Pass check](pass3/verify.py) and [results](pass3/results.txt) confirm that pass-002 left exactly the following physical offsets and lengths in decimal including the header. User authorization replaces structural proof for these ten bytes alone. IDs 854–862 are generic Data, Manual, unknown meaning, confidence 0 for the data interpretation.

| PRG | Offset + length | Prior unresolved interpretation |
| --- | --- | --- |
| 13 | 106512 + 2 | C1-split operand |
| 13 | 106888 + 1, 109470 + 1, 110090 + 1, 110229 + 1, 110916 + 1 | C1-returns |
| 14 | 117399 + 1 | C1-returns |
| 14 | 122895 + 1 | C1-split opcode |
| 15 | 124089 + 1 | C1-returns |

[Round 2 review](redirect/r2/ledger.md) still applies. Seven RTS encodings could be separators. The observed STA $05A4,X spans $9FFF–$A001 under [14,13,7,15]. Its noncontiguous physical spans remain unrepresentable as one instruction under [NES-1](toolkit-issues.md). The administrative designation provides no new structural or execution evidence. No lead reopened or gameplay repeated.

[Pass-002 bank counts](pass2/counts.md) retain all evidence-backed totals. Per-bank changes below give the only revised rows. All other banks, header and CHR retain zero unknown and zero exceptions.

| PRG | Code | Evidence-backed non-code | Manual exception | Unknown |
| --- | ---: | ---: | ---: | ---: |
| 13 | 6941 | 1244 | 7 | 0 |
| 14 | 4770 | 3420 | 2 | 0 |
| 15 | 5928 | 2263 | 1 | 0 |
| Whole ROM | 31445 | 230705 | 10 | 0 |

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user exception accounts for ten classified bytes. Both validators passed and [pass-003](pass-003-verification.json) rebuilt byte-identically.
