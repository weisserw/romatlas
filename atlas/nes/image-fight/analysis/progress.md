# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is initialized workspace, no verified baseline or incoming leads.

### Round 1 results

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

40,704 code and 221,456 data including images. Observed 3,092 unique instruction starts spanning 6,545 bytes, of which 3,822 bytes had controller-only evidence. All 744 regions carry evidence and 40 have labels. Structural coverage complete pending independent review. Editorial review and readable source commentary still pending.

| Physical bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 2656 | 5536 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 3223 | 4969 | 0 |
| PRG 4 | 3353 | 4839 | 0 |
| PRG 5 | 1886 | 6306 | 0 |
| PRG 6 | 1573 | 6619 | 0 |
| PRG 7 | 443 | 7749 | 0 |
| PRG 8 | 712 | 7480 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 3281 | 4911 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 2646 | 5546 | 0 |
| PRG 13 | 7514 | 678 | 0 |
| PRG 14 | 7542 | 650 | 0 |
| PRG 15 | 5875 | 2317 | 0 |
| CHR 0–127, each 1 KiB | 0 | 1024 | 0 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Internal state and export matched. [Checkpoint map](../maps/pass-001.json) and [generated source](../generated/pass-001/game.asm). No incoming leads. See [investigation](investigation.md) for bank contracts, dispatch evidence and review priorities, [scenarios](scenarios.json) for all nine stage starts, final boss and artificial ending entry. No proof of full credits or natural late progression. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary in progress

Input pass-001, no lead IDs consumed or produced during disassembly. Coordinator checked contiguous evidence coverage and reported percentage. Independent review of inferred entries, dispatch boundaries and mixed data remains due at redirect.

## Round 1 — redirect in progress

[Commentary](../commentary/progress.md) on pass-001 covered all 744 regions, 1,208 reviewed units. Byte-identical [verification](../commentary/verification.json), reading copy refreshed, no toolkit issues found. Unchanged checkpoint pass-001. No lead IDs consumed or produced in commentary. [Review questions](../commentary/uncertainties.md) go to independent redirect. Editorial audit pending.

## Redirect 1 on pass-001

[Review and evidence](redirect/r1-bank/results.md) and [lead history](leads.json). Independent edge, consumer and register checks support all existing classes. Exact unknown complement empty, per-bank counts unchanged, 0 proposed or accepted bytes. Artificial boss-state shortcut preserves stack through ending and special game restart. Total evidence now 3182 starts / 6749 bytes including 90 / 204 newly sampled, unchanged map provenance. Five investigations verified. No ready structural leads. Final editorial review should explain stage 2 zero reads, object and audio directory bounds, and both demo aliases. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — final editorial acceptance in progress

Redirect r1-bank input/output pass-001, no incoming IDs. Verified r1-edges, r1-dictionaries, r1-sprites, r1-audio-demo and r1-ending. No remaining structural leads. Apply the consumer findings in source, inspect literal table operands and run final commentary audit.

## Round 1 terminal handoff — Image Fight

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance complete at [pass-001](pass-001-verification.json). No new leads after r1-bank. Internal state, current map, checkpoint map and frozen commentary inputs have SHA-256 80ff861c2c5a6c1040b59c04f72500503b7e882e2efa5ed6d59e4ccc731f8884. Both configured validators passed. Coordinator reproduced [redirect](redirect/r1-bank/results.md) checks, verified current source hashes and expanded reading copy, and checked the 744 classified regions and 1,242 reviewed units partition all physical bytes. [Final audit](../commentary/audit.json) and independent verification of [commented source](../commentary/source/game.asm) rebuilt byte-identically. See [editorial review](../commentary/editorial-audit.md), [limits](../commentary/uncertainties.md), [lead history](leads.json) and [scenario checklist](scenarios.json). No toolkit issues found in [the report](toolkit-issues.md).

Trace evidence covers 6,749 instruction bytes including artificial cases, out of 40,704 code bytes. All nine stages sampled. The ending and second-loop startup used RAM shortcuts. No claim of unassisted completion, complete credits or execution of all classified code. No structural residuals or pending editorial work.

[Archive options](../archive-options.json) retain the redirect plan, results and original commentary questions alongside default documents. No additional disposable Markdown found. US title and year sources are in [gameplay](gameplay.md). Free disk 24 GiB, scratch 176 KiB. Prepared locally without archiving, cleanup or publication.
