
### Pass 001 verified structural handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| Physical | Code | Data incl. image | Unknown | Fetched instruction bytes incl. operands |
|---|---:|---:|---:|---:|
| Header |0|16|0|0|
| PRG 0 |7271|921|0|4179|
| PRG 1 |7337|855|0|2814|
| PRG 2 |675|7517|0|163|
| PRG 3 |2119|6073|0|1119|
| CHR 0, 1, 2, 3 each |0|8192|0|0|
| Total |17402|48150|0|8275|

[Internal state](state.json) validated and [exported](../maps/current.json). All 531 regions have structural evidence, 53 labels. [Checkpoint](../maps/pass-001.json) and [generated source](../generated/pass-001/game.asm) passed [byte-identical verification](pass-001-verification.json) against input SHA256 97761b4e6c24de725faafba17f8309134339552a19fbfd9c99ca2b5ae28ef4b7. No prior redirect leads. [Investigation](investigation.md) describes fixed PRG graph, PPU routines and generic data limits. [Scenarios](scenarios.json) cover natural tournament and edited later stages, bonus play, boss and ending with 3998 sampled starts combined. No full natural playthrough. Structural classification complete, commentary and final review pending. Review generic constants at $8D07 and $9BCF when editing adjacent routines. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
