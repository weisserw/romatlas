# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized workspace, no checkpoint or leads. Baseline pending.

### Round 1 disassembly handoff, incomplete

Verified baseline reused. Saved state, validated internal map and exported current.json. [Pass-001 verification](pass-001-verification.json) confirms byte-identical [source](../generated/pass-001) with [checkpoint map](../maps/pass-001.json) equal to current. [Investigation](investigation.md) records structural evidence, uncertainty and next tests. [Scenarios](scenarios.json) covers menus, arena combat, boss intros and artificial terminal screens. No incoming leads. Confidence strongest for fetched boundaries and delimited tables, lower for generic data semantics. Full commentary and redirect outstanding. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 99.99% (262134 / 262160 bytes classified; 26 bytes unknown).

Code 36677, including 6879 fetched bytes. Data 225457. All 727 regions carry evidence, 51 labeled.

| PRG (decimal) | Code | Data | Classified | Unknown | Fetched |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 3097 | 5095 | 8192 | 0 | 1395 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 3298 | 4894 | 8192 | 0 | 409 |
| 4 | 6500 | 1686 | 8186 | 6 | 0 |
| 5 | 6563 | 1629 | 8192 | 0 | 124 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 138 | 8054 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 4760 | 3416 | 8176 | 16 | 140 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 1905 | 6287 | 8192 | 0 | 301 |
| 14 | 3215 | 4977 | 8192 | 0 | 1549 |
| 15 | 7201 | 987 | 8188 | 4 | 2961 |

Header 16 data. CHR 0–15 each 8192 image data. Both fully classified.

Unknown physical start + decimal length (hex starts)

- $08994 + 3
- $098B8 + 3
- $16030 + 3
- $1622F + 2
- $162B0 + 2
- $16334 + 2
- $163C2 + 2
- $16C60 + 1
- $16CD3 + 2
- $16D67 + 2
- $1EA15 + 4

Round 1 disassembly continues from pass-001 for the newly sourced controller shortcut and playing beyond boss banners. No lead IDs yet.

### Round 1 final disassembly handoff, pass-001b, incomplete

[Checkpoint](pass-001b-verification.json) confirms byte identity after fresh internal validation and export. [Source](../generated/pass-001b) and [map](../maps/pass-001b.json) supersede pass-001. The natural Circuit Warp route and three artificial boss fights added 527 instruction starts, 1215 fetched bytes within existing code. [Routes and live IDs](scenarios.json), [new evidence](investigation.md) and [incremental totals](d1/upgrade.log) document the gain. All 11 unresolved islands and prior redirect tests remain. Nine counted audio records now have direct consumer evidence. Commentary should use pass-001b. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
ROM classification: 99.99% (262134 / 262160 bytes classified; 26 bytes unknown).

Code 36677, including 8094 fetched bytes. Data 225457. All 843 regions carry evidence, 61 labeled.

| PRG (decimal) | Code | Data | Classified | Unknown | Fetched |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 3097 | 5095 | 8192 | 0 | 1415 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 3298 | 4894 | 8192 | 0 | 509 |
| 4 | 6500 | 1686 | 8186 | 6 | 406 |
| 5 | 6563 | 1629 | 8192 | 0 | 451 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 138 | 8054 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 4760 | 3416 | 8176 | 16 | 334 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 1905 | 6287 | 8192 | 0 | 365 |
| 14 | 3215 | 4977 | 8192 | 0 | 1638 |
| 15 | 7201 | 987 | 8188 | 4 | 2976 |

Header 16 data. CHR 0–15 each 8192 image data. Both fully classified.

Unknown physical start + decimal length (hex starts)

- $08994 + 3
- $098B8 + 3
- $16030 + 3
- $1622F + 2
- $162B0 + 2
- $16334 + 2
- $163C2 + 2
- $16C60 + 1
- $16CD3 + 2
- $16D67 + 2
- $1EA15 + 4

Round 1 commentary active from pass-001b. No redirect leads yet.

### Round 1 commentary handoff

[Commentary progress](../commentary/progress.md), [uncertainties and redirect tests](../commentary/uncertainties.md), [byte-identical rebuild](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). All classified source reviewed. No new scenarios or map changes. Pass-001b counts and exact 26-byte residual above remain unchanged. No toolkit issues found. Final editorial audit pending.

Round 1 redirect active, pass-001b with verified commentary. No previous lead IDs.

### Round 1 redirect handoff • r1-slots

[Pass-001b](pass-001b-verification.json) and verified commentary unchanged. [Seven new ready leads](leads.json) propose 8 data and 18 code bytes, zero accepted in redirect. Exact 26-byte residual, bank totals, annotations and observed counts above still apply. [Review](redirect/r1-slots/review.md) combines new stream and handler constraints with the [gap ledger](redirect/r1-slots/check.log). Review R1-return independently as weakest. No new gameplay. Next phase is independent disassembly. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Produced R1-results, R1-awards, R1-exits, R1-player, R1-shot, R1-gray and R1-return. Round 2 disassembly active from pass-001b with those seven leads.

## Round 2 disassembly, pass-002

All seven leads verified as Static. [Independent checks](d2/check.py), [results](d2/check.log), [prior source review](redirect/r1-slots/review.md) and [annotations](d2/accept.py) document the exact boundaries. [Validation](d2/accept.log) succeeded. All previous regions preserved. No retry warranted absent conflicting use or evidence of an entry. File offsets below include header and are inclusive hex.

