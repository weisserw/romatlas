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
