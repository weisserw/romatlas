# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace, no baseline or incoming leads. Output and verification pending.

## Round 1 • disassembly pass-001 verified

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

| Physical range inclusive | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header 0000–000F | 0 | 16 | 0 |
| PRG 0 0010–200F | 7463 | 729 | 0 |
| PRG 1 2010–400F | 1623 | 6569 | 0 |
| CHR 0 4010–600F | 0 | 8192 | 0 |
| Total | 9086 | 15506 | 0 |

Restored the empty internal store. [Baseline](baseline-verification.json) was established once. [Static evidence](investigation.md) supports all 58 regions, 25 code regions, 57 labels and 58 evidence fields. [State](state.json) validated and exported to [current map](../maps/current.json). [Checkpoint map](../maps/pass-001.json) SHA-256 3debfd1f1077c676022b6f780b64a31ffe43d15f8005675846bb5cf7b1452673 passed stock validation, [generation](../generated/pass-001/game.asm) and [byte-identical verification](pass-001-verification.json) against unchanged fab50c2e96710ca620710e719c72bbd2ef71cd854f8b2ae1348314bc10d421d9.

No incoming leads. [Scenarios](scenarios.json) cover title modes, stage 1, ordinary B shortcut to 50, guards, gold, digging and edited 26, Game Over, tally and lap wrap. Traced windows yielded 1,455 natural and 692 artificial distinct instruction starts, 317 additional artificial-only starts, 1,772 combined. These are samples. Every start agrees with static code. No natural completion claim. [Gameplay notes](gameplay.md) and [investigation](investigation.md) document controls, the 50-stage parse, unresolved helper reachability and generic data. No unknown complement remains. Next is full current-source commentary including routine boundaries, branch targets and RAM semantics, followed by editorial checks. Overall workflow incomplete. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary active

Input pass-001. Coordinator checked contiguous evidence coverage, map hash and verification. No disassembly lead IDs consumed or produced. Output pending.

## Round 1 · commentary handoff

Input and output structural checkpoint pass-001, unchanged. ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown). [Current-source review](../commentary/progress.md) covers 58 regions and 348 contiguous reviewed units. [Byte-identical verification](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No incoming or outgoing lead IDs, unreviewed classified ranges, or toolkit findings. [Remaining meanings and a possible behavioral check](../commentary/uncertainties.md) do not change structure. Next is redirect, then targeted editorial acceptance and audit. Overall acceptance pending.

## Round 1 · redirect active

Input pass-001 and round 1 reviewed source. No incoming lead IDs. Check the StepUp question and remaining uncertainties against evidence.

## Round 1 · redirect handoff

[Attempt r1-ladder](redirect/r1-ladder/handoff.md) on unchanged pass-001. ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown). All direct control transfers resolve. Ordinary ladder crossing and accelerated demo playback support existing structure. No incoming, added, updated or ready [lead IDs](leads.json). Zero proposed or newly accepted bytes. [Routes](scenarios.json) include exact inputs and RAM edits. No toolkit findings. Editorial review should clarify that CollectGold leaves the active cell unchanged. Final editorial acceptance and audit remain pending.

## Round 1 · final editorial handoff

[Targeted acceptance](../commentary/editorial-audit.md) after redirect r1-ladder. Input and output checkpoint pass-001, frozen map and state unchanged. ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown). The [final commentary audit](../commentary/audit.json) passed for 58 regions and 348 units, with a fresh byte-identical rebuild and [refreshed reading copy](../commentary/reading-after.asm). Updated active-cell, guard-table, editor and conditional demo explanations. No lead IDs consumed or produced, no pending editorial work and no toolkit findings. [Limitations](../commentary/uncertainties.md) retained. Archive and publication outside this phase.

## Round 1 · terminal handoff — whole-ROM classification complete

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Final checkpoint pass-001. The coordinator revalidated both the internal store and portable map with the configured release binary. Their hashes match the checkpoint and frozen commentary inputs. Each region has evidence, the 348 reviewed units cover the image without gaps, and the source matches both final verification records and the reading copy. The original ROM hash is unchanged. No open [leads](leads.json) or pending review. Execution samples and remaining semantic uncertainties are separate from classification. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) retain the redirect plan and handoff alongside the standard final documents. The document-selection check found no other unrecognized Markdown and no disposable Markdown to omit. See [gameplay](gameplay.md) for publication sources. No archive, publication or workspace cleanup performed.
