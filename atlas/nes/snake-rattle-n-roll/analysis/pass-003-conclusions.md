
## Round 3 · disassembly · pass-003

Classification complete under the user's explicit structural proof exception for physical decimal offset/length pairs `[[12754,1],[16211,1],[21849,1]]` only. [Preflight and annotations](pass3/annotate.py) checked this exact complement independently in the loaded store's file, current export and pass-002 before edits. [Prior state](pass3/state-before.json) matches [pass-002](../maps/pass-002.json). All 819 prior records remain unchanged.

MMC1 PRG [0,1,2,3]. Manual generic Data #820 file $31D2 / CPU $B1C2 (R1-mover), #821 $3F53 / $BF43 (R1-shake), #822 $5559 / $D549 (R1-axis). Each is one $60 with unknown meaning, no label and zero confidence in an inferred role. The [prior review](redirect/r2-returns/handoff.md) found the first two tails return elsewhere and the third helper already returns on both paths. A spare RTS and a standalone byte remain indistinguishable. The exception settles classification only. [Lead history](leads.json) remains blocked on those interpretations pending independent evidence. No new gameplay or reachability claim. [Coverage](scenarios.json) remains 4,319 PRG starts spanning 9,269 bytes, 7,486 natural bytes and 300 separate RAM PCs.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 721 | 8192 | 0
PRG1 | 6820 | 1372 | 8192 | 0
PRG2 | 5761 | 2431 | 8192 | 0
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22151 | 43401 | 65552 | 0

822 annotated regions, 35 labels.

[Store](state.json) validated before edits, after annotation and after reload. [Counts](pass3/report.py) checked equality with [export](../maps/current.json) and [pass-003](../maps/pass-003.json). Portable validation passed. [Fresh source](../generated/pass-003/game.asm) rebuilt [byte-identically](pass-003-verification.json), also checked with cmp. [Toolkit report](toolkit-issues.md) retains one missing feature NES-01, no known bugs or blockers. Scratch 8 KiB, 20 GiB free. Commentary next for pass-003, including the three explicit exceptions. Editorial acceptance pending.

## Round 3 · terminal handoff · pass-003 accepted with three Manual exceptions

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Structural evidence covers 65,549 bytes (22,151 Code and 43,398 Data). The user authorized generic Manual Data for exactly [[12754,1],[16211,1],[21849,1]] in decimal physical file offsets and lengths. These three $60 bytes bring mapped Data to 43,401. The [rejection review](redirect/r2-returns/handoff.md) remains valid. No new evidence distinguishes a return instruction from a standalone literal. Meaning and reachability remain open. No ready [lead](leads.json) or pending phase remains.

The validated store, portable map, [checkpoint](../maps/pass-003.json) and frozen commentary inputs match. [Checkpoint rebuild](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) both matched the unchanged ROM. The [review](../commentary/review.json) covers all 822 regions and 1,133 fragments. See [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [editorial findings](../commentary/editorial-audit.md) and [limits](../commentary/uncertainties.md). NES-01 remains a nonblocking [missing feature](toolkit-issues.md).

[Archive options](../archive-options.json) preserve the exception and game profile. Checked all 28 Markdown files against the toolkit selection rules. Twelve additional results and handoffs selected, six superseded instruction copies omitted. No archive, cleanup or publication performed. Scratch 8 KiB, 20 GiB free.
