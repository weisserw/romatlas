# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Structural review and reachability
Reset $E250 [0,1,14,15], NMI $EF17 permanent and IRQ $8014 in bank 14 after initialization. Reset SEI/stack/PPU/clear loops and NMI save/restore agree with vector types. Static discovery 40 instructions from reset/NMI and no diagnostics. Expanded via map1.py using RPC decode length and official-opcode checks. Accepted fetched starts from contextual aggregates only, verified slot arithmetic and no aliases, retained one actual view per observed start and alternatives in scenario files. Static closure through branches, same-slot and resident calls, regular returns, IRQ handler and mode tables. PRG14 at $8000 with PRG15 at $E000 throughout normal execution after setup. No inference of dynamic CHR nametable use. Switchable slots unknown unless required. Static paths have no independent reachability claim.

$8501 doubles A, pulls return and jumps via $13/$14. Inline $E2D6 and $EF4B tables consumed via $9F and $9D end at zero break and NMI epilogue respectively. Handlers agree with mode setup or NMI work and return paths. Other $8501 sites stopped. $FF34 and $FEF3 read next word, adjust stacked return by two, save $BFFF or $DFFF and install A for $A000 or $C000. $FF75 also consumes a word and installs A/Y for C/A. Initial pass without that barrier hit illegal opcodes and was discarded. Final graph 18572 instruction starts, no illegal encodings, overlapping starts, missing observed starts or collided barriers. Unobserved bank calls require adjacent immediate plus coherent target flow. Static script was for empty round-one input only. Preserve state for subsequent rounds.

Reviewed bank prefixes by byte sampling, repeated rows, sequential bank signatures, terminal boundaries, nearby instruction runs, and comparison against flow/inline references. E.g. bank 13 mixed dense bits and mirrored OAM-like tuples end with $80 before PPU read at $DACD. Banks 0 and 2 mix character-like codes and addresses ending before coherent code. Banks 10–12 tile and pointer patterns, 4 packed values and 5/15 alternating bit runs. No single format claimed and DPCM possibility unresolved. Data intervals and specific reasons in map. Mixed gaps remain, particularly code-rich PRG8 with no clear window contract for most routines.

### Replay notes and next work
[Checklist](scenarios.json) supplies frame recipes and trace links. *1.json scenario files hold analysis.contexts plus trace.summary, zero aggregate drops, no retained event detail by design. Opening used capacity zero. Later windows retained aggregates with detail filter Read cpu capacity zero. Snapshot restores followed by trace clear and explicit buttons. Preliminary single-button GB-style syntax produced neutral input, confirmed via $4016 and NES session implementation. Use buttons array. Initial long tracing timed out, replaced by short windows. Context pagination ends at next_offset == total. The opening demo also showed field and band after neutral title timeout. No classification from these exploratory results.

$CC9F in PRG12 decrements $B6 and borrows from $B7. PRG14 $8525 compares $07B6 with 3, $8548 compares $690/691. $8531 requests $1A then increments for third quarter. $856E stores winner/loser and selects scene $1E in $A1. $F41E requests mode in $9F then increments $A6. $ECC8 loads scene and waits on $A5. $ED0A branches to reset for scene $2D. These contracts motivated artificial transitions. Regular return trace overlaps artificial clock window, reset reused startup and extra play mainly repeated field movement. Further progression needs scene/roster setup analysis, particularly playoff opponent fields $0606,$060D onward. Check PRG1 $D0C3 scene logic and PRG13 $DACD menus. Follow indirect dispatch arrays in PRG6/7, recover effective A/C bank pairs via $ECB8, $FE58 and $FExx mapping writes, then test PRG8 callers. More static expansion requires per-call bank analysis and inline extent review beyond this pass. No incoming lead IDs.

## Redirect 1, pass-001

[Attempt r01-flow](redirect/r01-flow/results.md) extends pass-001 with reviewed inline barriers, effective bank pairs, entry contracts, score comparisons, ending threshold and exact gap analysis. [Three ready proposals](leads.json) for one combined review. See [routes](scenarios.json). Credits unconfirmed, no reason to repeat long neutral runs. The one-byte skipped EA has a separate competing-entry review. No classification changes.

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

## Round 2 redirect

[Review](redirect/r02-review/results.md) confirms static grid call order and finds a timer shortcut past the stadium. Artificial scene $2E expiration reaches title through mode $18. No remaining classification leads or rejections. See review for editorial corrections.
