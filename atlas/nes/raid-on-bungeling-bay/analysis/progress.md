# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized empty analysis/state.json. No baseline, checkpoint or incoming leads.

## Round 1 · disassembly finished · pass-001

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

| Physical half-open | Code | Other classified | Unknown |
|---|---:|---:|---:|
| Header 0000–0010 | 0 | 16 | 0 |
| PRG 0 0010–2010 | 6530 | 1662 | 0 |
| PRG 1 2010–4010 | 4743 | 3449 | 0 |
| CHR 0 4010–6010 | 0 | 8192 | 0 |
| Total | 11273 | 13319 | 0 |

Execution sampled separately. Natural inputs covered 2084 instruction starts spanning 4186 bytes (2035/2151 by PRG bank). Including artificial scenarios, 2906 starts spanning 5921 bytes (2924/2997). All 92 regions have structural evidence, with 5422 instruction starts classified. Editorial review still pending.

No incoming leads. [Investigation](investigation.md) explains the four dispatch sites, inline barriers, terrain and independent title call C77A. [Gameplay](gameplay.md) and [scenarios](scenarios.json) cover ordinary flight, factory destruction, ship encounter, SPECIAL, Round 2, round digit rollover and GAME OVER. Later milestones used artificial state. No physical unknowns. Structural classification complete for this pass. Hand off the entire [generated source](../generated/pass-001/game.asm) to commentary including review of C77A. Final editorial completion has not been assessed.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical to input SHA-256 577ceb8c441276aee3aec3f86a0592c84d57e2f97675dd84b07fd06dc4a3b213. Internal map.validate succeeded before [save](state.json) and [export](../maps/current.json). Checkpoint validation, generation and rebuild passed. [Frozen map](../maps/pass-001.json) and export SHA-256 54a706e9befdd748e1771c8a9d1da5d9cc027b8ad909421159c4ebd1c0c59a1e. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary active

Input pass-001, all 92 regions. No incoming redirect leads. Review the static title printer contract separately from reachability.

## Round 1 · commentary finished · pass-001

[Reviewed source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) cover all 92 regions and 5,422 instructions. The [inventory](../commentary/review.json) records 456 reviewed sections with checked source locations. [Verification](../commentary/verification.json) rebuilt byte-identically with unchanged ROM SHA-256 577ceb8c441276aee3aec3f86a0592c84d57e2f97675dd84b07fd06dc4a3b213. No classification or execution changes, no deferred source and no new structural leads. [Title entry review](../commentary/uncertainties.md) supports static code at $C77A without establishing a caller. [Commentary progress](../commentary/progress.md) links examples. Ready for redirect with final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · redirect active

Input pass-001 and verified commentary, 456 reviewed units. Empty unknown complement and no ready leads. See commentary/uncertainties.md for remaining semantic questions.

## Round 1 · redirect finished · pass-001

Input and output checkpoint pass-001 unchanged. [Leads](leads.json) consumed, produced or reopened none. [Evidence review](redirect/r1/notes.md) and [audit](redirect/r1/audit.log) retain the static title entry without a natural caller, account for all computed transfer tables and connect all 18 mobile route variants to their corresponding factories. No structural proposals, zero bytes newly accepted. All 24,592 physical bytes classified in 92 regions, unknown complement empty. [Scenarios](scenarios.json) now include natural competitive selection, corrected pause timing and artificial paired turret tests. Natural sampled execution covers 2,168 starts spanning 4,359 bytes (PRG 0/1 2,148/2,211), combined 3,203 starts spanning 6,537 (3,044/3,493). Nine new aggregate samples align with classified starts. Ordinary input does not identify the auxiliary hardware. Specific mobile identities remain uncertain. No additional supported classification work identified.

No map or source edits. Existing [checkpoint](pass-001-verification.json) and [commentary verification](../commentary/verification.json) remain byte-identical with input SHA-256 577ceb8c441276aee3aec3f86a0592c84d57e2f97675dd84b07fd06dc4a3b213. Ready for final editorial audit and verification. The commentary handoff's statement about untested competitive play predates this redirect. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · final editorial acceptance finished

[Editorial report](../commentary/editorial-audit.md) covers all 92 regions and 457 reviewed units after redirect. No deferred source or classification changes. The [audit](../commentary/audit.json) passed, refreshed the [reading copy](../commentary/reading-after.asm) and [verified](../commentary/verification.json) a byte-identical rebuild with SHA-256 577ceb8c441276aee3aec3f86a0592c84d57e2f97675dd84b07fd06dc4a3b213. [Remaining uncertainties](../commentary/uncertainties.md) distinguish the unobserved title entry, auxiliary input hardware and individual mobile identities from the confirmed controls and supply mechanism. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · terminal handoff · pass-001

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. The coordinator reloaded the internal state and ran map.validate, validated the portable map with the configured binary and checked both against the frozen commentary inputs and pass-001. All 92 evidence-bearing intervals partition the image, including 11,273 code bytes in the fixed NROM view. All 457 reviewed units cover their regions exactly and their source lines identify the intended labels. The [audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current assembly and input, both rebuilt images match the original, and the reading copy matches the source. Execution coverage remains the redirect sample above. No ready [leads](leads.json) or deferred review. See [remaining uncertainties](../commentary/uncertainties.md) and [toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the [redirect conclusions](redirect/r1/notes.md) in addition to default records. The intermediate d1/summary.md duplicates the pass section above verbatim and is marked for omission. All 12 Markdown files accounted for and NES profile validated. No archive, publication or workspace cleanup performed.
