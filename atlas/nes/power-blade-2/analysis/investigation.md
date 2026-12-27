# Investigation ledger

See [round 3 closure](redirect/r3/handoff.md) for the final disposition of the two ambiguous bytes.

## Round 1 disassembly — incomplete

Verified raw baseline once. Restored empty state, used api.describe, emulator capabilities, vectors E9C7/E5B9/E640 with bank 15 fixed, static discover_context budget 40000 returned 45 candidates with zero diagnostics. The NMI and IRQ save registers and reset disables rendering, polls vblank and clears memory. Mapper stores stop simple propagation. [scan1.py](scan1.py) records the extended physical traversal and annotations. Run read-only with python3 analysis/scan1.py round1obs against this ROM. The write mode was for the empty initial map only. [d1.py](d1.py) and [scenarios](scenarios.json) document debugger inputs, successful snapshots by replay, hypotheses and patches. No incoming leads. No reachability inferred from structural classification.

[round1obs](round1obs.json) preserves all 9795 sampled contextual roots. Instruction-only zero-detail tracing intentionally discarded 910451 details, zero aggregate drops over 97 frames. Of 8556 coverage keys (natural and patched separated), 5641 distinct physical opcode locations, 3800 with natural evidence, 1841 only patched. Artificial is a context flag. Restore from clean select for each stage. Only actual sampled opcodes marked Observed. Full PRG slots per hit group in saved contexts. Reset slots 0,1,14,15. $ECA7/$ECAB use MMC3 selectors 6 and 7 in mode zero and adjacent pairs. Fixed views leave irrelevant low slots unresolved. Inline $CA0B through $C84F and $C97E/$FD10 doubles index, pulls stacked PC and jumps via $02. Handler arrays bounded by following code, shared handlers and matching state contracts. $B116 in pair 8 and $F1C9 through $C8C7 in pair 10 rewrite caller return PCs for immediate arguments. Static traversal stops at dispatch and skips exact consumed bytes. Reviewed discontinuities including always-taken branches at file $1CD36, $1D593 and $156E2. No opcode conflicts or unhandled unofficial paths remained. Generic data based on non-code patterns and neighboring control boundaries, no claim every byte belongs to the same resource. The CHR extent comes from inspection and MMC3 pattern selection, separate from gameplay coverage.

Natural play reached the menu, stage 1 movement and attacks and password grid. Later stage selection, arena and dialogue, and ending tests used RAM. Late ending composition was incomplete. Repeating stage starts brought limited new coverage. Redirect should recover split indirect handler extents and contracts in mixed gaps $3173–3FC5 (split lookup near $3B58), $F976 and $FC5F (JMP indirect), inspect bank 8 class and action handlers around $117A7 and bank 9 mixed tail $13AF6 and follow IRQ selection into $1E826. Distinguish table boundaries from adjacent code and establish return/mapper contracts before expanding. [Exact remaining intervals](gaps-001.txt). No terminal exhaustion claim.

Internal map.validate, save and export succeeded. [pass-001 report](pass-001-verification.json), [map](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm) validated and rebuilt byte-identically against workspace SHA-256. Every classified region has evidence. Editorial review pending. [Toolkit issues](toolkit-issues.md) records one confirmed protocol discrepancy NES-01, worked around via buttons arrays, no blocker. No toolkit changes.

ROM classification: 94.24% (247064 / 262160 bytes classified; 15096 bytes unknown).
Code 43725 data including CHR and header 203339 observed code bytes 11952 regions 1967 labels 72

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|4183|3756|7939|253|
|PRG 01|2405|2093|4498|3694|
|PRG 02|3|8189|8192|0|
|PRG 03|476|7716|8192|0|
|PRG 04|6|8186|8192|0|
|PRG 05|129|8063|8192|0|
|PRG 06|284|7864|8148|44|
|PRG 07|1630|5117|6747|1445|
|PRG 08|1659|3587|5246|2946|
|PRG 09|4949|171|5120|3072|
|PRG 10|6805|720|7525|667|
|PRG 11|6807|715|7522|670|
|PRG 12|2228|5567|7795|397|
|PRG 13|102|8090|8192|0|
|PRG 14|5436|2264|7700|492|
|PRG 15|6623|153|6776|1416|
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

