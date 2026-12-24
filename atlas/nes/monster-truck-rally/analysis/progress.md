# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized workspace, no prior checkpoint or leads. Inspect and baseline pending.

## Round 1 disassembly handoff — incomplete
ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

Code / data / unknown by 8 KiB PRG bank, followed by header and CHR

- 0 — 2027 / 6165 / 0
- 1 — 2863 / 5329 / 0
- 2 — 6833 / 1359 / 0
- 3 — 6376 / 1814 / 2
- Header — 0 / 16 / 0
- CHR 0 through 3 each — 0 / 8192 / 0

614 regions with evidence, 18099 code bytes. Execution sample 4426 distinct ROM instruction starts (3543 natural, 883 additional artificial), 9695 instruction bytes. Full editorial review pending. No prior leads. See [investigation R1](investigation.md), [routes](scenarios.json), [listing](d1/listing) and [map builder](d1/build.py). Natural Combo, Rally Hill Climb and builder. Artificial tug and terminal Rally results returned to menu. Redirect should review isolated $60 at physical $7848 and $7F74 before inferring code. No remaining easy direct paths.

Internal map validated and saved, [current map](../maps/current.json) validated and [pass-001c](pass-001c-verification.json) rebuilt [source](../generated/pass-001c/game.asm) byte-identically, ROM SHA-256 e50c59d6e7347fbe7c63ef0b46aa1eba525d35e8545bdb00c66d060d022be703. Earlier pass-001 and duplicate pass-001b superseded by corrected sprite offset label. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active
Input pass-001c, no lead IDs consumed or produced. Review full source including unresolved intervals.

## Round 1 commentary handoff — pass-001c
Current-source readability complete across 616 inventory entries, 305 distinct units, 997 named control-flow starts. [Progress and verification](../commentary/progress.md), [review](../commentary/review.json), [source](../commentary/source/game.asm), [refreshed reading copy](../commentary/reading-after.asm). Fresh verify byte-identical, original ROM SHA-256 e50c59d6e7347fbe7c63ef0b46aa1eba525d35e8545bdb00c66d060d022be703. No structural or execution coverage change. Final editorial audit pending. No toolkit issues found ([report](toolkit-issues.md)).

Redirect R1-RTS remains open at physical $7848/$7F74. [Uncertainties and proposed checks](../commentary/uncertainties.md) include load and bonus semantics and internal course and sound partitioning. No new lead IDs.

## Round 1 — redirect active
Input pass-001c and verified commentary. Investigate R1-RTS and remaining structural questions.

## Round 1 redirect handoff — pass-001c, incomplete
[Rejection review](redirect/r1-contract/review.md), [complement](redirect/r1-contract/check.txt), [routes](scenarios.json), [observations](redirect/r1-contract/observations.txt), [leads](leads.json). R1-RTS blocked, no ready leads. File $7848 and $7F74, bank 3 CPU $F838 and $FF64 remain ambiguous between spare byte and return. No supported indirect entry, data extension or independent epilogue convention. Proposed 0, accepted 0. 18099 code, 47451 data, 2 unknown, unchanged per-bank and annotation totals above. [Verified checkpoint](pass-001c-verification.json) and completed current commentary unchanged. No map or source edits.

Nonzero time fix progressed Rally Hill into Drag. Sled Pull, Donuts and Draw Bridge exercised, including targeted artificial opposite-ramp fetches. Aggregate sample now 5017 ROM instruction starts (3543 natural and 1474 additional artificial), 10963 instruction bytes by listing boundaries. All new sites previously classified. Existing terminal results return to menu. No toolkit issues found ([report](toolkit-issues.md)).

## Coordinator rejection decision and final acceptance in progress
I accept the [R1-RTS review](redirect/r1-contract/review.md) for pass-001c. Checked raw bytes, [listing](d1/listing), [dispatch construction](d1/roots.py), [comparison and extent checks](redirect/r1-contract/check.py) and [results](redirect/r1-contract/check.txt). The $F835 jump and both $F7F4 range tests bypass $F838, including the artificial [ramp path](redirect/r1-contract/observations.txt) returning through $F826. The $FF61 loop exits to $FF63, and the two $64,$FF pairs at $CF4D and $CF58 have independent byte/nibble consumers at $CED3. Neither dispatch structure supplies a competing target. Unlike the static initializer at $D3B7, each isolated return lacks a distinct operation or continuation supporting its boundaries as code. The nine comparable accepted returns have independent transfers. This comparison weakens a redundant-return convention without disproving one. No adjacent data contract or pattern singles out either byte as data. Missing execution alone decided neither claim. No useful revised test or ready lead remains. Final editorial review should incorporate the new event evidence.

