# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly in progress

Input initialized state, no baseline or incoming leads.

## Round 1 disassembly • pass-001a

Ring King US. No incoming leads. Verified [baseline](baseline-verification.json), pass-001 and evidence wording revision [pass-001a](pass-001a-verification.json). map.validate and stock validator passed, ca65 rebuild byte-identical. [Map](../maps/pass-001a.json) SHA-256 b318f37ffabf56df62a767296c7da7d7364b679fbecb6be736a0339201a83a31. [Source](../generated/pass-001a/game.asm), [state](state.json), [evidence and caveats](investigation.md), [scenarios](scenarios.json), [gameplay](gameplay.md). One suspected input schema issue, no blocker in [toolkit report](toolkit-issues.md).

Natural Ranking rookie combat, Training, Tournament setup and Watch. Artificial time, rank and score advances reached World 1, decision, belt/password and follow-up bout. Fixed bank switch helpers and paired scene dispatch connected ordinary paths. Preserve the hypothetical bank 0 copied menu view and bank 1 $ACE4 operand overlap caveat. Next phase should comment all current source, checking these in particular. No unsupported claim of full natural playthrough or separate credits.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical | Code | Data incl. text and image | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 2519 | 5673 | 0 | 0 |
| PRG 1 | 8108 | 84 | 0 | 2986 |
| PRG 2 | 4340 | 3852 | 0 | 1249 |
| PRG 3 | 1263 | 6929 | 0 | 910 |
| PRG 4 | 727 | 7465 | 0 | 531 |
| PRG 5 | 3568 | 4624 | 0 | 1251 |
| PRG 6 | 7235 | 957 | 0 | 2798 |
| PRG 7 | 1268 | 6924 | 0 | 269 |
| CHR 0–7 each | 0 | 8192 | 0 | 0 |
| Total | 29028 | 102060 | 0 | 9994 |

Internal state has 828/828 evidence-bearing regions and 61 labels. 4,649 unique physical fetched instruction starts include 3,201 natural and 3,970 after RAM edits with overlap. Complete structural pass, full commentary and editorial audit pending.

## Round 1 commentary in progress

Input pass-001a, no lead IDs produced by disassembly. Classification percentage reported.

## Round 1 commentary · pass-001a

Input pass-001a and no incoming lead IDs. Output [commentary/source](../commentary/source/game.asm), [symbols](../commentary/source/symbols.inc), [reading copy](../commentary/reading-after.asm), [scope and verification](../commentary/progress.md), [redirect questions](../commentary/uncertainties.md). All 828 regions reviewed, 707 named units spanning all 131,088 classified bytes. No unknown or unreviewed range. [Fresh ca65 rebuild](c1/verify.json) byte-identical, [reading copy refreshed](c1/read.json). Editorial audit pending. No structural edits or new formal lead IDs. Check the bank 0 caption pointer discrepancy, defense operand path, fixed NMI bank behavior and optional bonus logic. Commentary handoff ready for redirect.

## Round 1 redirect in progress

Input pass-001a and full round 1 commentary. No outstanding formal lead IDs.

## Round 1 redirect r1 and transition to final acceptance

Input and output pass-001a, unchanged verified commentary. [Report](redirect/r1/report.md) and [ledger](leads.json) record no incoming, changed or ready IDs. Independent coverage check found no gaps. Controlled comparison, pickup and Watch exit tests and bank writer review resolve behavior without changing physical roles. NMI restores CPU registers only. Carry these findings, the rise records and DMC boundary into final editorial review.

## Final editorial acceptance · round 1

Input pass-001a with [redirect 1](redirect/r1/report.md). No lead IDs or map changes. [Accepted commentary](../commentary/progress.md) and [updated limitations](../commentary/uncertainties.md) integrate all redirect findings. [Fresh verification](c1/final-verify.json), [reading refresh](c1/final-read.json) and [final audit](c1/final-audit.json) passed. Source rebuild byte-identical. Full review covers 828 regions and 1,199 unit spans, 131,088 bytes. No deferred ranges. Map remains identical to frozen baseline. No archive or cleanup by this worker.

## Terminal handoff · whole ROM classified and editorial review accepted

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Checkpoint pass-001a](../maps/current.json) covers the header, all eight PRG banks and all CHR storage. The table above separates structural results from pass one execution. [Final audit](../commentary/audit.json), [verification](../commentary/verification.json), [review](../commentary/review.json) and [reading copy](../commentary/reading-after.asm) apply to the same map. Internal store and portable map validated. [Redirect](redirect/r1/report.md) closed with no pending [leads](leads.json). See [scenarios](scenarios.json) for assisted tests and [uncertainties](../commentary/uncertainties.md) for remaining interpretation limits. [NES-01](toolkit-issues.md) is a suspected input parameter issue with a working alternative. No blocker.

[Document selection](../archive-options.json) preserves the additional redirect report. The pass1 counts draft duplicates the table and summary above. No archive, publication or cleanup performed.
