# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized workspace (no checkpoint), no incoming leads. Separate phase worker assigned.

### Round 1 disassembly handoff

ROM classification: 100.00% (32784 / 32784 bytes classified; 0 bytes unknown).

| Physical range inclusive | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header 0000–000F | 0 | 16 | 16 | 0 |
| PRG0 0010–200F | 6836 | 1356 | 8192 | 0 |
| PRG1 2010–400F | 5451 | 2741 | 8192 | 0 |
| CHR0 4010–600F | 0 | 8192 | 8192 | 0 |
| CHR1 6010–800F | 0 | 8192 | 8192 | 0 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. map.validate passed. [State](state.json) contains 88 contiguous Static regions with evidence, 78 labeled, 12287 code and 20497 other bytes. [Export](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). SHA-256 of verified map 3b6b0aff49ce3ba0df4124492bba206c19cedf4064284614f966855102b75951.

[Investigation](investigation.md) follows vector paths and all three indirect NMI destinations, excludes inline sound data and identifies paired alternative pulse entries with unresolved callers. No incoming leads. [Scenarios](scenarios.json) cover title, Start, flight, menu choices and artificial eggs, lava, wave rollover and Game Over. [Execution samples](r1coverage.json) cover 3272 distinct PCs, 6985 instruction bytes, mixed artificial and natural. [Toolkit report](toolkit-issues.md) records one confirmed input schema bug NES-01, worked around with full button arrays. No blocker.

Structural pass complete, full project incomplete pending commentary and independent editorial review. Next review the current source throughout, including $F99D/$F9A6/$F9C6 alternative entries, $FBFD dual use and $E829 adjacent data. Add readable branch, routine and variable explanations and verify fresh checkpoint.

## Round 1 · commentary active

Input pass-001. Coordinator checked contiguous classified intervals and matching map digest and reported percentage. No lead IDs.

### Round 1 commentary handoff

Input pass-001, output [maintained source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm). [Verification](../commentary/verification.json) byte-identical, read refreshed. [Review](../commentary/review.json) spans all 88 regions in 237 units with checked physical extents and label locations. All 5,606 instructions and all data covered, no remaining ranges. ROM classification unchanged at 100.00% (32,784/32,784). See [scope](../commentary/progress.md) and [limitations](../commentary/uncertainties.md) for alternative pulse entries, unmatched boundary byte, unused counters and provisional visual meanings. No lead IDs consumed or proposed. Independent editorial acceptance and final audit pending.

## Round 1 · redirect active

Input pass-001 and verified commentary, no incoming lead IDs.

### Round 1 redirect handoff

[Pass-001 review](redirect/r1-static/handoff.md) and [checks](redirect/r1-static/result.txt) confirm zero unknown, 32,784/32,784 classified (100.00%). No incoming, added or updated leads. No structural changes. Independent static graph, stream timing and split table checks support boundaries. Correct PulseSweepOne wording at editorial acceptance since the first tick selects index 8. Physical execution correction supersedes earlier totals. The 3,272 contextual entries spanning 6,985 bytes before deduplication represent 1,974 distinct physical instruction starts and 4,238 bytes after accounting for overlap. One confirmed [toolkit issue](toolkit-issues.md), NES-01 worked around. Final editorial review and verification pending.

## Round 1 · terminal handoff, whole ROM complete

ROM classification: 100.00% (32784 / 32784 bytes classified; 0 bytes unknown).

Input and final structural checkpoint [pass-001](pass-001-verification.json), unchanged through [redirect](redirect/r1-static/handoff.md). No leads consumed, proposed or pending in the [ledger](leads.json). Internal map.validate and stock map validate both passed again. All 88 regions have static evidence. The final [source](../commentary/source/game.asm) includes the sweep correction. [Editorial acceptance](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed for 237 reviewed units with byte-identical output and refreshed [reading copy](../commentary/reading-after.asm).

The corrected sample union covers 1,974 starts and 4,238 instruction bytes. Natural runs covered 3,254 bytes and artificial runs 3,731 with 2,747 in common. This does not establish natural execution of all code. [Open meanings](../commentary/uncertainties.md) include animation interpretations and alternative audio entry use. [NES-01](toolkit-issues.md) is one confirmed input bug with a working button-array workaround. No blockers. Document selection and US metadata are in [archive options](../archive-options.json). No archive or publication performed.
