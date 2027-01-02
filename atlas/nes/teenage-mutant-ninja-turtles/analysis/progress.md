# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized state, no prior checkpoint or leads. Baseline pending. Separate worker assigned prompts/disassembly.txt.

### Disassembly 1 underway

Inspection matches workspace, [baseline](baseline-verification.json) byte-identical. MMC1 reset fixed $FFD8, NMI $C3A3, IRQ $C412. $C702 consumes JSR return PC and tail dispatches via inline words. First normal routes and artificial areas 1–6 plus ending in d1/play.py and d1/later.py. [Controller issue](toolkit-issues.md) worked around. Annotations pending.

### Disassembly 1 • pass-001 verified, incomplete

ROM identity unchanged. [Verified baseline](baseline-verification.json) and [verified checkpoint](pass-001-verification.json), [source](../generated/pass-001/game.asm), [map](../maps/pass-001.json), [state](state.json). Internal validation and exported map validation passed, rebuild byte-identical. No incoming leads. [Investigation](investigation.md) details vector, gate, inline dispatch and data decisions, the two overlapping branches and three isolated RTS questions D1-R1..3. [Gameplay](gameplay.md) and [scenarios](scenarios.json) cover controller routes to street, roster screen and sewer, edited visits to all areas, swimming, Shredder and ending dialogue. [Toolkit report](toolkit-issues.md) has one suspected issue NES-01, no blocker. Next phase is full current-source commentary, then redirect for the remaining isolated opcodes. No editorial completion claimed.

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. Rounding hides three unresolved bytes. Offsets below include the header.

| Physical unit | Code | Data including header, padding and image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 3983 | 4209 | 8192 | 0 |
| PRG 01 | 8 | 8184 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 176 | 8016 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 2408 | 5784 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 2969 | 5223 | 8192 | 0 |
| PRG 08 | 2300 | 5892 | 8192 | 0 |
| PRG 09 | 4677 | 3515 | 8192 | 0 |
| PRG 10 | 7402 | 789 | 8191 | 1 |
| PRG 11 | 6883 | 1308 | 8191 | 1 |
| PRG 12 | 3649 | 4542 | 8191 | 1 |
| PRG 13 | 3500 | 4692 | 8192 | 0 |
| PRG 14 | 7175 | 1017 | 8192 | 0 |
| PRG 15 | 3447 | 4745 | 8192 | 0 |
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
| Total | 48577 | 213580 | 262157 | 3 |

Every classified region carries evidence (1,330 regions). Physical accepted fetch union covers 5939 opcode starts / 12440 instruction bytes, including 4091 starts / 8508 bytes without RAM edits. Static-only code accounts for 36137 bytes. Commentary and editorial review remain separate.

Three single-byte gaps, each $60, at $15DAD (5:9D9D), $1788A (5:B87A), $19FA8 (6:9F98). Here bank:CPU uses 16 KiB MMC1 indices.


## Round 1 · commentary active

Input pass-001 byte-identical, no prior commentary. Three unresolved bytes retained. No leads consumed.

## Round 1 · commentary handoff

[Current-source readability](../commentary/progress.md) complete for pass-001. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json), [fresh byte-identical verification](../commentary/verification.json). No unreviewed classified ranges. Representative checks include the climbing and terrain paths at reading lines 10182 and 10910, direction quantization at 19275, sprite pipeline at 27586 and room row renderer at 32771. Full classification is pending D1-R1..3 at physical $15DAD, $1788A and $19FA8, with [questions and limitations](../commentary/uncertainties.md) for redirect. No new toolkit findings or gameplay edits. Final editorial audit reserved.

## Round 1 · redirect active

Coordinator checked the pass-001 commentary reading copy. DispatchInlineWord explains the stack contract, DecodeMusic the command split, ClimbDown and ProbePlayerTerrain the support probes and three-byte responses. Rechecked the named action, probe and terrain constants after repair. ComputeDirection follows quadrant signs, packed slope parity and fixed-point negation. DrawRow covers bank selection, row boundary and attribute queue. No address-derived label suffix found in the initial check. Current assembly 7d00ab64… matches verification. Input D1-R1 through D1-R3, no prior redirect leads.

## Round 1 · redirect handoff

Input pass-001, internal map unchanged, 262157 / 262160 classified. [Ledger and review](redirect/r1/review.md) covers $15DAD, $1788A, $19FA8 exactly. [D1-R1..3](leads.json) ready for independent disassembly review, three proposed Static return bytes, zero accepted in redirect. New method compares the placement of independently entered handlers and verified return slots, checking data and stack alternatives. No reachability claimed. No remaining productive independent question identified. [Artificial ending shortcut](gameplay.md) reached the final message and returned to copyright, with [scenarios](scenarios.json) and [trace](redirect/r1/traceEnd.log), no map coverage merged. [Toolkit](toolkit-issues.md) retains one suspected issue NES-01, no new findings or blockers. Readability current for pass-001. Final audit pending.

## Round 2 · disassembly active

Input pass-001 with R1 batch from analysis/leads.json. Independent structural assessment pending.

