# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace with no baseline, checkpoint or prior leads. Output and verification pending.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

All 634 internal regions carry evidence. 44698 code and 217462 non-code bytes. Breakdown by kind {'Data': 69560, 'Code': 44698, 'Padding': 15231, 'Text': 1599, 'Image': 131072}.

Bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG 0 | 818 | 7374 | 8192 | 0
PRG 1 | 132 | 8060 | 8192 | 0
PRG 2 | 307 | 7885 | 8192 | 0
PRG 3 | 1596 | 6596 | 8192 | 0
PRG 4 | 3321 | 4871 | 8192 | 0
PRG 5 | 9 | 8183 | 8192 | 0
PRG 6 | 0 | 8192 | 8192 | 0
PRG 7 | 69 | 8123 | 8192 | 0
PRG 8 | 1250 | 6942 | 8192 | 0
PRG 9 | 1402 | 6790 | 8192 | 0
PRG 10 | 6539 | 1653 | 8192 | 0
PRG 11 | 1129 | 7063 | 8192 | 0
PRG 12 | 7938 | 254 | 8192 | 0
PRG 13 | 7737 | 455 | 8192 | 0
PRG 14 | 5558 | 2634 | 8192 | 0
PRG 15 | 6893 | 1299 | 8192 | 0
CHR 0–15 each | 0 | 8192 | 8192 | 0

duel.json adds 570 distinct PRG starts (570 in window).

duelout.json adds 952 distinct PRG starts (1428 in window).

retire.json adds 103 distinct PRG starts (457 in window).

sea.json adds 925 distinct PRG starts (1007 in window).

2550 distinct PRG instruction starts, 5067 observed instruction bytes. Other code is Static.

Structural classification complete in this pass. Independent review, full-source commentary and editorial completion remain pending. No incoming redirect lead IDs. Local D1-Dispatch, D1-Duel and D1-Data verified for structure or route as detailed in [investigation](investigation.md). No residual interval or pending classification lead. See [gameplay](gameplay.md) and [scenarios](scenarios.json). Trace windows use zero detail capacity with expected detail drops, zero aggregate drops, retained summary and contextual roots. Startup timeout detail was excluded. Only duel.json is natural among retained captures. RAM execution excluded. No unsupported general reachability claim.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, map.validate OK, saved [state](state.json), exported [map](../maps/current.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Input SHA-256 8a2247ff33435c9b8c697ed3f1253e24cda2421425639a4567d81a259321a9f9 unchanged. Map SHA-256 266a67336db0b407f7bb03371738db0ef1879c144be93f54182fc3a8079454c9. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### D1b · additional progression in round 1

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

D1b-Period and D1b-Ship verified. Prior per-bank counts, 44698 code and 217462 non-code unchanged. [Checkpoint pass-001b](pass-001b-verification.json) byte-identical from unchanged [map](../maps/pass-001b.json), same SHA-256 as pass-001. No new toolkit issues found ([report](toolkit-issues.md)). [Scenarios](scenarios.json) supersede earlier deferral. No incoming lead IDs.

Alternate period index 6 verified by $5A, Nassau and 1680 date after initial five-press trial still gave 1660. W3:F378 jumps to $A5A8 on contact (X=2 at W2:C856 restored through RAM dispatcher), also reached via F3CF. $A5A8 disables rendering and initializes from sailing RAM including $40/$46 and $63. Re-entered at stack-empty W3 sailing wait after 21000 cycles plus instruction alignment to avoid immediate NMI. Initial PC edit alone did not enter the routine. Retry, investigate twice and close for battle gave a moving combat display with gun reload. No retry needed. All four supplementary captures artificial, including sunset.json because reset retained artificial provenance.

[Validator](validate1b.py) with sunset contact contact2 battle arguments checked all eight captures against internal Code, decoded starts and physical views. Additional PRG starts in order 301, 92, 140, 970. Aggregate drops zero, zero detail capacity. Total 4053 distinct PRG starts covering 8083 bytes including earlier windows, no generic Data conflicts. Original structural provenance retained, supplemental observations recorded independently. Full-source commentary still pending.

## Round 1 · commentary active

Input pass-001b, all regions. D1-Dispatch, D1-Duel, D1-Data and extended scenarios reviewed for handoff. No incoming redirect leads. Verification and output pending.

### C1 handoff · round 1 commentary

Input pass-001b, output [commentary/source](../commentary/source/game.asm) and [refreshed reading copy](../commentary/reading-after.asm). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). All 634 regions covered, 474 distinct units. [Scope](../commentary/progress.md) and [limits](../commentary/uncertainties.md) include mixed data layouts, reused RAM and static entries. [Fresh verification](c1-verification.json) byte-identical. No additional scenarios, structural changes, deferred intervals or incoming/outgoing redirect IDs. Final editorial audit reserved. No toolkit issues found ([report](toolkit-issues.md)).

## Round 1 · redirect active

Input pass-001b and C1, no prior redirect IDs. Check structural coverage and outstanding questions.

### Round 1 · R01 redirect handoff

Input pass-001b and C1. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Internal state and frozen map agree on 44,698 code bytes and 217,462 non-code bytes. [Independent audit](redirect/r01/review.md) confirms coverage, view alignment, service directory spans and terrain geometry. Reused eight trace windows and [progression](scenarios.json) including retirement. No new runtime trial, map edits, proposed or newly accepted bytes. No incoming, added, updated or ready [lead IDs](leads.json). Clarify terrain tail and alternate vectors during final editorial review. [C1 verification](c1-verification.json) remains applicable to unchanged source. Final editorial audit and verification pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · final acceptance active

Pass-001b, C1 and R01. Zero unknown, no ready IDs. Apply R01 findings and check remaining editorial issues before audit.

## Round 1 · terminal handoff — whole ROM classified and editorially reviewed

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Final structural checkpoint [pass-001b](pass-001b-verification.json) with 44,698 code and 217,462 non-code bytes. Store and portable map validate with the configured binary. Both match the frozen commentary inputs and checkpoint map. [R01](redirect/r01/review.md) reproduced against the unchanged input, including the physical partition and eight trace windows. [Leads](leads.json) has no ready or pending IDs. No structural changes after C1. Execution observations cover 8,083 instruction bytes, including artificial encounters in [scenarios](scenarios.json). Natural entry and some field meanings remain [uncertain](../commentary/uncertainties.md).

[Final editorial acceptance](../commentary/editorial-audit.md) incorporated the R01 findings. [Audit](../commentary/audit.json) passed for 634 regions and 730 unit records. [Verification](../commentary/verification.json) matches the current [source](../commentary/source/game.asm) and original ROM byte for byte. [Reading copy](../commentary/reading-after.asm) checked against source. [Archive options](../archive-options.json) retain the additional R01 plan and review, with no disposable Markdown. Game identity and release evidence in [gameplay](gameplay.md). No toolkit issues found ([report](toolkit-issues.md)). No archive or publication performed.
