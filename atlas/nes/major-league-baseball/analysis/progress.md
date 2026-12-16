# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized workspace d97672de71c9, no baseline or prior leads. Output and verification pending.

## Round 1 • disassembly handoff

Verified [checkpoint](../generated/pass-001/game.asm). Fixed mapper 3, effective PRG [0,1,2,3]. Vector and state-table discovery plus delay, jump stubs and audio dispatch contracts cover PRG code. Repeated tile planes, records, strings and indexed tables cover remaining mapped bytes. [Investigation](investigation.md) records roles, reference checks and [exact RAM comparisons](d1/copy-check.json). Controller-only regular and All-Star selection, accelerated World Series lineups, synthetic batting, ninth-inning pitching and GAME SET/reset. [Handoff](d1/handoff.txt) directs commentary to explain the RAM overlays locally. Retain the gaps pending supported uploaded Code views.

ROM classification: 98.63% (64652 / 65552 bytes classified; 900 bytes unknown).

| Physical unit | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG 0 | 7638 | 554 | 8192 | 0 |
| PRG 1 | 7594 | 598 | 8192 | 0 |
| PRG 2 | 6325 | 1867 | 8192 | 0 |
| PRG 3 | 4386 | 3806 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 7292 | 7292 | 900 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Incomplete. All 155 internal regions carry Static evidence. Total 25,943 code and 38,709 non-code. File gaps [BC10,BD33), [BD77,BDCC), [BE01,C00D) hex are verified uploads with unsupported views. No incoming leads. [Scenarios](scenarios.json) retain 566 unique ordinary ROM instruction starts plus 34 RAM starts and 2,622 artificial ROM starts, counted independently with overlap possible. No aggregate drops. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Internal map.validate passed, state saved, maps/current.json exported. Map SHA256 80de1d0237fbaa5042c45025862c0cc407d40380c1a0cdb8a7621e35e04231b5. One blocking missing feature [NES-01](toolkit-issues.md), no confirmed or suspected bugs. Editorial review pending.

## Round 1 · commentary active

Input pass-001, map 80de1d0237fb. See [disassembly handoff](d1/handoff.txt). Full current-source review and verification pending.

Commentary output [verified source](../commentary/verification.json) 33e148e9e500 on unchanged pass-001, [reading copy](../commentary/reading-after.asm) refreshed. All 158 regions and 431 units reviewed, no pending readability ranges or incoming/new lead IDs. [Handoff](c1/handoff.txt) records overlay explanations, decimal and pitch findings. Editorial acceptance pending.

## Round 1 · redirect active

Input pass-001 and commentary 33e148e9e500. No prior lead IDs. Investigate the three gaps, mapping alternatives and remaining actionable questions.

Redirect 1 incomplete on unchanged pass-001. [Review and ledger](redirect/r1-overlay/review.md) and [handoff](redirect/r1-overlay/handoff.txt). 25,943 Code, 38,709 non-code, 900 unknown. Per-bank counts unchanged. 0 proposed or accepted. CHR1-UPLOAD blocked, no ready lead. The six-site walk and installed adapter tests establish four exact placements and the representation barrier. [Scenarios](scenarios.json) now include both pads selecting the hidden fourth row. Union of retained ordinary sample starts 656 ROM and 61 RAM, separate from prior artificial traces. [NES-01](toolkit-issues.md) remains the sole blocking missing feature. No suspected or confirmed bugs. No new verification required for unchanged source and map.

## Round 1 · terminal incomplete after rejection review

Coordinator reviewed the [primary checks and decision](terminal-handoff.md) against the exact complement, physical resolution constraints and copied instruction boundaries. The previous $0355 entry is corrected to $0356. CHR1-UPLOAD remains blocked only on NES-01, with no supported smaller proposal or productive test left. No second disassembly cycle. Final checkpoint pass-001 unchanged. Both store and portable map validation returned ok. [Editorial acceptance](../commentary/editorial-audit.md) incorporated the hidden choices and split affected review entries. [Audit](../commentary/audit.json) passed on source f76a1cabf19c, 158 regions and 441 units, refreshed reading copy and byte-identical rebuild. [Archive selection](../archive-options.json) preserves the terminal summary and rejection review alongside standard documents. No archive run.

ROM classification: 98.63% (64652 / 65552 bytes classified; 900 bytes unknown).