- R1-results $1EA15–18. Player counts 1 and 2 read split columns from biased bases in fixed bank 15. R7 selects bank 9. Each stream independently expands to 960 tiles plus 64 attribute bytes, contiguous from $A821 to $ACE2 exclusive.
- R1-awards $16CD3–D4 and $16D67–68. Bank 11 uses $16 as collector 0/1, saves ActorParam and aims at each indexed X and Y=$17. Bank 5 kind 23 tests both X endpoints by that parameter. The following wrapper and category bytes exclude longer lists.
- R1-exits $08994–96 and $098B8–BA. In [14,5,4,15] these JMPs match 178 mapped exits and end at indexed behaviors 80 and 109. The final shard word and called corner initializer RTS independently bound the starts. $A01F restores $1E and retains the outer return. Correct the second old source note about a preceding table.
- R1-player $1622F–30 and $162B0–B1. Bank 11 STX $17 at $A1DA/$A25B matches LDX before DEX/BPL to $A1BF/$A240. Hit exits and miss branches skip both reloads.
- R1-shot $16334–35 and $163C2–C3. The same reloads between dispatch exits and DEX/BPL to $A2D3/$A361 repeat the player sequence in both shot loops. All four back edges land on the same slot flag test after LDX #$1F. This supports copied instructions even though neither shot loop saves target $17. Outer source X uses $16.
- R1-gray $16030–32. JSR from bank 11 to fixed $E43B clears grayscale and balances the stack before $A023 initializes scan state. Caller return retained. Bank 5 branch alias excluded. A data interpretation lacks a consumer and would leave a precise helper call at the scan boundary unexplained.
- R1-return $16C60. Bank 11 $AC50 is the only second RTS without dispatch selection among 123 adjacent pairs checked in $A6C5–B4FF. That exception limits any selection claim. Four distinct selected peers place a bare return immediately before the identical HitPlayer wrapper. The indirect dispatch inherits a JSR return word. The preceding attack already ends at $AC4F. A pad would align nothing at $AC51 and lacks parallels among the other pairs. Accept as lower confidence standalone RTS. Both kinds 26/27 bypass it.

No natural use inferred for these sites. Reused [scenarios](scenarios.json) covering mode selection, arena, Circuit Warp, artificial combat across all three circuits and artificial terminal screens after the stalled corridor. No new execution. Forcing entry would not distinguish code from data. [Map](../maps/pass-002.json) matches state and current export. [Rebuild](pass-002-verification.json) is byte identical. Structural classification complete. Current-source commentary and final editorial verification still pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 36695, including 8094 fetched bytes. Data 225465. All 854 regions carry evidence, 72 labeled.

| PRG (decimal) | Code | Data | Classified | Unknown | Fetched |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 3097 | 5095 | 8192 | 0 | 1415 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 3298 | 4894 | 8192 | 0 | 509 |
| 4 | 6506 | 1686 | 8192 | 0 | 406 |
| 5 | 6563 | 1629 | 8192 | 0 | 451 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 138 | 8054 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 4772 | 3420 | 8192 | 0 | 334 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 1905 | 6287 | 8192 | 0 | 365 |
| 14 | 3215 | 4977 | 8192 | 0 | 1638 |
| 15 | 7201 | 991 | 8192 | 0 | 2976 |

Header 16 data. CHR 0–15 each 8192 image data. Both fully classified.

Round 2 commentary active from pass-002 after all seven R1 leads accepted as Static. Carry pass-001b review from archived local round copy.

Round 2 [commentary handoff](../commentary/progress.md) complete from pass-002. Full prior commentary preserved under round-1. Reviewed all eleven changed ranges and their dependencies, with 854 reviewed entries and 1,244 units across the full ROM. Fresh byte-identical verification passed, reading copy refreshed. No structural changes or new execution. Final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 2 redirect active from pass-002 and matching commentary. Seven R1 proposals resolved, empty unknown complement.

Round 2 redirect complete at pass-002. [Boundary review](redirect/r2-boundaries/review.md) checked transfer destinations and the inherited scratch contract. All seven R1 leads retained, none produced, no structural frontier. Unchanged 262160 classified and zero unknown. Final editorial acceptance active.

Round 2 final editorial acceptance complete on unchanged pass-002, no new leads or deferred ranges. [Handoff](../commentary/progress.md) covers the redirect scratch clarification and [audit](../commentary/audit.json) of 854 regions and 1,244 units. Fresh byte-identical rebuild passed and reading copy refreshed. No toolkit issues found.

## Terminal handoff — round 2, pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Current audit](current-audit.json) records 36,695 code and 225,465 non-code bytes. Observed code totals 8,094 bytes across the recorded scenarios including artificial states. Bank 11 $AC50 remains a lower-confidence static return. No natural ending route or exhaustive execution claim. [All seven leads](leads.json) verified. No new proposals. Both map validators passed, current and frozen region records agree, and both generated and commented images matched input byte for byte. Checked the [reading copy](../commentary/reading-after.asm) against current source and verified independent full partitions for regions and units. See [editorial acceptance](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md).

[Selection](../archive-options.json) preserves both redirect plans and conclusions and the previous commentary handoff and uncertainties. Only superseded copies of phase instructions are marked for omission. All 19 Markdown files accounted for. No archive or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
