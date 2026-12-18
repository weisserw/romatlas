# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace, no baseline or prior leads. Output and verification pending.

## Round 1 disassembly · pass-001 verified

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

All regions Static. Physical half-open offsets include header. Header [0,16) 16 data. PRG 0 [16,8208) 6582 code and 1610 noncode. PRG 1 [8208,16400) 2421 code and 5771 noncode. CHR [16400,24592) 8192 Image. Each bank has zero unknown. Total 9003 code and 15589 noncode (7020 Data, 8399 Image, 170 Text). No incoming leads or rejected leads. No structural residuals. Individual table meanings, natural reachability and source commentary remain separate.

Evidence and reproduction in [classify1.py](classify1.py), [scenarios](scenarios.json) and [gameplay](gameplay.md). Boot vectors and installed NMI handlers supplied code roots. Consumer-checked PRG tables, compact course records, iNES layout and PPU pattern pages bound all other ranges. The menu, stroke play, match, swing, artificial holes 10 and 18, putting screen and round-end message were exercised. Further input permutations have no classification gain.

Configured release inspect and baseline verified [baseline report](baseline-verification.json). map.validate passed, map.save to analysis/state.json, map.export to maps/current.json and python3 run.py checkpoint pass-001 validated and rebuilt [generated source](../generated/pass-001/game.asm) byte-identically. [Verification](pass-001-verification.json) records map SHA-256 dcdf2faa68ae904d0577346d98ecedae6ce3796266351ca5693ad99b11fdf328 and ROM SHA-256 6a513d241e401258add8d56795c8cea13ca7104aad7915338e74c594a2d3387e. Next is independent source commentary and review including BIT overlaps. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 · commentary active

Input pass-001, no prior commentary. Review all classified source, including dual-entry BIT paths.

### Round 1 · commentary complete

Input pass-001. [Handoff](handoff-commentary-001.md) and [review](../commentary/review.json) cover 169 regions and 210 units with no unreviewed ranges. All nine BIT entries exposed. [Verified](commentary-001-verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No lead IDs consumed or produced. Redirect next. Editorial audit pending final acceptance.

### Round 1 · redirect active

Input pass-001 and [verified commentary](handoff-commentary-001.md). No incoming leads. Review remaining interpretations and structural consistency.

### Round 1 · redirect complete

Input pass-001, verified commentary-001. [Independent control and extent audit, controlled branch and ending trials](redirect/r1-nrom-01/results.md) found no classification conflict. No lead IDs added or updated. Zero unknown throughout, zero proposed or accepted changes. [Handoff](handoff-redirect-001.md) for editorial audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · terminal handoff, whole ROM classified

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json) unchanged through commentary and redirect. Configured release store and map validations both returned ok. Current map, internal state, checkpoint map and both frozen commentary inputs match SHA-256 dcdf2faa68ae904d0577346d98ecedae6ce3796266351ca5693ad99b11fdf328. Each physical byte belongs to exactly one Static region with evidence. Across eight saved JSON gameplay coverage samples, 1,116 distinct physical instruction starts fell inside code and none outside. Samples include assisted play and do not establish natural completion.

[Commentary acceptance](../commentary/editorial-audit.md) and [fresh audit](../commentary/audit.json) passed with a byte-identical rebuild, refreshed reading copy and all 169 regions and 210 units reviewed. [Redirect](handoff-redirect-001.md) closed without lead IDs or map changes. Two generic data uses, author intent and unassisted completion remain uncertain. No toolkit issues found. [Toolkit report](toolkit-issues.md).

[Archive options](../archive-options.json) retain both phase handoffs and redirect plan/results in addition to standard documents. No unrecognized scratch Markdown remains. No archive, publication or cleanup performed.
