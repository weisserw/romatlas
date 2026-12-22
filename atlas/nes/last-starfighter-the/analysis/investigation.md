# Investigation ledger

## Round 1 — structural batch
No inherited leads. Verified [pass-001](pass-001-verification.json) after baseline, map.validate, export and stock validation. Byte-identical. See [handoff](d1/handoff.md) and [scenarios](scenarios.json).
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Physical bank|Code|Data including images and padding|Classified|Unknown|Observed instruction bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|PRG 0|7258|934|8192|0|4262|
|PRG 1|4489|3703|8192|0|2150|
|PRG 2|0|8192|8192|0|0|
|PRG 3|4|8188|8192|0|4|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|Total|11751|53801|65552|0|6416|

All intervals are physical via CPU minus $7FF0 in $8000–FFFF. See [current map](../maps/pass-001.json) for individual offsets and [listing](d1/list) for exact gap boundaries. The iNES header fixes CHR at file $8010 through $1000F. Mapper 3 CHR selection at $80EB leaves PRG identity invariant. The four hardware pattern pages are image backing, independent of per-tile use.

* Static discovery from NMI $8006, reset $8081 and IRQ $8067 with [0,1,2,3] and budget 10000 stopped at indirect dispatches $8044, $8067, $88B5. Rejected apparent opcodes $80D5, $88C5, $88CA–CB. $897B consumes the nested caller return address and advances it twice to pass a word. $88CD/$8962 install IRQ/NMI, $88D9 schedules the next task, $9F80 tail-calls that allocator. $8871 uses split slot addresses $057D/$059D and $8935 saves the next continuation. Other inline words supply sprites, sound or display records. $83A5 and $86CB use separate sentinel protocols. [Graph](d1/graph.py) combines accepted coverage roots and fixed-context decoded successors with these barriers. All fetched starts align, no overlaps or unofficial opcodes retained.
* Independent helper evidence includes $8000 closed scheduler loop, $80FA and $818C transfer setup, $8199 inline row decoder, $843C paired-coordinate distance tests, $8737 alternate display arguments, four unit-step wrappers at $87F5/$8807/$882D/$883F, $8861 descending task clear and $ACB4 balanced register wrapper. $A680 masks object selectors to even offsets and JSRs a trampoline at $A6B5. The handler table points to shared motion, indexed object transitions and collision routines, plus $A4A5 returning directly through that JSR contract for repeated fallback slots. Actual use of those selectors is open. $AB63 follows loading and storing six, excluding apparent ORA in the adjacent mask array.
* Reviewed direct indexed references, inline consumers, signatures and neighboring control boundaries per [classification script](d1/classify.py). $A0A0–A0A1 is bounded by RTS and HUD entry, a KIL pair matching the next two column arguments. Generic data suffices. $B49F–E107 comprises paired note periods, repetitive timed streams, formation scripts and level pointer and tile runs. $E108 is fetched code. $E10C–F52E shows ascending literal tile sequences, repeated tile fields and four parallel descriptor arrays. Grouping is coarse, particularly around menu graphics, and does not establish original record divisions. $F52F uniform fill ends exactly before $FFC0 DMC address and 17-byte length programmed by $9DD4. Remaining fill ends at vectors. No conflicting code evidence. Progression and static closure leave no classification residual to target by repeating gameplay.
* Reproducibility follows [scenarios](scenarios.json). Simplified scripts assume fresh output paths. An early long tracing probe was superseded by three-frame windows after slower full capture and a pagination retry. Evidence uses bounded coverage pages stopping at total. No aggregate drops or execution-budget stops on retained branches. No toolkit issues found in [report](toolkit-issues.md).

## Independent review and final checks

[Redirect](redirect/r1-boundaries/investigation.md) confirmed the generic HUD pair, motion streams, stage and sprite boundaries. It also clarified the contact reads, skipped pose pointer and pursuit transition. The [controlled approach](scenarios.json) tests the landing branch after substituting probe data. It does not demonstrate landing through normal navigation. No structural change or new lead ID followed.

[Current checks](current-audit.json) use physical offsets in sorted order. All 689 annotated intervals tile the input without overlap. The 5,788 listing lines include 150 gap markers and 5,638 decoded instruction sites. Expanding their lengths gives precisely the 11,751 code bytes. The union of retained disassembly fetches expands to precisely the 6,416 bytes tagged Observed. Later redirect samples do not change that frozen metric. CPU windows use [0,1,2,3] throughout. Both map.load followed by map.validate and stock map validation passed.
