# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Disassembly pass 001 — incomplete

ROM classification: 99.99% (262123 / 262160 bytes classified; 37 bytes unknown).

48444 code bytes (14226 observed, 34218 static), 213679 data including header, text and CHR. 1102 regions with evidence and 109 labels. 6884 distinct physical instruction starts observed in sampled windows. No editorial review yet.

| Physical | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 7266 | 923 | 8189 | 3 |
| PRG 01 | 6599 | 1593 | 8192 | 0 |
| PRG 02 | 3123 | 5069 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 6664 | 1522 | 8186 | 6 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 350 | 7838 | 8188 | 4 |
| PRG 07 | 1007 | 7185 | 8192 | 0 |
| PRG 08 | 6191 | 2000 | 8191 | 1 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 3036 | 5151 | 8187 | 5 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 6905 | 1269 | 8174 | 18 |
| PRG 15 | 7303 | 889 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unknown physical half-open ranges in hex including iNES header

`[004B1,004B2)` `[01E87,01E89)` `[0859C,0859D)` `[08CE0,08CE1)` `[0935F,09360)` `[09B21,09B22)` `[09BAE,09BB0)` `[0CFE0,0CFE4)` `[112D6,112D7)` `[186D2,186D3)` `[18B7F,18B82)` `[18C0D,18C0E)` `[1CBF9,1CC06)` `[1D643,1D644)` `[1DA6F,1DA71)` `[1DF19,1DF1B)` 

### Evidence and handoff

No incoming lead IDs. Baseline [verified](baseline-verification.json) once. Restored empty initialized store. Fixed PRG 15 vectors $E12D/$E000/$E3CD for NMI/reset/IRQ. Reset effective [0,1,14,15], later MMC3 mode with [14,variable,variable,15]. Initial static analysis.discover_context from $E000 limited to 100 instructions returned seven candidates through the early call barrier, including reset JMP $E014. [Graph](d1/graph.py) augments vectors with contextual debugger fetches, supported bank entry contracts and control-flow traversal. [Tables](d1/tables.py) and [contracts](d1/contracts.py) list reviewed static roots. Verify paired PRG 0/1 using bank prologue, runtime contexts and instruction crossing file $0200F. At 0:$A4C7 the call to $F465 temporarily sets slot C to 6 for $C003 then restores 1. Unneeded variable slots omitted from execution views. Trace JSON retains complete contextual evidence.

$EF0C and $EF32 pull the stacked return address to dispatch through inline little-endian words. No ordinary fallthrough. $E5BD through $E708 bounded by the mode index family including $A4/$A5 and subsequent routine. Smaller spans bounded by local handler bodies, parallel dispatchers and adjacent data. Targets corroborated by register and state use, matching indexed operations, common helper flow and exits. $C79D in PRG 1 always branches because its eight masked choices are nonzero. Parallel bank 4/8/12 JMP slots include null destinations, classified structurally only. Static routines include disconnected variants with matching object-field, audio, PPU and bank-switch contracts. [Builder](d1/build.py) records evidence and boundaries. Historical first-pass scripts assume an empty store, do not rerun over current work.

Checked gaps against direct references, local handlers, table layouts, signed offsets, sparse flags and repeated command patterns ([survey](d1/survey.py), [reference inspection](d1/gaps.py)). PRG 2/3 audio, PRG 5 credits and pattern data, PRG 6/7 surrounding records, PRG 9/10/11/13 tile and offset collections and alternating tail fields carry no claim of exhaustive format recovery. $DD95 in PRG 5 parses to standalone $FF at file $BF5A. CHR structural role follows the inspected iNES section. No PRG reachability inferred from CHR.

[Routes and contextual aggregates](scenarios.json) include exact release states, budgets, edits and captures. Capacity zero intentionally discarded instruction detail, aggregate_dropped zero in every cited window. An exploratory 220-frame traced step timed out at 30 seconds, discarded in favor of short windows. No later window timeout. Unedited story/menu and 1-1 added 4776 distinct starts, edited 3-2 and 5-2 added 1127, camera and boss attempts 564, ending and credit logic 417. Stored local clean [selection snapshot](d1/sready) and edited [palace snapshot](d1/szland). Boss and complete credit visuals unconfirmed. For further progression inspect bank 8 $A5AE coordinate grid and $A93D event state, and verify $FA22 row writes after a full fade transition. No repetitive neutral play recommended.