## Round 1 redirect handoff

Pass-001, unchanged 15,096 unknown in 177 gaps. [R1 handoff](redirect/r1/handoff.md), [exact ledger](redirect/r1/ledger.json), [leads](leads.json). R1-flow, R1-contract and R1-data ready together for independent disassembly review, 7,999 code and 7,095 data proposed, none accepted here. R1-pending blocked on isolated $60 at 16ADE and 1EFEF. Continuous ending reached credits through mode 0, [scenarios](scenarios.json). [Toolkit](toolkit-issues.md) one known confirmed NES-01 worked around, no new issue or blocker.

## Round 2 disassembly — incomplete

Input pass-001. [Independent checks](pass2check.py) use the cached configured decoder lengths, original map and [ledger](redirect/r1/ledger.json) to partition physical gaps and recheck targets. Run python3 analysis/pass2check.py without write. Restored state via map.load, inspected api.describe. See [R1 evidence](redirect/r1/handoff.md) and [lead history](leads.json).

* R1-flow verified 7,647 code and 444 data bytes. All new branches and direct transfers align with instruction starts, including fixed calls into selected pairs via ECA7. IRQ writes in fixed code handle CHR selectors and counters. Checked eleven split lists including F3AA against corresponding indexed operands, column separations, handler boundaries and shared returns. Checked IRQ list offsets and track handler words. Each new inline site calls B1AA, B23A or B294 in pair 8 with immediate Y=2 or 4 before B116 updates the stacked PC at $0103,X and $0104,X. Resume matches instruction starts.
* R1-contract verified 352 bytes. Inspected individual disassemblies against signed position arithmetic, parallel clipping checks, stack wrappers, timer loops, fixed exits and adjacent register contracts. The five NOP loop at file 1F985 jumps to its own start. No live caller asserted.
* R1-data verified 6,651 bytes. Checked each supplied reference as a mapped read and inspected parameter patterns, directories and neighboring transfers per [residual reads](redirect/r1/residual.txt). Uniform FF at FFDB runs through the pair boundary. Indexed data may include neighboring parameters with unresolved format. These verified batches require no replay unless contradicted.
* R1-pending blocked. [Remaining physical intervals](gaps-002.txt). At file 16ADE, pair 10/11 CPU AACE, both sign paths join before JMP C8E5. At 1EFEF fixed EFDF the bank call tail jumps to $8000 and the next addressed return is EFE0. Neither byte receives a new control edge. [Comparisons](redirect/r1/survey.txt) support possible spare returns but adjacent code and a single $60 cannot distinguish isolated padding. No forced fetch would decide this. Redirect could check an independently established shared wrapper layout or computed entry if found. No terminal judgment here.

Reused [scenarios](scenarios.json) for natural stage 1 and menu, artificial later stages, encounters and [continuous ending](redirect/r1/ending.json) through mode 0. No remaining progression obstacle linked to either gap, no unchanged replay. All ending fetches agree with mapped starts, 14 instructions (31 bytes) newly classified Observed. Union of sampled opcode locations is 5,744 (3,800 natural), 12,191 instruction bytes including 208 already classified Static and kept as such. 3,487 additional instructions structurally classified overall. No inference of natural use from patches.

All regions have evidence. Internal validate, save, export and fresh checkpoint succeeded. [Map](../maps/pass-002.json), [assembly](../generated/pass-002/game.asm), [byte-identical verification](pass-002-verification.json). Next review full current source in commentary including 11 split lists, inline barriers, IRQ and audio commands. [Toolkit issues](toolkit-issues.md) NES-01 array workaround remains, no new findings. Free 22 GiB and scratch 196 KiB before and after.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
Code 51724 data including CHR and header 210434 observed code bytes 11983 regions 2230 labels 95

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|4189|4003|8192|0|
|PRG 01|3452|4740|8192|0|
|PRG 02|3|8189|8192|0|
|PRG 03|476|7716|8192|0|
|PRG 04|6|8186|8192|0|
|PRG 05|129|8063|8192|0|
|PRG 06|284|7908|8192|0|
|PRG 07|2949|5243|8192|0|
|PRG 08|4373|3819|8192|0|
|PRG 09|6768|1424|8192|0|
|PRG 10|6868|1324|8192|0|
|PRG 11|6829|1362|8191|1|
|PRG 12|2561|5631|8192|0|
|PRG 13|102|8090|8192|0|
|PRG 14|5507|2685|8192|0|
|PRG 15|7228|963|8191|1|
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

