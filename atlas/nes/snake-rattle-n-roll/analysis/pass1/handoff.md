## Round 1 disassembly • pass-001 • incomplete

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical. map.validate succeeded, internal [state](state.json) and [portable checkpoint](../maps/pass-001.json) saved with [generated source](../generated/pass-001/game.asm). No incoming leads. No attempt supersedes existing work.

ROM classification: 99.98% (65537 / 65552 bytes classified; 15 bytes unknown).
Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 715 | 8186 | 6
PRG1 | 6817 | 1370 | 8187 | 5
PRG2 | 5758 | 2430 | 8188 | 4
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22145 | 43392 | 65537 | 15

816 annotated regions, 816 with evidence, 32 labels. 4319 distinct PRG instruction starts covering 9269 bytes, 300 RAM PCs counted separately. Natural PRG instruction bytes 7486 .
Unknown physical file ranges inclusive 023B–0240, 2834–2836, 31D2–31D2, 3F53–3F53, 530F–5311, 5559–5559

The table uses physical 8 KiB banks. Data includes the header and CHR transfer sources. Instruction coverage counts complete decoded intervals at contextual PRG starts, distinct from structural coverage. Labels and editorial review are preliminary. [Scenarios](scenarios.json) contain replay inputs, release intervals, RAM edits, captures and incremental PRG gains. [Gameplay notes](gameplay.md) distinguish sources from tested routes. Natural single and simultaneous play, pause, artificial completion into level 2, stages 3/5/8/10/11, boss and ending. Further ordinary variants gave diminishing new structure. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no bugs identified, no checkpoint blocker.