Redirect should inspect skipped fragments in context. PRG 6 $CFD0 four INYs before RTS may be a four-byte record advance, or data. PRG 14 $8BE9 stack transfers follow 15 lookup rows, test entry stack balance. $9A5F and $9F09 resemble alternate entry operations, compare register contracts and parallel threshold paths. PRG 12 $AB6F immediate zero return sits between two helpers, and $A6C2 is a lone NOP. PRG 4 $B987 targets $BB9E but PHP/CLC leads to BRK in mask-like bytes and IRQ loops, so the prefix remains disputed. Other isolated RTS bytes lack a demonstrated matching control path or definite data pattern. These are structural questions independent of frequency. More precise alternate-entry, branch and duplicated-routine comparisons belong in redirect. No prior rejection to inherit.

Validated annotated batches and merged internal map, saved [state](state.json), exported [current](../maps/current.json). [Checkpoint](pass-001-verification.json) generated [assembly](../generated/pass-001/game.asm) from [pass-001](../maps/pass-001.json), map SHA-256 bf54282c2dc28a1111f870528fa6a802ab4f68e209159f54eda73f65dd312894. Rebuilt byte-identical to d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4. [Toolkit issues](toolkit-issues.md) has one confirmed input syntax mismatch, no blockers. Full-source commentary and redirect pending.

## Round 1 commentary — complete current-source review

[Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json), [handoff](../commentary/progress.md) and [redirect checks](../commentary/uncertainties.md). All 1,118 physical regions reviewed, with 48,444 code and 213,679 data bytes explained and 37 unknown bytes in 16 spans explicitly noted. No classified ranges deferred. No map edits or new runtime claims. The [fresh rebuild](../commentary/verification.json) matches d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4. Final audit pending.

Redirect questions C1-stub, C1-effect, C1-index, C1-stack, C1-push, C1-axis, C1-exits, C1-final, C1-credits. In particular PRG 14 $80C8 maps [14,12,?,15] and calls a possible one-byte stub at file $18C0D. Stage 14 event table file $1086A supplies the final-encounter selector. No new [toolkit issues](toolkit-issues.md). NES-01 remains nonblocking.

## Round 1 redirect — combined handoff

Input [pass-001](../maps/pass-001.json), SHA256 bf54282c2dc28a1111f870528fa6a802ab4f68e209159f54eda73f65dd312894, commentary gate complete. [Recomputed complement](redirect/r1/scan.txt) 37 unknown bytes, 16 spans. Counting the adjacent pair $01E87 and $01E88 separately gives 17 candidates. [Ledger and comparison results](redirect/r1/findings.md), [leads](leads.json) and [scenario updates](scenarios.json). No classification edits or accepted gains here. Disk free 20G, scratch 473M at entry and exit.

Seven ready proposals, 27 bytes total for independent disassembly review. R1-stub follows the bank-selecting wrapper, R1-contact matches 15 bytes across three projectile scans, R1-axis and R1-push compare paired counter and velocity contracts. R1-stack tests an unwind with two return frames. R1-index tests a coordinate-width skip before RTS. R1-effect checks alternating field parity despite the conflicting JSR to a BRK path. No reachability inferred. See ledger for the ten other bytes (nine apparent returns and one NOP), weak suffix matches, controls and remaining ambiguity. No concrete independent avenues deferred.

Artificial progression confirmed final encounter dispatch, actor and flanking writes, held-frame completion and ending transition with separate edits. Camera and player synchronization retained the actor but stale stage graphics. The staff line became visible by selecting $A8 instead of $A9 in the display shadow. Records distinguish actual fetches, screen samples and state edits. No natural victory or full staff roll claim. Toolkit unchanged.

## Disassembly pass 002 — incomplete

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

48469 code (14226 Observed and 34243 Static), 213681 data including header and CHR. 1109 regions with evidence, 115 labels. R1-stub, R1-contact, R1-axis, R1-push, R1-stack and R1-index verified as Static code (+25). R1-effect verified as generic Static data (+2) despite the inconsistent call. [Lead history](leads.json) and [independent checks](d2/review.md). No new execution observations. Reused [broad routes](scenarios.json) through later stages, artificial final encounter, ending transition and staff display. Earlier 6884 distinct sampled starts remain a separate pass-001 metric. No specific route to the residual gaps emerged. Replaying the same inputs or forcing isolated returns would not distinguish code from literals.

| Physical | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 7266 | 923 | 8189 | 3 |
| PRG 01 | 6599 | 1593 | 8192 | 0 |
| PRG 02 | 3123 | 5069 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 6664 | 1524 | 8188 | 4 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 354 | 7838 | 8192 | 0 |
| PRG 07 | 1007 | 7185 | 8192 | 0 |
| PRG 08 | 6191 | 2000 | 8191 | 1 |
| PRG 09 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 3040 | 5151 | 8191 | 1 |
| PRG 13 | 0 | 8192 | 8192 | 0 |
| PRG 14 | 6922 | 1269 | 8191 | 1 |
| PRG 15 | 7303 | 889 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Unknown physical half-open ranges in hex including header

