# Disassembly progress

Initial workspace record — Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized empty state, no baseline or incoming leads. Separate disassembly worker assigned.

## Round 1 disassembly, pass-001 — incomplete

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

Bank | Code | Data including text/images | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
0 | 7327 | 864 | 1
1 | 1472 | 6720 | 0
2 | 3637 | 4555 | 0
3 | 1136 | 7056 | 0
4 | 502 | 7690 | 0
5 | 0 | 8192 | 0
6 | 173 | 8019 | 0
7 | 9 | 8183 | 0
8 | 4436 | 3756 | 0
9 | 0 | 8192 | 0
10 | 0 | 8192 | 0
11 | 4056 | 4136 | 0
12 | 7138 | 1053 | 1
13 | 6064 | 2125 | 3
14 | 6112 | 2079 | 1
15 | 2598 | 5594 | 0

19819 instructions / 44660 code bytes, 86422 noncode. 1065 map annotations with evidence, 40 labels. Full commentary and editorial review pending. Sampled execution only, 1802 ordinary ROM opcode locations (3943 bytes), 3648 further artificial only (8179 bytes). No incoming leads. See [scenarios](scenarios.json) for individual gains.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical, [checkpoint map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm). map.validate, save, export and checkpoint validation passed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

[Investigation and handoff](investigation.md) and [gameplay](gameplay.md) cover the baseline, banked dispatch, traces, stage shortcuts and unresolved exit fragments. Unknown physical bytes $0077E, $19847, $1B477, $1B94F-$1B950 and $1D455. Rounding does not establish completion. Next phase is commentary, then redirect.

## Round 1 — commentary active

Input pass-001 verified, six unknown bytes independently confirmed. No incoming redirect leads. [Disassembly handoff](investigation.md).

Round 1 commentary complete on unchanged pass-001. All 1070 entries reviewed, [handoff](../commentary/progress.md), [byte-identical verification](../commentary/verification.json), reading copy refreshed. No lead IDs exchanged. Final editorial audit pending.

## Round 1 — redirect active

Input pass-001 with [five residual ranges](../commentary/uncertainties.md). Review exit contracts and alternate sprite path, investigate independent promising avenues and progression.

## Round 1 — redirect r1-tail concluded, terminal incomplete accepted

Input and output pass-001 (map SHA-256 59e9fddf65f2609d8065e632137523c99f909937ace4cb89b62b7c64cdb2bf9a). No leads consumed or produced. [Lead ledger](leads.json), [attempt](redirect/r1-tail/progress.md), [rejection review and assisted progression](redirect/r1-tail/handoff.md). Tested actor counter gate and ending continuation to high scores. Boss defeat and separate credits unverified. See replay note there for regenerated t16 aggregate, original hash unavailable.

Coordinator checked [search method](redirect/r1-tail/test.py), [output](redirect/r1-tail/test.log) and the five corresponding [assembly](../commentary/source/game.asm) neighborhoods. Eight JMP/RTS comparators have independent branches providing a return contract. The four residual positions share only adjacency and byte value. Even the motion tail transfers its stack to the motion helper, leaving no local role to distinguish a retained RTS from a separator. The adjacent accepted JMPs have specific handler destinations, stronger evidence than a possible standalone return. At B93F the hide loop returns, and the lower phase goes directly to B941. A BMI to B975 bypasses the ActorLatch load and OAM write. Neither a compatible independent register contract nor a competing record boundary is supported. The apparent word in page zero cannot select this physical page by itself. Missing execution is not a veto. The ambiguity is structural and local, no changed premise or further discriminating route identified. Keep all six bytes unknown. Proceed to targeted final editorial acceptance.

## Round 1 — final handoff, classification incomplete

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

The rounded figure includes 44660 code and 86422 noncode bytes. Unknown physical offsets remain $0077E, $19847, $1B477, $1B94F–$1B950 and $1D455. [Pass-001](../maps/pass-001.json) is the final checkpoint. Both store and portable map validated again with the configured release binary. Current map, state and frozen commentary baseline match the checkpoint. No pending actionable leads. The [rejection review](redirect/r1-tail/handoff.md) and [attempt record](redirect/r1-tail/progress.md) are explicitly selected in [archive options](../archive-options.json). No disposable extra Markdown. No archive or publication performed.

[Final commentary](../commentary/progress.md) includes branch and frame naming repairs and corrected source locations. [Audit](../commentary/audit.json) accepted all 1070 regions and 1243 units. [Verification](../commentary/verification.json) confirms the edited assembly rebuild is byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. [Remaining uncertainties](../commentary/uncertainties.md) include actor identities and table partitions. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Workflow finished with classification incomplete.

