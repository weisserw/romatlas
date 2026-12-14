# Round 1 disassembly handoff

Single disassembly pass finished; ROM incomplete.

ROM classification: 79.14% (311215 / 393232 bytes classified; 82017 bytes unknown).

- Checkpoint **pass-001-final2**: [verification](pass-001-final2-verification.json), [counts/complement](round1/counts.json), [internal state](state.json), export `maps/current.json`, generated `generated/pass-001-final2/game.asm`. Validated and byte-identical; input unchanged.
- Game: George Foreman's KO Boxing. Natural initial match and representative mechanics, two-player profile, password edit/invalid response. Artificial source-backed stage4/8/11 live fights, final Larry Scott, both knockdowns and actual ending credits. [Scenario checklist](scenarios.json), [manual/routes](gameplay.md), [execution metrics](round1/execution-metrics.json). Belt attempt corrupt; no claimed visit or natural full run.
- Evidence-backed kinds:8195Code/37998Data/2878Text/262144Image.500 regions all evidence annotated.104 unknown ranges total82017 bytes; no full-source editorial completion claim.
- Validated connected work: vector/fetch-root code plus static direct paths and explicit JSR callee entry closure; last closure yielded zero.13 bounded fighter profiles,12-byte bout sequence,12 password triples. The comparator's additional3 groups overlap actual code; rejected45-byte data table, accepted narrower36-byte slice. Generic repeated data slices/tails classified after boundary/pattern checks; no blanket PRG-bank inference.
- Lead outcomes: **L001/L002 verified** profiles/password slice; **L003 blocked** clean postbout/NMI belt prerequisite (unchanged EE44 injection must not be repeated); **L004 ready** compact data formats/consumers; **L005 ready** mapper-return contracts for unknown code continuations. Ready recipes and links in [leads](leads.json), reasoning in [investigation](investigation.md). Redirect should follow connected consumers/mapper helpers; no terminal exhaustion review or user block claimed.
- Next phase: full current-source commentary, then redirect research. Resume current internal map, preserve artifacts; snapshots contain ROM backing and remain local. Phase servers stopped.
- **No toolkit issues found**: [persistent report](toolkit-issues.md). No toolkit edits/archive/publish/deletion.

| PRG bank | Code | Data | Text | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 1324 | 181 | 0 | 6687 |
| 1 | 0 | 156 | 2247 | 5789 |
| 2 | 0 | 0 | 0 | 8192 |
| 3 | 0 | 0 | 0 | 8192 |
| 4 | 0 | 0 | 0 | 8192 |
| 5 | 0 | 0 | 0 | 8192 |
| 6 | 0 | 225 | 0 | 7967 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 1307 | 0 | 6885 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 2945 | 0 | 5247 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 0 | 320 | 0 | 7872 |
| 14 | 2619 | 62 | 631 | 4880 |
| 15 | 4252 | 18 | 0 | 3922 |

Header16 classified Data; CHR banks0–31 each8192Image/0unknown. Percentage is100*C/T over entire physical file, not execution coverage.