`[004B1,004B2)` `[01E87,01E89)` `[0859C,0859D)` `[08CE0,08CE1)` `[0935F,09360)` `[09B21,09B22)` `[112D6,112D7)` `[186D2,186D3)` `[1D643,1D644)`

Loaded pass-001 state and preserved all original rows. Validated and saved [state](state.json) and [current](../maps/current.json). [Checkpoint](../maps/pass-002.json) SHA256 65c4f37d2ca076eb8c7400e4ba6fc4dacb029113a09b801b0ac69d1a282a40ba. [Source](../generated/pass-002/game.asm) [verified](pass-002-verification.json) byte-identical to d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4. [Toolkit issues](toolkit-issues.md) retains NES-01 input syntax mismatch, no new issues. Disk free 20G, scratch 473M at entry and handoff.

Next phase should refresh commentary on the seven intervals and related callers, retaining the conflicting effect call and uncertainty about index use. For redirect, the isolated exits and NOP need independent structure. See [residual review](d2/review.md). No open ready lead.

## Redirect 002 in progress on maps/pass-002.json (65c4f37d2ca076eb8c7400e4ba6fc4dacb029113a09b801b0ac69d1a282a40ba)

[Attempt r2](redirect/r2/plan.md) tests C2-exits through computed dispatch, conditioned layout and routine contracts. Entry 20G free and 473M scratch.

### Redirect 002 handoff — incomplete

[Ledger and rejection review](redirect/r2/review.md) with [tests](redirect/r2/check.py) and [results](redirect/r2/out.txt). C2-exits tested all five indirect JMPs, both inline dispatch algorithms over 59 call sites including wrap, stack producers, potential indexed data reads and sibling layout. SegmentDelays uses Y=5..0, excluding both candidates. Confirmed tail/return pairs have separate exits. Even the ClimbDown JSR/RTS analogue does not establish the spare byte after the corresponding ground pose JMP. No new or updated lead IDs, no ready leads in [history](leads.json). No proposed or accepted bytes. Same pass-002 hash, nine spans / ten unknown bytes and 262150 classified as above. Current readability complete per [handoff](../commentary/progress.md), final editorial acceptance pending. [Progression](scenarios.json) includes final phase, ending and visible staff via patches. No revised producer or discriminating runtime test identified. Coordinator review next. 20G free and scratch 473M.

## Coordinator terminal handoff — round 2

Round 2 commentary between pass-002 and redirect 002 consumed the seven verified R1 outcomes, confirmed C1-final and C1-credits within their artificial scenarios and forwarded C2-exits. The [round 1 handoff](round-1/commentary/progress.md) and full earlier tree remain local. The [round 2 handoff](../commentary/progress.md) records the refreshed pass-002 baseline and successful pre-redirect rebuild. Redirect 002 and final acceptance retained pass-002 unchanged.

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

Terminal incomplete after [coordinator review](handoff.md) of the [rejections](redirect/r2/review.md) and primary evidence. C2-exits produced no ready lead. See the exact ranges above. [Editorial acceptance](../commentary/editorial-audit.md) corrected probe directions, player aliases, dispatch wrap and names. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed for 1,118 regions and 2,077 units with a fresh [reading copy](../commentary/reading-after.asm). Both store and map validators returned ok. Game source SHA-256 35a49e0066c76b2559103ec82eecae2ed5cb59088ab6d899b38d519e4f17774d. NES-01 remains nonblocking. 20G free and 473M scratch. [Archive options](../archive-options.json) exclude only duplicate drafts and prior instruction copies among unrecognized Markdown files. No archive or publication performed.

## Pass 003 — disassembly handoff and [retained exception record](fallback.md)

The user authorized a one-batch exception to structural proof for the exact remaining ten bytes. I checked the physical complement independently in the saved state, current export and [pass-002](../maps/pass-002.json). All three had SHA-256 65c4f37d2ca076eb8c7400e4ba6fc4dacb029113a09b801b0ac69d1a282a40ba and exactly the gaps below. Offsets include the iNES header. CPU aliases use the 8 KiB PRG banks in the [round 2 handoff](handoff.md).

|Offset decimal|Length|File hex inclusive|PRG|CPU hex|Prior ambiguity|
|---:|---:|---|---:|---|---|
|1201|1|004B1|0|A4A1|Return or literal before eight link frames|
|7815|2|01E87–01E88|0|BE77–BE78|Two possible returns or skipped bytes before the segment track|
|34204|1|0859C|4|A58C|Extra return after the row increment and exit|
|36064|1|08CE0|4|ACD0|Possible return between effect handlers|
|37727|1|0935F|4|B34F|Possible return between drawing and the down-right probe path|
|39713|1|09B21|4|BB11|Possible return after the shared weapon exit|
|70358|1|112D6|8|B2C6|Possible separate event return|
|100050|1|186D2|12|A6C2|NOP prefix or padding before template reset|
|120387|1|1D643|14|9633|Possible return between pose and supply handling|