## Round 2 disassembly — pass-002 complete under explicit user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Restored [pass-001](../maps/pass-001.json). The physical complement including header matched exactly [[1918,1],[104519,1],[111735,1],[112975,2],[119893,1]] in decimal offset,length pairs. The user explicitly authorized only these six bytes as generic Data of unknown meaning despite structural ambiguity. Applied map.annotate with Manual provenance and zero confidence in the structural inference, IDs 1066–1070. All 1065 existing annotations remain unchanged.

At $0077E (bank 0), $19847 (12), $1B477 (13) and $1D455 (14), $60 following JMP could be a return or separator. At $1B94F–$1B950 (13), a possible BMI lacks an established entry contract. See [prior review](redirect/r1-tail/handoff.md). No new evidence establishes code versus data, reachability, padding or use. No leads, redirect research or execution changes this pass.

Header 16/0 classified/unknown. Each physical PRG bank 0–15 has 8192/0. Totals are 44660 code and 86428 noncode including the six Manual bytes. map.validate passed before and after annotation. Saved state and current export match [pass-002](../maps/pass-002.json). Checkpoint validation and [byte-identical verification](pass-002-verification.json) passed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off to commentary for the five changed regions, preserving previous editorial work.

## Round 2 commentary complete on pass-002

[Prior commentary](round-1/commentary/) preserved. [Current handoff](../commentary/progress.md) covers 1,070 regions and 1,243 units with five new Manual Data notes. No deferred ranges or leads. The six bytes remain [uninterpreted](../commentary/uncertainties.md). [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Ready for redirect closure and final editorial audit.

## Round 2 redirect closed on pass-002

[Pass-002](../maps/pass-002.json), current map and analysis state match. Sorted physical intervals cover 131,088 of 131,088 bytes without gaps or overlaps. The unknown complement is empty. The [lead ledger](leads.json) has no open leads. Redirect proposed and accepted zero bytes.

All 1,065 earlier records are unchanged. The five additions cover exactly the six bytes in the [r1-tail review](redirect/r1-tail/handoff.md). Their Manual Data status rests on the user's exception. Structural role and reachability remain unresolved. With no remaining ranges or changed evidence, no experiments were repeated. Proceed to final editorial audit and verification.

## Round 2 terminal handoff under the authorized exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The 131,082 evidence-backed bytes comprise 44,660 code bytes and 86,422 other bytes including the header. Six further bytes are Manual Data solely by user authorization at decimal offset/length pairs [[1918,1],[104519,1],[111735,1],[112975,2],[119893,1]]. Their structural role remains unproven. See the [retained conclusions](investigation.md) and [rejection review](redirect/r1-tail/handoff.md). All physical intervals have annotations. The following columns are disjoint.

Physical bank | Code | Other evidence-backed | Manual Data | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 0 | 0
0 | 7327 | 864 | 1 | 0
1 | 1472 | 6720 | 0 | 0
2 | 3637 | 4555 | 0 | 0
3 | 1136 | 7056 | 0 | 0
4 | 502 | 7690 | 0 | 0
5 | 0 | 8192 | 0 | 0
6 | 173 | 8019 | 0 | 0
7 | 9 | 8183 | 0 | 0
8 | 4436 | 3756 | 0 | 0
9 | 0 | 8192 | 0 | 0
10 | 0 | 8192 | 0 | 0
11 | 4056 | 4136 | 0 | 0
12 | 7138 | 1053 | 1 | 0
13 | 6064 | 2125 | 3 | 0
14 | 6112 | 2079 | 1 | 0
15 | 2598 | 5594 | 0 | 0

Final input and output [pass-002](../maps/pass-002.json) match [current map](../maps/current.json), state and frozen commentary map and state. SHA-256 7cd38974c52e788bae749e600ffcc49f413ba93d185a7724cf0b6d750e847909. State and portable map validated. [Checkpoint verification](pass-002-verification.json) and [edited source verification](../commentary/verification.json) both reproduced input SHA-256 721be1420476d69359f0695b92cb998add9b7e09d765e322c9660e20d9e3609b. [Strict audit](../commentary/audit.json) passed all 1,070 regions and 1,243 units. [Commentary handoff](../commentary/progress.md) and [reading copy](../commentary/reading-after.asm) current.

No [lead IDs](leads.json) consumed or produced. [Execution coverage](scenarios.json) unchanged from round 1, including assisted ending and high scores. Boss defeat and separate credits remain unverified. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) retain the exception, game profile, redirect records and prior commentary conclusions. Only superseded copies of phase instructions are designated for omission. No archive, cleanup or publication performed.
