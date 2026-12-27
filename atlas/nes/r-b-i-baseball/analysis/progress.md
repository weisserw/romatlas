# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly started

Initialized workspace, no input checkpoint or incoming leads. Baseline pending.

## Round 1 · disassembly pass-001 verified

ROM classification: 100.00% (98320 / 98320 bytes classified; 0 bytes unknown).

The internal map has 29,976 code bytes and 68,344 non-code bytes (35,524 Data, 3 Padding, 49 Text, 32,768 Image). All 989 regions have evidence, 66 have labels. Commentary and editorial review remain pending. Accepted fetch coverage includes 3,890 instruction starts spanning 7,789 bytes, 6,423 natural and 1,366 seen only under RAM edits. Static classification covers the remainder. No claim of exhaustive gameplay.

|Physical unit|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|6712|1480|8192|0|
|PRG 2|712|7480|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|7800|392|8192|0|
|PRG 6|7808|384|8192|0|
|PRG 7|6944|1248|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|

No incoming leads. [Evidence and review targets](investigation.md) include return-address operands, mapper contexts, controller hooks and padding. [Scenarios](scenarios.json) include team and pitcher selection, substitutions, strike, contact and foul, artificial pitching and final season results. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) verified byte-identical. map.validate passed and [state](state.json), [current map](../maps/current.json) and [checkpoint map](../maps/pass-001.json) agree. SHA-256 of the verified map is 2f270b6a79385475d1d9bb04948ec4a3a6dea189ed99e3ff736056b05a1aa084. Next phase reviews [current source](../generated/pass-001/game.asm) in full. No toolkit issues found. [Report](toolkit-issues.md).

## Round 1 · commentary started

Input pass-001. No lead IDs produced by disassembly. Full current-source review required. Coordinator checked physical coverage and checkpoint digest and reported classification.

Commentary round 1 in progress. Frozen preparation verified. Full instruction and structure review notes in [edition](edition/) and [working record](../commentary/progress.md). Assembly integration and audit pending.

## Round 1 · commentary completed

Input and structural checkpoint pass-001 unchanged. ROM classification: 100.00% (98320 / 98320 bytes classified; 0 bytes unknown). No lead IDs consumed or produced. No new runtime claims. [Current-source scope](../commentary/progress.md) covers all 989 regions and 1,397 inventory units. [Editorial audit](../commentary/audit.json), [verification](../commentary/verification.json) and [reading refresh](../commentary/reading-after.asm) passed. Original ROM SHA-256 beb07e4a7c8587876f0991080e342ae348ed381e35e65705cae8eda413dd41a7. Source SHA-256 4004333181ff0773c45e0d3c2e77c1664f1290c48add0dd62bbae92ad9747fe6. See [limits](../commentary/uncertainties.md) for inferred roles and static-only entries. No pending editorial work. [Toolkit report](toolkit-issues.md) records no toolkit issues found. Coordinator handoff ready.

## Round 1 · redirect started

Input pass-001 with audited commentary. No incoming lead IDs. Review structural assumptions and remaining actionable questions.

## Round 1 · redirect reviewed pass-001

ROM classification: 100.00% (98320 / 98320 bytes classified; 0 bytes unknown). No leads added or updated. No proposed or accepted byte changes. [Independent checks](redirect/r1-crosscheck/findings.md) re-decoded all views and checked barriers, roots, aliases, object and audio dispatch. The object directory check now resolves targets separately from the directory bank. No new runtime evidence. Return field-ball state and result-request wording to commentary for precision before final verification. No toolkit issues found.

## Round 1 · commentary acceptance after redirect

Pass-001 classification unchanged at 100.00% (98320 / 98320). No lead IDs consumed or produced. Both [redirect wording checks](redirect/r1-crosscheck/findings.md) resolved in the [revised source and inventory](../commentary/progress.md). Fresh [verification](../commentary/verification.json) and [audit](../commentary/audit.json) passed byte-identically for 989 regions and 1,397 reviewed units. [Reading copy](../commentary/reading-after.asm) refreshed. Final source SHA-256 e8b2c93fd27ad2d5c25c3072dc04602a8d23849fe57bd1baf118d223d04b6587. No structural changes, new gameplay claims or pending editorial work. [No toolkit issues found](toolkit-issues.md).

## Round 1 · terminal handoff · whole ROM classified

ROM classification: 100.00% (98320 / 98320 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json) unchanged through redirect and editorial acceptance. The configured release binary validated the [current map](../maps/current.json) and verified the [corrected source](../commentary/source/game.asm) byte-identically. State, checkpoint, current map and frozen inputs match. The coordinator reproduced [redirect results](redirect/r1-crosscheck/findings.md), checked evidence and contiguous physical coverage, checked all 1,397 unit ranges within 989 regions and their source locations, and confirmed the [reading copy](../commentary/reading-after.asm) matches the [audited](../commentary/audit.json) source. No open [leads](leads.json) or editorial work. The [execution record](scenarios.json) distinguishes natural and edited scenarios. [Semantic limits](../commentary/uncertainties.md) remain. No toolkit issues found.

[Archive options](../archive-options.json) preserve the redirect plan and findings alongside automatically selected documents. No unrecognized scratch Markdown. [Release evidence](gameplay.md) supports the game profile. Local handoff only. No archive execution, cleanup or publication.