The [prior review](redirect/r2/review.md) left nine possible return bytes and one possible NOP unresolved. Tested producers and adjacent layout could not distinguish instructions from literal content or separators. C2-exits remains unresolved. No new research, gameplay or lead tests were performed.

I used map.annotate for IDs 1110–1118 only, with generic Data, Manual provenance, confidence 0.0, unknown meaning and no labels or execution views. All 1,109 earlier regions compare equal. The exception establishes no structural role or reachability.

**Map coverage under the user exception**

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

**Evidence-backed classification alone**

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

The second percentage rounds up. Code remains 48,469 bytes (14,226 Observed and 34,243 Static). Non-code totals 213,691 bytes including ten Manual bytes. Every 8 KiB PRG and CHR bank now has 8,192 mapped and zero unmapped bytes. The 16-byte header remains fully mapped. Relative to pass 002, PRG 00 gained three Manual bytes, 04 gained four, and 08, 12 and 14 gained one each.

The live validator and checkpoint map validator passed. [State](state.json), [current map](../maps/current.json) and [pass-003](../maps/pass-003.json) share SHA-256 0ec2b6012ebfcf53ae670c41fef5999a37523b3684dc59598bb50c94093788ba. The [fresh assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) to input SHA-256 d80454e0507c805124bda73c9650db5beba38a1646d57d1b1aad46727cb1a0a4. [NES-01](toolkit-issues.md) remains a nonblocking controller syntax mismatch. No new toolkit findings. Disk free 20G and scratch 473M at both checks.

## Round 3 commentary handoff on pass-003

[Round 2 commentary](round-2/commentary/) preserved intact. [Current readability](../commentary/progress.md) complete across 1,118 regions and 2,077 units on the unchanged pass-003 map above. [Inventory checks](commentary-3/check.py) passed, [verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Nine [Manual fallback spans](fallback.md) have local boundary notes. All ten bytes still lack structural proof. No new evidence or tests for [C2-exits](../commentary/uncertainties.md). No new toolkit issues. NES-01 remains nonblocking. Final editorial audit pending after redirect.

## Round 3 redirect closure on pass-003

[Pass-003](../maps/pass-003.json), current export and state match SHA-256 0ec2b6012ebfcf53ae670c41fef5999a37523b3684dc59598bb50c94093788ba. Checked the [commentary handoff](../commentary/progress.md) and source digest. All 1,109 prior regions match pass-002. Nine [Manual Data spans](fallback.md) close the exact gaps with zero unmapped bytes. Structural evidence covers 262,150 of 262,160 bytes. [Seven verified leads](leads.json), none ready, added or updated. Redirect proposed and accepted zero bytes. [C2-exits](redirect/r2/review.md) remains unresolved. No new experiments or research. Hand off for final editorial audit. [NES-01](toolkit-issues.md) remains a confirmed nonblocking controller syntax mismatch. No new findings. Disk free 20G, scratch 473M.

## Round 3 coordinator terminal handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is map coverage under the [user exception](fallback.md). Structural proof remains incomplete for ten bytes. The 262,150 supported bytes comprise 48,469 code and 213,681 non-code bytes. The remaining ten are Manual Data with unknown meaning. Execution evidence remains 14,226 code bytes. The [round 2 decision](handoff.md) stands. In particular the ClimbDown call returns, while hang and climb jump straight to the same helper before their supply checks. A spare return after the ground pose jump remains possible, but these comparisons do not establish one. No lead reopened.

[Pass-003](../maps/pass-003.json) is the final checkpoint for all three phases. Store, current export and checkpoint validators passed. Both [generated](pass-003-verification.json) and [commented](../commentary/verification.json) assembly rebuilt byte-identically. The [strict audit](../commentary/audit.json) passed for 1,118 regions and 2,077 units. [Editorial findings](../commentary/editorial-audit.md) cover the source changes and inventory reconciliation. Final game.asm SHA-256 b3430bca40168076784ee94ef27eb5e23e6006410c783a8a6456a0384addf52d.

[Archive options](../archive-options.json) preserve the exception, previous findings, handoffs and [US release identification](release.md). Extra documents comprise twelve retained records and eight omissions limited to scratch drafts and superseded instruction copies. No archive, publication or cleanup performed. NES-01 remains nonblocking.
