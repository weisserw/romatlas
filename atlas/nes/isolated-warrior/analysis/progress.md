# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace dc8a593e, no prior checkpoint or leads. Baseline pending.

### Round 1 disassembly — incomplete

ROM classification: 99.76% (261538 / 262160 bytes classified; 622 bytes unknown).

35,917 code bytes, 225,621 data bytes including header and graphics. 8,417 code bytes observed across natural and artificial traces. All 574 regions have evidence. Editorial review pending. No incoming leads. [Baseline](baseline-verification.json), [first checkpoint](pass-001-verification.json), [controller provenance update](update.py) and [current verified checkpoint](pass-001b-verification.json). Internal validation passed. ROM hash dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb matched both rebuilds. [Current map](../maps/current.json), [source](../generated/pass-001b), [routes and traces](scenarios.json), [investigation](investigation.md), [gameplay](gameplay.md). No aggregate losses. Initial neutral input runs corrected by buttons array and verified with $5F. No new boundaries in corrected logs. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next inspect bank 11 residual dispatch and isolated snippets after commentary.

Unknown file offsets plus decimal lengths are 140D7+1, 1465B+1, 157A5+3, 17D40+599, 18FC0+1, 18FC6+1, 1947C+1, 1961D+5, 1A793+1, 1AA7F+1, 1B482+3, 1B9A7+1, 1BE09+1, 1D352+3.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4959|3228|5|
|PRG 11|711|6882|599|
|PRG 12|6245|1939|8|
|PRG 13|6772|1413|7|
|PRG 14|7565|624|3|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

## Round 1 — commentary active

Input pass-001b verified. Disassembly consumed and produced no lead IDs. Review all classified source.

Round 1 commentary complete on unchanged pass-001b. [Handoff](../commentary/progress.md), [questions](../commentary/uncertainties.md), [verified](../commentary/round1-verification.json). All 574 regions, 630 named units, 14 gaps explained. No lead IDs consumed or produced. Final audit pending.

## Round 1 — redirect active

Input pass-001b and current commentary. Investigate 622 residual bytes and review gameplay coverage.

### Round 1 redirect handoff

Pass-001b unchanged, 622 unknown. [r1a and r1b](redirect/r1a/report.md) recovered stacked dispatch, detached tail comparisons and two artificial boss introductions ([routes](scenarios.json)). [Leads](leads.json) added R1-FRAGMENT (597 bytes), R1-TAIL (11). 608 proposed, zero accepted yet. [Ledger](redirect/r1a/ledger) covers all gaps. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — disassembly active

Input pass-001b. Review R1-FRAGMENT and R1-TAIL against primary evidence.

### Round 2 disassembly — incomplete

ROM classification: 99.99% (262146 / 262160 bytes classified; 14 bytes unknown).

36,453 code and 225,693 data including header and graphics. All 598 regions have evidence. All 574 previous annotations retained unchanged. Observed code remains 8,417 bytes including artificial routes. [R1-FRAGMENT](redirect/r1a/report.md) verified 525 code + 72 data. R1-TAIL verified 11 code. All 608 additions Static only. [Checks and annotations](pass2.py), [lead history](leads.json), [investigation](investigation.md). Internal validation passed. [Map](../maps/pass-002.json) and [generated source](../generated/pass-002) validated and [rebuilt byte-identically](pass-002-verification.json) against dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Unknown file offsets plus decimal lengths are 140D7+1, 1465B+1, 157A5+3, 17D40+2, 18FC0+1, 18FC6+1, 1947C+1, 1A793+1, 1AA7F+1, 1B9A7+1, 1BE09+1. Reused [seven scenes, controls, boss introductions, bonus and ending](scenarios.json) without new execution. No gameplay path tied to the gaps. Review new material in commentary, then reconsider isolated returns, HUD increment and prefix only with discriminating evidence.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4959|3228|5|
|PRG 11|1236|6954|2|
|PRG 12|6250|1939|3|
|PRG 13|6775|1413|4|
|PRG 14|7568|624|0|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

## Round 2 — commentary active

Input pass-002 verified, 14 unknown. Carry pass-001b commentary by physical range.

Round 2 commentary complete at unchanged pass-002, no lead IDs consumed or added. [All 598 regions](../commentary/progress.md), 971 unit records, [verification](../commentary/round2-verification.json) passed. Prior phase preserved in round-1/commentary.

## Round 2 — redirect active

Input pass-002, 14 bytes unknown. Review residuals against accepted structural criteria.

### Round 2 redirect handoff