## Final editorial handoff — pass-001c
[Editorial acceptance](../commentary/editorial-audit.md) passed the [final audit](../commentary/audit.json), including 616 reviewed entries, 757 unit fragments, byte-identical verification and refreshed [reading copy](../commentary/reading-after.asm). ROM SHA-256 e50c59d6e7347fbe7c63ef0b46aa1eba525d35e8545bdb00c66d060d022be703. The [updated source](../commentary/source/game.asm) incorporates scoring, Sled Pull, Donuts, Draw Bridge and graphics table evidence. Historical source line links refer to the [pre-editorial copy](round-1/pre-editorial/game.asm). No pending readability gaps. Structural classification remains incomplete at physical $7848 and $7F74. [Uncertainties](../commentary/uncertainties.md). No toolkit issues found ([report](toolkit-issues.md)).

## Terminal coordinator handoff — round 1, incomplete
ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

The percentage rounds up. The internal store has 614 evidence-bearing regions, 18099 code bytes and 47451 non-code bytes. Physical $7848 and $7F74 remain unknown. R1-RTS exhausted for the present evidence, with no ready lead. See the [review](redirect/r1-contract/review.md) and [lead record](leads.json). Store and portable map validation passed. Current map matches pass-001c and frozen baseline, state matches frozen phase 1. Final source and ROM hashes match the audit and verification reports. The coordinator workflow ends here with classification incomplete. [Archive options](../archive-options.json) preserve the redirect plan, rejection review and earlier uncertainty handoff alongside the standard documents. No scratch Markdown requires omission. No archive or publication performed.

## Round 2 disassembly handoff — pass-002
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof only for the verified pass-001c internal complement `[[30792,1],[32628,1]]` (physical offset, length). Fixed PRG [0,1,2,3], bank 3, file $7848 / CPU $F838 and file $7F74 / CPU $FF64. Added unlabeled Manual Data regions 615 and 616 with zero confidence via map.annotate. Meaning unknown. [R1-RTS](redirect/r1-contract/review.md) remains exhausted and ambiguous between spare bytes and returns. No new research, gameplay or reachability claim.

65550 evidence-backed bytes (18099 code, 47451 non-code) plus 2 manual exceptions yield 47453 total non-code bytes. PRG banks 0–3 each have 8192 classified and 0 unknown. Bank 3 now has 6376 code and 1816 non-code. Header 16 and CHR banks 0–3 each 8192 fully classified. Execution sample unchanged at 5017 starts and 10963 instruction bytes. Commentary handoff pending for pass-002.

All 614 prior regions preserved. Internal validation and [portable map](../maps/pass-002.json) validation passed. State, current export and checkpoint map match. [Rebuild](pass-002-verification.json) of [source](../generated/pass-002/game.asm) byte-identical. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary handoff — pass-002
[Current-source readability](../commentary/progress.md) complete across 616 entries and 757 unit fragments. [Prior commentary](round-2/prior-commentary/) preserved. Reused 614 unchanged regions and revised both Manual Data notes. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No readability gaps. [R1-RTS and gameplay uncertainties](../commentary/uncertainties.md) remain. Final editorial acceptance pending.

## Round 2 redirect handoff — pass-002
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Checked [map](../maps/pass-002.json) continuity and both [commentary exceptions](../commentary/uncertainties.md). Of 65552 bytes, 65550 have structural support. Only file $7848 and $7F74 use the authorized one-byte Manual Data fallback. Ramp exits bypass the first and sprite clearing returns before the second. Neither observation resolves spare byte versus redundant return. The accepted [R1-RTS review](redirect/r1-contract/review.md) stands. No new evidence or actionable [lead](leads.json) emerged. No experiments or classification changes. Ready for final editorial review.

## Round 2 terminal coordinator handoff — pass-002
ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

From pass-001c to pass-002 the only additions were the two user-authorized [Manual Data exceptions](investigation.md#pass-002-conclusion), physical `[[30792,1],[32628,1]]`. Evidence supports 65550 bytes. The spare-byte versus return ambiguity persists for both exceptions. No lead IDs consumed or produced in round 2. [R1-RTS](leads.json) remains unresolved on the merits. The [review](redirect/r1-contract/review.md) stands without further research.

Store and portable validation passed. The [checkpoint](pass-002-verification.json) and [commented source](../commentary/source/game.asm) rebuilt byte-identically against ROM SHA-256 e50c59d6e7347fbe7c63ef0b46aa1eba525d35e8545bdb00c66d060d022be703. Current state and map match the frozen commentary inputs. [Editorial acceptance](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed with 616 regions and 757 unit fragments. No pending readability work. [Reading copy](../commentary/reading-after.asm) refreshed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the exception, game profile and additional final records. Only superseded copies of worker instructions are marked for omission. No archive, cleanup or publication performed. Workflow complete under the explicit exception.
