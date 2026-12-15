# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no prior checkpoint or leads. Baseline pending.

## pass-001

Incomplete. [Investigation and handoff](investigation.md#round-1--pass-001-incomplete) records the four exact one-byte holes at $05957, $09928, $19781, $1C117. No incoming leads. [Gameplay](gameplay.md) and [scenario evidence](scenarios.json) include replayable natural and artificial routes, context hits, frame budgets and gains. 3,796 unique physical opcode starts observed in selected windows, spanning 7,578 instruction bytes. Trace detail disabled, aggregate drops zero. All 1,216 regions have evidence, 60 have labels. Editorial review pending. Code 31,238 bytes, data 230,918 bytes. Internal map validated and saved, portable map exported and stock validated. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically. [Map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). One confirmed controller request documentation/API mismatch in [toolkit issues](toolkit-issues.md), worked around, no blockers.

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

|Physical bank|Code|Data including images, padding and text|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|1285|6907|0|398|
|PRG 1|2068|6124|0|242|
|PRG 2|6131|2060|1|1548|
|PRG 3|531|7661|0|0|
|PRG 4|7049|1142|1|1470|
|PRG 5|531|7661|0|0|
|PRG 6|531|7661|0|0|
|PRG 7|531|7661|0|0|
|PRG 8|531|7661|0|0|
|PRG 9|531|7661|0|0|
|PRG 10|531|7661|0|0|
|PRG 11|1074|7118|0|199|
|PRG 12|5636|2555|1|1278|
|PRG 13|531|7661|0|0|
|PRG 14|263|7928|1|130|
|PRG 15|3484|4708|0|2313|
|CHR 0|0|8192|0|0|
|CHR 1|0|8192|0|0|
|CHR 2|0|8192|0|0|
|CHR 3|0|8192|0|0|
|CHR 4|0|8192|0|0|
|CHR 5|0|8192|0|0|
|CHR 6|0|8192|0|0|
|CHR 7|0|8192|0|0|
|CHR 8|0|8192|0|0|
|CHR 9|0|8192|0|0|
|CHR 10|0|8192|0|0|
|CHR 11|0|8192|0|0|
|CHR 12|0|8192|0|0|
|CHR 13|0|8192|0|0|
|CHR 14|0|8192|0|0|
|CHR 15|0|8192|0|0|

## Round 1 — commentary active

Input pass-001, no prior leads. Review the full classified source and explain the four open offsets.

## Round 1 — commentary complete

Input and output pass-001, no lead IDs consumed or produced. [Handoff](handoff-commentary-round-001.md) links all reviewed source, remaining interpretation limits and the four redirect questions. Reviewed 1,220 regions and 1,694 unit segments. Rebuild byte-identical, reading copy refreshed and no new [toolkit findings](toolkit-issues.md). Editorial audit pending. Counts and four open bytes unchanged. Next phase is redirect.

## Round 1 — redirect active

Input pass-001 and [commentary handoff](handoff-commentary-round-001.md). No incoming lead IDs. Investigate the four isolated bytes and review remaining structural questions.

## Round 1 — redirect complete, classification incomplete

Input and output pass-001. [Attempt r001-contracts](redirect/r001-contracts/review.md) combined split-PC and stack controls, bank alias checks, return-template comparisons and DMC bounds. [Handoff](handoff-redirect-round-001.md) and [leads](leads.json) record zero proposed or accepted bytes, no consumed or produced IDs, and no ready follow-up. Four unknown bytes unchanged. [Scenarios](scenarios.json) cover the ending. Existing map and commentary rebuilds remain byte-identical. No new [toolkit issues](toolkit-issues.md). Coordinator rejection review pending.

## Round 1 — coordinator rejection review accepted, final editorial checks active

Reviewed [r001-contracts](redirect/r001-contracts/review.md), its [primary tests](redirect/r001-contracts/check.txt), mapped operands, three palette tails, hook setter, split task stores and scheduler, engine loop and DMC pairs. Each renderer restores X and returns before the extra $60. The three actual hooks at gap+1 and the successful $8A2E split-PC control distinguish real entry support from a repeated layout alone. Copying an inert separator would preserve the same pattern. The fourth byte follows the unconditional restart at $C104. All twelve accepted returns after jumps have independent branches, and the five unsigned indexed pairs start at $C108. Neither precedent requires a return here or establishes alignment data. No live-caller prerequisite imposed. The unknowns are isolated individually, with no uniform tail or independently constrained data field to salvage. No revised method or actionable lead remains. Accept terminal incomplete at pass-001, subject to editorial verification. The third sample, $D7C0–$E3E5, crosses $E000, so correct the “last stream” explanation and matching review summaries.

## Round 1 — terminal handoff, incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

The rounded figure includes 31,238 code bytes and 230,918 data bytes. File $05957, $09928, $19781 and $1C117 each remain one unresolved byte. The [rejection review](redirect/r001-contracts/review.md) stands after primary evidence inspection and reproduction of the read-only test. No [ready leads](leads.json), pending phases or blockers remain. Input and output for editorial acceptance are [pass-001](pass-001-verification.json). Internal store and stock map validate, and both match the frozen commentary inputs. The [editorial audit](../commentary/editorial-audit.md) and [audit report](../commentary/audit.json) cover 1,220 reviewed regions and 1,694 units with a fresh byte-identical [verification](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). Earlier pending-audit notes describe historical handoffs. The [toolkit report](toolkit-issues.md) records one confirmed controller documentation mismatch with a working workaround. [Archive options](../archive-options.json) select both additional handoffs and the redirect plan and review. There are no disposable Markdown documents. No archive or publication performed.

## pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count uses the user-authorized batch exception for at most ten residual bytes. Physical file ranges [$05957, $05958), [$09928, $09929), [$19781, $19782) and [$1C117, $1C118) are Manual generic Data with unknown meaning. Code versus data is still ambiguous for each. Of 230,922 data bytes, 230,918 have structural support and four are manual exceptions. Code remains 31,238 bytes. All 1,220 regions carry explanations, 60 have labels. No changes to the 1,216 prior annotations or to the 7,578 observed instruction bytes. No new research, gameplay or lead IDs. [Handoff and rationale](manual-fallback.md) links the prior review.

Relative to the [pass-001 bank table](#pass-001), PRG banks 2, 4, 12 and 14 now contain respectively 2,061, 1,143, 2,556 and 7,929 data bytes. Unknown counts are zero in every bank. All other bank counts are unchanged. Internal validation, save, export, stock validation and [byte-identical verification](pass-002-verification.json) passed for [pass-002](../maps/pass-002.json). [NES-01](toolkit-issues.md) remains one confirmed controller documentation mismatch with a workaround, no blockers. Current-source commentary and editorial checks pending.

### Round 2 redirect closure

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Commentary and editorial checks](handoff-commentary-round-002.md) passed. [Redirect](handoff-redirect-round-002.md) confirmed an empty complement on unchanged pass-002. The four Manual exceptions retain their uncertainty. Zero proposed or accepted bytes in redirect, no ready leads and no further cycle.

### Round 2 final acceptance

Disassembly advanced pass-001 to pass-002. [Commentary](handoff-commentary-round-002.md) and [redirect closure](handoff-redirect-round-002.md) both used pass-002 as input and output. No phase consumed or produced lead IDs. Earlier pending checks are complete. The [prior rejection review](redirect/r001-contracts/review.md) still explains why the four bytes lack a proven role.

The [strict editorial audit](../commentary/audit.json) passed after correcting 492 unit links. All 1,220 regions and 1,694 units are reviewed. The [reading copy](../commentary/reading-after.asm) matches the verified assembly. Both [checkpoint](pass-002-verification.json) and [commentary](../commentary/verification.json) rebuilt byte-identically. The validated state, stock map, checkpoint and frozen commentary inputs share SHA-256 39114816a21bb4f32605572f7afedb014b4481add00b5a7626b360bd3a7dcfcb.

[Retention options](../archive-options.json) select the [manual fallback record](manual-fallback.md), both rounds of handoffs, the original investigation plan and review, and prior commentary findings. Only the three superseded round-one instruction copies are marked for omission. All remain local. No archive, publication or cleanup ran. [NES-01](toolkit-issues.md) remains worked around. No pending work or blockers.