## Round 2 · disassembly handoff • pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Independent review](d2/review.md) verified [D1-R1, D1-R2 and D1-R3](leads.json) as Static RTS at $15DAD, $1788A and $19FA8. Six comparable return slots precede independently table-selected handlers. Neighboring fields exclude these bytes and the surrounding calls supply ordinary return contracts. No execution or incoming edge established for these three. No residual gaps. All 1,333 regions carry evidence.

Internal validation passed, [state](state.json) and [portable map](../maps/pass-002.json) agree. [Generated assembly](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). Reused [routes](scenarios.json) through the artificial final message and restart without replay. D1 mapped fetch coverage remains 5,939 starts / 12,440 bytes including 4,091 starts / 8,508 bytes without edits. Static-only code 36,140 bytes. Redirect ending trace separate. [Toolkit report](toolkit-issues.md) retains one suspected issue NES-01, no new findings or blockers. Structural classification complete. Current-source commentary needs refresh and final editorial review remains pending.

| Physical unit | Code | Data including header, padding and image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 3983 | 4209 | 8192 | 0 |
| PRG 01 | 8 | 8184 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 176 | 8016 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 2408 | 5784 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 2969 | 5223 | 8192 | 0 |
| PRG 08 | 2300 | 5892 | 8192 | 0 |
| PRG 09 | 4677 | 3515 | 8192 | 0 |
| PRG 10 | 7403 | 789 | 8192 | 0 |
| PRG 11 | 6884 | 1308 | 8192 | 0 |
| PRG 12 | 3650 | 4542 | 8192 | 0 |
| PRG 13 | 3500 | 4692 | 8192 | 0 |
| PRG 14 | 7175 | 1017 | 8192 | 0 |
| PRG 15 | 3447 | 4745 | 8192 | 0 |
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
| Total | 48580 | 213580 | 262160 | 0 |

## Round 2 · commentary active

Input pass-002 byte-identical. D1-R1..3 accepted Static. Carry forward pass-001 commentary with dependencies checked.

## Round 2 · commentary handoff and redirect active

Pass-002 → [commentary](../commentary/progress.md), assembly ed7fcf91… [verified](../commentary/verification.json). [Prior tree](round-1/commentary/progress.md) retained. Rechecked all 1,333 region and 2,693 unit locations. The three static exits now explain caller assumptions and lack of incoming edges. Verified the reading copy explains ScriptContinuations, PatchTerrain half-width, nibble masks, wrapping and selector-two tail beside each stage. Prior algorithm reviews retained. No new leads. Redirect receives D1-R1..3 verified, exact unknown complement empty. Final audit pending.

## Round 2 · redirect handoff

Pass-002, [ledger and findings](redirect/r2/review.md). Exact unknown complement empty. All 262160 bytes classified. [D1-R1..3](leads.json) remain verified Static with corrected source locations, no incoming edge established. Zero new proposals or acceptances. Roster screen stream identified inside existing data at physical [63832,64242) for editorial review. [Routes](scenarios.json) through artificial ending retained. [Toolkit report](toolkit-issues.md) has one suspected bug NES-01 and no confirmed bugs, missing features, new issues or blockers. Final editorial audit and verification pending.

## Round 2 · final editorial acceptance active

Pass-002 unchanged. Repair roster stream description from redirect/r2/review.md and check remaining editorial issues before final audit.

## Round 2 · terminal handoff, whole-ROM complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) is final. Its [map](../maps/current.json) and internal store both validate. The [combined check](current-audit.json) confirms a gapless evidence-bearing partition of 48,580 code bytes and 213,580 other bytes, including header and CHR. D1-R1, D1-R2 and D1-R3 are [verified](leads.json) as standalone Static returns by [independent comparison](d2/review.md). No incoming edge claimed. [Final redirect](redirect/r2/review.md) generated no further classification leads. The pass counts above measure structural classification. The disassembly trace union covered 12,440 instruction bytes. The [scenarios](scenarios.json) include RAM-assisted later areas, Shredder, final message and return to copyright, without implying natural completion.

[Editorial acceptance](../commentary/progress.md) closed the roster stream and screen directory issue. Rechecked both in the [reading copy](../commentary/reading-after.asm#L7081), including the 410-byte stream expanding to 960 tiles and 64 attributes. Retained earlier complex routine checks. All 1,333 regions and 2,695 units verified against current source locations, no pending ranges. [Audit](../commentary/audit.json) and [fresh rebuild](../commentary/verification.json) passed, matching the unchanged original. [Behavioral uncertainties](../commentary/uncertainties.md) remain, including possible detached-part indexing into the screen directory. [Toolkit report](toolkit-issues.md) records one suspected input issue NES-01, no confirmed bugs, missing features or blockers.

[Archive options](../archive-options.json) checked against scripts/archive.py. Seven additional records selected, only three superseded round-one instruction templates omitted. Public metadata checked against [release and manual sources](gameplay.md). No archive, publication or cleanup performed. About 19 GiB free, no separate scratch directory found.