Pass-002 unchanged, 36,453 code, 225,693 data and 14 unknown. [Ledger](redirect/r2a/ledger) contains the eleven exact ranges and contexts. [R2-EXITS](leads.json) proposes five Static bytes in three independently reviewable groups, zero accepted by redirect. [Evidence and residual review](redirect/r2a/report.md) with [checks](redirect/r2a/verify.py). No new execution. [Progression](scenarios.json) and [verified source](../commentary/round2-verification.json) unchanged. No toolkit issues found ([report](toolkit-issues.md)).

## Round 3 — disassembly active

Input pass-002. Independently review R2-EXITS in three groups.

### Round 3 disassembly — incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Rounding masks six gaps. File offsets plus lengths are 140D7+1, 157A5+3, 17D40+2, 1A793+1, 1AA7F+1, 1BE09+1. 36,458 code and 225,693 data including graphics and header. 603/603 regions have evidence, all 598 prior regions preserved. [R2-EXITS](leads.json) verified five Static RTS bytes across three groups. [Checks](pass3.py), [comparisons](redirect/r2a/verify.py), [rationale](investigation.md). Reused [scenarios](scenarios.json), 8,417 observed code bytes including artificial routes. No new execution. Internal and exported map validation passed. [Map](../maps/pass-003.json), [source](../generated/pass-003), [byte-identical verification](pass-003-verification.json) against dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next review current source and reassess remaining gaps in redirect.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–6 each|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4960|3228|4|
|PRG 11|1236|6954|2|
|PRG 12|6253|1939|0|
|PRG 13|6776|1413|3|
|PRG 14|7568|624|0|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

## Round 3 — commentary active

Input pass-003 verified, nine unknown. Preserve previous commentary and carry reviewed ranges.

Round 3 commentary complete on pass-003. [Review](../commentary/progress.md) covers 603 classified regions and 976 unit records. Six gaps totaling nine bytes explained. [Byte-identical verification](../commentary/round3-verification.json) and reading copy refreshed. No new leads. Previous commentary preserved in round-2/commentary.

## Round 3 — redirect active

Input pass-003. Assess six residual gaps after R2-EXITS acceptance.

### Round 3 redirect handoff

Pass-003 unchanged, 262151 classified and 9 unknown. [r3a ledger](redirect/r3a/ledger), [compact rejection review](redirect/r3a/report.md), [results](redirect/r3a/results). Alignment controls, corrected draw comparison, switched return location and audio/HUD checks left all six intervals ambiguous. [Leads](leads.json) added and updated none, zero proposed or accepted in redirect. [Scenarios](scenarios.json) reused, no new execution. [Toolkit report](toolkit-issues.md) unchanged. Incomplete pending coordinator review.

### Coordinator rejection decision — pass-003

Reviewed [r3a](redirect/r3a/report.md), its ledger and script, the [r2a checks](redirect/r2a/verify.py), initial fragment decode and cited source. Reproduced the comparison results and byte assertions. The four even successors have mixed controls and no independent separator rule. The shot and part base addresses exclude the earlier bytes, but the completed loop and shared first return do not select a second exit. Bank switching invalidates only the analogous same-bank continuation. The duplicated drawing setup proves the JMP tail without discriminating the following byte. Unlike R2-EXITS these lack an independent wrap test, restored split paths or repeated matching call/return sequence. HUD storage is valid but no linked update or flags use corroborates the skipped increment. FA restores the audio stream, while the following 00 A8 lacks a separate register contract or trailer pattern. Exact fragment boundaries beyond it stand. Absence of execution was not a prerequisite. No productive revised test or gameplay route found. Accept terminal incomplete assessment with nine bytes unknown. No more lead IDs.

## Round 3 — final editorial acceptance active

Pass-003 unchanged. Check source-relative review locations, remaining named issues and full audit.

## Terminal handoff — Round 3, pass-003, classification incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Rounded percentage only. Unknown physical offsets including the header are $140D7, $157A5–$157A7, $17D40–$17D41, $1A793, $1AA7F and $1BE09. Four possible returns, a possible HUD increment and an uncertain audio/fragment boundary remain. [Rejection review](redirect/r3a/report.md) accepted above. All [leads](leads.json) verified across rounds. No pending productive recipe or blocker. Reopen on discriminating evidence as described in the review.

[Current map](../maps/current.json) matches [pass-003](../maps/pass-003.json), the internal store and frozen commentary baseline. 36,458 code bytes of which 8,417 observed including artificial routes, 225,693 noncode bytes. [Per-scenario limitations](scenarios.json) include stage 6 final sequence, stage 7 boss wait and assisted ending without full credits confirmation. [No toolkit issues found](toolkit-issues.md).