## Round 3 disassembly under the user-authorized batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This total includes two manual exceptions. Structural evidence supports 262158 bytes, comprising 51724 code and 210434 non-code. The user authorized generic Data with Manual provenance only for the verified physical complement of pass-002, subject to a ten-byte ceiling. Subtracting all classified regions from the entire file including the header gave exactly `[[92894,1],[126959,1]]` in decimal offset and length pairs. No new structural or execution evidence was obtained.

* File $16ADE (92894, length 1), PRG 11, CPU $AACE with [10,11,14,15]. The spawn tail jump leaves no required extra return.
* File $1EFEF (126959, length 1), PRG 15, CPU $EFDF with [*,*,14,15]. The dispatch selects $EFE0 independently of this byte.

Both $60 bytes retain unknown meaning. An isolated RTS and non-code remain plausible at each site. The [R2 review](redirect/r2/handoff.md) and the blocked structural status of [R1-pending](leads.json) stand. No other leads changed. Reopen either site only on new supporting evidence. No gameplay or research repeated. Prior [scenario results](scenarios.json) and 11983 observed code bytes are unchanged.

[Pass-003 verification](pass-003-verification.json) confirms a byte-identical rebuild from the [new checkpoint](../generated/pass-003/game.asm). The [map](../maps/pass-003.json) and internal state validated and match SHA-256 `9c379df2e0269afeaf19a5a4aa057a37a790b84ee224afc28f8b179b0ae2b4b2`. All 2230 prior regions match the [pass-002 state backup](state-pass-002.json). Only two map.annotate additions were made, IDs 2231 and 2232, confidence zero. Generated assembly differs only by the two Manual Data headers and spacing. [Toolkit issues](toolkit-issues.md) retains NES-01, resolved operationally with buttons arrays. No new blocker. Commentary review for pass-003 remains separate.

Manual bytes are included once in the classified column. Other data includes the header and CHR.

|Bank|Code|Other data|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG 00|4189|4003|0|8192|0|
|PRG 01|3452|4740|0|8192|0|
|PRG 02|3|8189|0|8192|0|
|PRG 03|476|7716|0|8192|0|
|PRG 04|6|8186|0|8192|0|
|PRG 05|129|8063|0|8192|0|
|PRG 06|284|7908|0|8192|0|
|PRG 07|2949|5243|0|8192|0|
|PRG 08|4373|3819|0|8192|0|
|PRG 09|6768|1424|0|8192|0|
|PRG 10|6868|1324|0|8192|0|
|PRG 11|6829|1362|1|8192|0|
|PRG 12|2561|5631|0|8192|0|
|PRG 13|102|8090|0|8192|0|
|PRG 14|5507|2685|0|8192|0|
|PRG 15|7228|963|1|8192|0|
|CHR 00|0|8192|0|8192|0|
|CHR 01|0|8192|0|8192|0|
|CHR 02|0|8192|0|8192|0|
|CHR 03|0|8192|0|8192|0|
|CHR 04|0|8192|0|8192|0|
|CHR 05|0|8192|0|8192|0|
|CHR 06|0|8192|0|8192|0|
|CHR 07|0|8192|0|8192|0|
|CHR 08|0|8192|0|8192|0|
|CHR 09|0|8192|0|8192|0|
|CHR 10|0|8192|0|8192|0|
|CHR 11|0|8192|0|8192|0|
|CHR 12|0|8192|0|8192|0|
|CHR 13|0|8192|0|8192|0|
|CHR 14|0|8192|0|8192|0|
|CHR 15|0|8192|0|8192|0|

Handoff to commentary for the two Manual Data records. Disk free 21 GiB, scratch 196 KiB.
