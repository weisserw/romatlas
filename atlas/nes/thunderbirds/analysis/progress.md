# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized state, no checkpoint or incoming leads. Baseline pending. Sequential worker disassembly1.

## Round 1 | disassembly finished | pass-001

Input initialized workspace. [Baseline](baseline-verification.json) and fresh [pass-001 verification](pass-001-verification.json) both byte-identical. map.validate passed. Internal [state](state.json), exported [map](../maps/current.json) and frozen [pass-001](../maps/pass-001.json) match. SHA-256 of the map is 7a830e544dd9d0e7b2253e03a15e69dbf999544022346f4a95f90ddbf61453ee. Output [source](../generated/pass-001/game.asm). No incoming or outgoing lead IDs. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Physical bank | Code | Data including text/images | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 1 | 1403 | 6789 | 8192 | 0 | 801 |
| PRG 2 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 6 | 7500 | 692 | 8192 | 0 | 1283 |
| PRG 7 | 675 | 7517 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 10 | 1918 | 6274 | 8192 | 0 | 1616 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 13 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 14 | 6471 | 1721 | 8192 | 0 | 2806 |
| PRG 15 | 3854 | 4338 | 8192 | 0 | 2383 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 21821 | 240339 | 262160 | 0 | 8889 |

All 604 regions have structural evidence. 60 initial labels. 4348 unique instruction starts spanning 8889 bytes across trace windows, including 3250 starts spanning 6580 bytes with controller-only evidence. Remaining code is Static. No full execution claim.

[Investigation and trace windows](investigation.md), [gameplay](gameplay.md), [scenarios](scenarios.json), [coverage computation](r1/report.py). Thunderbirds. Vector descent, effective fetch contexts, object/script/stream dispatch and table and tile formats support structural classification. Representative play includes Continue, flight and controller skip, edited missions, boss wave and staff roll. Natural endgame remains unverified. No residual intervals. Independent checks especially welcome on the seven inferred terminal RTS bytes documented in investigation and the generic irregular data tails. Full commentary and editorial gate still pending, so overall workflow incomplete.

### Handoff to commentary

Load state.json and review all generated/pass-001/game.asm. Use investigation.md for bank context. Main systems are page 0 sprite composition, 1/2 maps, 3 slot handlers, 4 screen resources, 5 audio, 6 scene scripts and 7 fixed engine. $58/$59 often current object, $66/$67 secondary, $76/$77 page pair, $7D/$7E pressed/held, $83 next scene, $87 mission flags, $88/$89 wave cursor, $A7/$A8 scene cursor. Confirm local aliases. Address names, branch intent and data mechanics throughout before final acceptance.

## Round 1 — commentary active
Input pass-001, no lead IDs. Confirmed contiguous evidence-bearing inventory and checkpoint verification. Percentage reported.

## Round 1 — commentary handoff

Input pass-001. Output [local source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [scope and examples](../commentary/progress.md), [review](../commentary/review.json). All 604 regions reviewed across 611 distinct physical units, no classified readability ranges outstanding. [Fresh verification](../commentary/verification.json) passed byte-identically, reading refreshed. No incoming or outgoing structural lead IDs. [Redirect questions](../commentary/uncertainties.md) cover buffered dialogue numeric substitution, map selection and existing inferred boundaries. No new structural split identified. Overall workflow and final editorial acceptance remain pending.

### Coordinator readability check and round 1 redirect start

On source 82594296, traced QueueColumnTile through the pending guard, eight-row stride, skipped cells and high-pair-first packed replacement. PackCollisionRow shows the producer thresholds. ParseVoiceCall saves a cursor after the operand on a per-voice word stack. DrawDialogue splits the selector, derives a 32-column address and queues spaced strips. RunMissionStream distinguishes pending commands from unconsumed map IDs and synthesizes the loop return. The explanations are local to the stages. Accepted current readability for redirect. Input pass-001 with unchanged maps and zero unknown, no incoming IDs. See commentary/uncertainties.md for questions.

### Round 1 redirect complete | r1-check

Input and output pass-001 unchanged. [Plan](redirect/r1-check/plan.md), [review and handoff](redirect/r1-check/review.md), [lead history](leads.json), [milestones](scenarios.json). Independent boundary and script checks found no structural conflict. No lead IDs added, updated or ready. Zero proposed or accepted bytes. Unknown complement [] in all banks, 262160 / 262160 classified, 21821 code, 240339 other, unchanged annotation and observed coverage above. Added edited final entry and loss observations without merging into pass-001. Controller-only final entry unverified. Final editorial audit and verification next. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Final editorial handoff — round 1

Unchanged pass-001. [Editorial findings and locations](../commentary/progress.md), [local reading copy](../commentary/reading-after.asm), [audit](../commentary/audit.json), [verification](../commentary/verification.json). The redirect's Continue, mission map and dialogue results are integrated. Verified new script boundaries and updated review locations. Final audit passed for 604 regions and 985 reviewed unit references (636 distinct physical units). Byte-identical rebuild and reading refresh passed for source c441e2095cc2208a99a33e039dbaf72632a25b865aa9a60e9525e650602facd7. No pending editorial work, no new leads. Controller-only endgame remains unverified. No archive or cleanup performed in this phase.

## Terminal handoff — round 1 complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass-001 is final. The configured release binary independently passed store validate, map validate and verify on generated/pass-001. Internal, exported, checkpoint and both frozen commentary maps match. The final editorial audit and source verification above match the current game.asm hash. The reading copy differs only by its three wrapper lines. The 604 regions partition the image with evidence, including seven static return inferences supported by [neighbor comparisons](redirect/r1-check/check.txt). The [redirect review](redirect/r1-check/review.md) closes the remaining structural questions. No pending lead IDs or further cycle. Natural endgame and precise allocation of some data are unproven. No toolkit issues found.

[Archive options](../archive-options.json) preserve the redirect plan and review. The only omitted Markdown is r1/counts.md, reproduced verbatim above. All 12 analysis/commentary Markdown paths checked against the toolkit selection rules. No archive, cleanup or publication performed.
