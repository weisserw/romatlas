## Round 1 disassembly • incomplete • pass-001b

ROM classification: 99.90% (261907 / 262160 bytes classified; 253 bytes unknown).

|Area|Code|Data incl. header, CHR and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7085|1014|8099|93|
|PRG 1|5655|2537|8192|0|
|PRG 2|7102|1068|8170|22|
|PRG 3|6123|2049|8172|20|
|PRG 4|0|8192|8192|0|
|PRG 5|1107|7085|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|1338|6852|8190|2|
|PRG 9|0|8192|8192|0|
|PRG 10|3364|4775|8139|53|
|PRG 11|3655|4518|8173|19|
|PRG 12|0|8192|8192|0|
|PRG 13|4711|3469|8180|12|
|PRG 14|5765|2401|8166|26|
|PRG 15|6762|1424|8186|6|
|CHR 0–15 each (8 KiB)|0|8192|8192|0|
|Whole ROM|52667|209240|261907|253|

 1672 regions, 1672 evidence annotations, 46 labels. 44 gaps.
3974 distinct physical instruction starts
5204 distinct physical instruction starts

Counts from nonoverlapping internal roles. Controller-only then combined observed starts above. Combined observed spans 11119 bytes. The remaining code is static. No editorial review yet. No incoming lead IDs. no toolkit issues found [report](../toolkit-issues.md).

Baseline verified once. Initialized empty state loaded. Internal map.validate, map.export and map.save succeeded in both batches. [Intermediate pass-001](../pass-001-verification.json) 259283 classified, 2877 unknown, then [final pass-001b](../pass-001b-verification.json) following residual review in the same pass. Both verified byte-identical with input SHA256 98a180a3c7b99bf05d3ad991e1ca458f56af79c332b7f65e28478dcbc86f6680. Current [checkpoint](../../maps/pass-001b.json) SHA256 c0a0fa78c5e770dc1f2e7107ca92df178c80f0d0ac8e5613862b16b8ca181ed1, [generated assembly](../../generated/pass-001b/game.asm), diagnostics empty.

[Scenarios](../scenarios.json) give frame counts, patches, sampled starts, route-specific captures and replay scripts in analysis/r1. See [gameplay](../gameplay.md). Natural title through takeoff, banking, attack and aircraft. Artificial briefing selectors, maze, gallery, fortress attack and explosion escape, congratulations score. No claim of natural late progression or credits. Detail capacity zero, aggregate drops zero on completed traces. Partial loops cut during selectors 4 and equipment 5, no coverage relied on from those iterations. Practical progression and repeated samples now mostly return known code. No understood need for register injection. Snapshots local. The duplicate natural snapshot path failed after trace save, original flight.snap preserved. Replay script now writes a distinct name.

[Scanner](scan.py), [closure](close.py), [annotations](build.py), [gap followup](finalize.py) record evidence, not resume commands. Power-on [15,15,15,15] RAM0 at $6000 and no high PRG RAM. Reset $E001 maps 1E011, NMI $E072 and IRQ $F010 fixed in page 15. Static discovery RPC from reset (limit 1, default 1000 budget, use_observed false) returned 12 candidates and seven references with no diagnostics. Continued with bounded local official-opcode closure over physical backing and contextual fetch roots, verifying branches, rejecting conflicts and using the fixed pair [14,15] after setup. Mapper writes and transient contexts matter. $E9C8 saves and replaces low page, $EA09 second, $EA4A pair. $E9EA/$EA2B/$EA74 unwind. Tags $90+page at slot bases cross-check restoration. Normal low pair [0,1], [2,3] via $D8DC into $CF51, [10,1] for briefing and $AE2E, [10,5] finale, [8,3] maze, [13,3] gallery, [11,12] audio. Static views are representative entry contracts for the mapped instruction bytes, not complete per-cycle bank trajectories. Recheck nonexecuting slots at accessor/wrapper boundaries before interpreting references. Contextual roots in *.json.gz retain sampled views.

$E7EE doubles A and pops stacked return to index inline words then jumps via $02. Audio $8EE2 in page 11 does likewise via $EB. Treat as barriers and check targets against adjacent handler starts, same-selector tables and code ownership. 134 inline spans checked with analysis.pointers, independently supported by dispatch and aligned handlers. Example $75CC physical has 34 entries to the first body including late gallery handlers in [13,3]. $855A in briefing consumes inline data addresses instead. No claim every selector is used. Physical $1BEEB cycle bounded by CMP #7, corresponding message IDs and common selector writes establish a separate start-mode routine despite uncertain caller. Additional isolated contracts in finalize.py include paired bank wrappers and A/Y countdown helpers.

Non-code evidence includes declared CHR, ASCII footer, screen, palette, audio and object runs. Checked candidate references, adjacent consumers, repeated records, no conflicting accepted flow. Apparent calls in data at $8E37, $14960, $1728D and $1F20E fit palette, tile updates, audio and numeric records respectively. Generic data does not imply exact formats. First sweep [gaps](first-gaps.txt) narrowed by inspecting runs including $35A7–3AAE and standalone flow. [Final residual](unknown.txt) uses physical hex half-open intervals.

Next commentary should review full current source, especially static bank assumptions, small constants and handler names. Redirect should distinguish patterned $887–8D6 from actual entry via bank 0 $8877. Transfers at physical $6E9/$6EC, selector words and wrapper $1C368 conflict with apparent four-byte tuples and unofficial opcode at target. Resolve intended role via indexed consumers and selector conditions. Check standalone $778E in [13,3] against branch destination and countdown siblings, $15482 in [10,1] against existing $948F/$94CC instruction boundaries, and $149A7 pointer prefix against nearby briefing reads. Tiny RTS, INY and constant islands require discriminating structure, beyond straightforward closure. No terminal exhaustion assessment.