[Final editorial review](../commentary/editorial-audit.md) passed for all 609 entries including six explained gaps and 976 unit records. [Source](../commentary/source/game.asm), [symbols](../commentary/source/symbols.inc), [reading copy](../commentary/reading-after.asm), [audit](../commentary/audit.json) and [coordinator checks](current-audit.json) are current. Both checkpoint and edited assembly independently reverified byte-identical, map validation passed and input hash unchanged. [Document choices](../archive-options.json) retain all 11 additional plans, reports and historical handoffs. Six duplicate instruction files excluded from selection are byte-identical to current instructions. No archive, publication or cleanup performed.

## Round 4 disassembly — pass-004, complete under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [saved state](round-3/state.json) and current export both matched [pass-003](../maps/pass-003.json). Independent physical counts confirmed exactly six gaps totaling nine bytes. The user explicitly waived structural proof for those nine bytes alone. Applied map.annotate with generic Data, Manual provenance, confidence 0.5, no labels or CPU views. Meaning remains unknown. The [earlier review](redirect/r3a/report.md) still applies.

|PRG bank|Physical file range including header|Offset + length|Prior ambiguity|
|---|---|---|---|
|10|$140D7|82135 + 1|Return or separator before shot offsets|
|10|$157A5–$157A7|87973 + 3|Possible detached HUD increment or data|
|11|$17D40–$17D41|97600 + 2|Audio boundary or instruction fragment|
|13|$1A793|108435 + 1|Second return or separator before coordinate pairs|
|13|$1AA7F|109183 + 1|Return or separator after bank-changing transfer|
|13|$1BE09|114185 + 1|Return or separator after drawing jump|

All 603 prior regions preserved. The 609 regions now cover 36,458 code and 225,702 noncode bytes. Observed code remains 8,417 bytes including artificial routes. No new reachability claims, [scenario](scenarios.json) runs or [lead](leads.json) changes. All three prior leads remain verified.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–6 each|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4960|3232|0|
|PRG 11|1236|6956|0|
|PRG 12|6253|1939|0|
|PRG 13|6776|1416|0|
|PRG 14|7568|624|0|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

Internal validation passed before and after edits. [State](state.json), [export](../maps/current.json) and [pass-004](../maps/pass-004.json) match byte for byte. [Checkpoint verification](pass-004-verification.json) passed with a byte-identical rebuild and unchanged ROM SHA-256 dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off [pass-004 source](../generated/pass-004) for commentary review of the six Manual regions.

### Round 4 commentary handoff

Pass-004 unchanged. [Review](../commentary/progress.md) complete for 609 regions and 976 unit records, with [round 3](round-3/commentary/) preserved. [Six Manual ranges](../commentary/uncertainties.md) totaling nine bytes remain of unknown meaning under the user's generic Data exception. [Byte-identical verification](../commentary/round4-verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No lead changes or deferred source work. Final editorial acceptance pending.

### Round 4 redirect handoff

[Pass-004](../maps/pass-004.json) after commentary covers all 262,160 bytes continuously. [Closure review](investigation.md#round-4-redirect-closure) retains the r3a ambiguities for exactly nine user-authorized Manual Data bytes. Zero new proposals or map changes. All three leads remain verified with no IDs added or updated. No research or gameplay reopened. Return to coordinator for final editorial review.

## Round 4 terminal handoff — pass-004 accepted under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [validated map](../maps/current.json) retains 262,151 evidence-backed bytes. The other nine are the six user-authorized Manual Data ranges in the round 4 table above. [Retained conclusions](investigation.md#round-4-redirect-closure) explain their unresolved meaning. No change to observed execution or [scenario limitations](scenarios.json). No leads added, updated or outstanding. [No toolkit issues found](toolkit-issues.md).

The [checkpoint](pass-004-verification.json) and [commented source](../commentary/source/game.asm) rebuilt byte-identically. The [strict audit](../commentary/audit.json) and [final review](../commentary/editorial-audit.md) passed for 609 regions and 976 unit records. [Reading copy](../commentary/reading-after.asm) and [coordinator checks](current-audit.json) are current. Internal state, map, checkpoint map and frozen baseline match. The ROM hash is unchanged.

[Archive options](../archive-options.json) preserve the fallback record and the verified game description. Checked the toolkit document-selection rules against both trees. Fourteen additional documents retain prior reports, plans and commentary handoffs. Nine omitted instruction copies are identical to the current files. Ready for archive. No archive execution, publication, toolkit edits or cleanup performed.
