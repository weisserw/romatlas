# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Input is initialized workspace, no baseline, checkpoint or incoming leads.

## Round 1 disassembly, pass-001

ROM classification: 99.99% (262132 / 262160 bytes classified; 28 bytes unknown).

Physical 8 KiB PRG bank | Code | Data | Unknown | Observed code bytes
---|---:|---:|---:|---:
Header | 0 | 16 | 0 | 0
0 | 648 | 7542 | 2 | 442
1 | 337 | 7851 | 4 | 0
2 | 0 | 8192 | 0 | 0
3 | 184 | 8008 | 0 | 0
4 | 0 | 8192 | 0 | 0
5 | 184 | 8008 | 0 | 0
6 | 0 | 8192 | 0 | 0
7 | 184 | 8008 | 0 | 0
8 | 0 | 8192 | 0 | 0
9 | 184 | 8008 | 0 | 0
10 | 0 | 8192 | 0 | 0
11 | 184 | 8008 | 0 | 0
12 | 0 | 8192 | 0 | 0
13 | 184 | 8008 | 0 | 0
14 | 1011 | 7181 | 0 | 432
15 | 6629 | 1563 | 0 | 970
16 | 0 | 8192 | 0 | 0
17 | 184 | 8008 | 0 | 0
18 | 0 | 8192 | 0 | 0
19 | 184 | 8008 | 0 | 0
20 | 0 | 8192 | 0 | 0
21 | 184 | 8008 | 0 | 0
22 | 0 | 8192 | 0 | 0
23 | 184 | 8008 | 0 | 0
24 | 7846 | 345 | 1 | 881
25 | 7340 | 848 | 4 | 1131
26 | 757 | 7435 | 0 | 503
27 | 205 | 7987 | 0 | 13
28 | 348 | 7844 | 0 | 339
29 | 184 | 8008 | 0 | 0
30 | 7471 | 715 | 6 | 2284
31 | 6495 | 1686 | 11 | 4248
Whole file | 41111 | 221021 | 28 | 11243

Unknown file offsets (hex start + decimal length) 00044+2, 030A9+4, 31F45+1, 32D96+1, 33DBD+3, 3C71B+1, 3CA03+1, 3CF23+3, 3CFF4+1, 3E418+1, 3F02C+10.

926 regions, all with evidence, 52 labels. 5357 accepted ROM instruction starts, 3912 also seen without edits. Context aggregate loss zero on retained trials. Detail intentionally dropped.

No incoming leads. Static evidence and route details in [investigation](investigation.md), [scenarios](scenarios.json) and [gameplay](gameplay.md). ROM-free [current map](../maps/current.json), [verified checkpoint](pass-001-verification.json) and internal [state](state.json) validated. Baseline and pass-001 both byte-identical. Incomplete pending residual role review and full commentary. No claims about unused code. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

The [investigation handoff](investigation.md#evidence-and-redirect-handoff) covers vector discovery, object dispatch, bank replicas, mixed data and remaining stub ambiguities. See [credits](d1/credits.png), [road](d1/road.png), [inventory](d1/menu.png), [two-player](d1/twop.png), [later combat](d1/deepfire.png). First and later gameplay include artificial branches as marked in scenarios. No full game completion claim. Next phase is full commentary on [source](../generated/pass-001/game.asm).

## Round 1 · commentary active
Input pass-001 verified, no leads consumed or produced by disassembly. Full classified source pending.

## Round 1 · commentary verified, redirect active
Pass-001 unchanged. [Review](../commentary/progress.md) covers 937 entries, no deferred source. [Verification](../commentary/verification.json) byte-identical, reading copy refreshed. No lead IDs consumed or produced. [Residual questions](../commentary/uncertainties.md) include corrected DAC interpretation. Redirect input is pass-001 and this commentary.

## Round 1 · redirect r1 handoff

Pass-001 unchanged at 41,111 code + 221,021 other classified + 28 unknown. [Review and exact dispositions](redirect/r1/review.md), [audit](redirect/r1/results), [scenarios](scenarios.json). Independent aligned slots, restore contract, duplicate shot pair and shifted scrolling task prefix support [ready leads](leads.json) R1-screen, R1-score, R1-shot and R1-scroll. Proposed 18, accepted zero in redirect. Rechecked DAC pages and six indirect dispatches. Artificial admission cost two hearts and reached opponent selection, no conflicting fetches. Next independent disassembly review, preserve prior evidence. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

## Round 2 · disassembly active
Pass-001 unchanged by redirect. Consume R1-screen, R1-score, R1-shot, R1-scroll from [r1](redirect/r1/review.md). Review independently. Preserve commentary for physical carry-forward.

## Round 2 disassembly, pass-002

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

Physical 8 KiB PRG bank | Code | Data | Unknown | Observed code bytes
---|---:|---:|---:|---:
Header | 0 | 16 | 0 | 0
0 | 648 | 7544 | 0 | 442
1 | 340 | 7851 | 1 | 0
2 | 0 | 8192 | 0 | 0
3 | 184 | 8008 | 0 | 0
4 | 0 | 8192 | 0 | 0
5 | 184 | 8008 | 0 | 0
6 | 0 | 8192 | 0 | 0
7 | 184 | 8008 | 0 | 0
8 | 0 | 8192 | 0 | 0
9 | 184 | 8008 | 0 | 0
10 | 0 | 8192 | 0 | 0
11 | 184 | 8008 | 0 | 0
12 | 0 | 8192 | 0 | 0
13 | 184 | 8008 | 0 | 0
14 | 1011 | 7181 | 0 | 432
15 | 6629 | 1563 | 0 | 970
16 | 0 | 8192 | 0 | 0
17 | 184 | 8008 | 0 | 0
18 | 0 | 8192 | 0 | 0
19 | 184 | 8008 | 0 | 0
20 | 0 | 8192 | 0 | 0
21 | 184 | 8008 | 0 | 0
22 | 0 | 8192 | 0 | 0
23 | 184 | 8008 | 0 | 0
24 | 7846 | 345 | 1 | 881
25 | 7343 | 848 | 1 | 1131
26 | 757 | 7435 | 0 | 503
27 | 205 | 7987 | 0 | 13
28 | 348 | 7844 | 0 | 339
29 | 184 | 8008 | 0 | 0
30 | 7471 | 715 | 6 | 2284
31 | 6495 | 1696 | 1 | 4248
Whole file | 41117 | 221033 | 10 | 11243

Unknown file offsets (hex start + decimal length) 030AC+1, 31F45+1, 32D96+1, 3C71B+1, 3CA03+1, 3CF23+3, 3CFF4+1, 3E418+1.

- R1-screen verified at $00044+2 as Static Data. Eight independently called nine-byte wrappers. Slot five ends at +6 with RTS replacing the normal JMP. Two repeated bytes complete its stride before $8036.
- R1-score verified at $030A9+3 as Static Code. Duplicate of adjacent $B096 score exit targeting $B06E. The score entry saves X,Y in $63,$64 and both comparison paths share this restore and return contract. Entry here unconfirmed.
- R1-shot verified at $33DBD+3 as Static Code. Visibility and cleanup jumps repeated in order at $BC56 and $BE1F with cleanup branches. X still indexes shot flags for $BB93 and impact branch skips to $BDB0. Entry here unconfirmed.
- R1-scroll verified at $3F02C+10 as Static Data. After eighteen upload ends, ten bytes match the $F026 task prefix with all three call targets shifted down $2A0 into transfer metadata. Fourth call truncated at independently seeded task.

[Boundary checks](d2/check.py), [annotation recipe](d2/apply.py), [redirect controls](redirect/r1/results), [leads](leads.json). Only retry if contrary entry or bank evidence appears. P0 [0,1,30,31] for screen and score, P12 [24,25,30,31] for shot, fixed [null,null,30,31] for scroll. Screen upload pointers advance by eight as callers advance by nine. The restore jumps end before $B09C. The middle shot branch at file $33DAE skips cleanup, while $33C0D and $33E16 enter the corresponding cleanup copies. End minus source lengths for scroll are sixteen $240 and two $C0. The $F025 seed resumes at $F026. No build history or runtime entry assumed.

Corrected six StageRecords labels to SampleDirectoryPage1 through 6 and named SampleDirectory at $E2BC. PlaySample drives $4011, selecting low pair [2P,2P+1] from 69 pairs. The initial one-to-one index hypothesis failed. Page one omits indices 1–4, and pages two through five repeat one pair each. All pairs fit. Full pointer arrays, signed lookahead and FF tails checked independently. Preserve this nuance in commentary.

All 930 regions have evidence, 53 labels. Map Observed bytes unchanged. [Retained scenarios](scenarios.json) union 5968 ROM starts including edited states. Earlier 3912 natural starts stand. Reused later combat, encounter, credits and underground opponent selection. Further intermediate stages or purchase variants do not discriminate isolated exits from spacing. No new execution claims.

Incomplete despite rounding. Seven isolated returns and $CF13 remain ambiguous under [local review](redirect/r1/review.md). The duplicate restore does not require an extra return, and the interlude jump lacks the shot pair's repeated control pattern. For redirect compare cross-routine conventions for terminal returns after jumps and data, and independent task transition contracts for $CF13. Next full commentary on [pass-002](../generated/pass-002/game.asm), including r1 shop notes. Internal map validated after load and edits, [export](../maps/current.json) validated and [checkpoint](pass-002-verification.json) byte-identical. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active
Input pass-002 verified. All four r1 leads accepted, no new IDs. Carry forward pass-001 commentary with changed boundaries, shop and DAC evidence.

## Round 2 · commentary verified, redirect active
Pass-002 and frozen inputs match. [Commentary](../commentary/progress.md) reviewed 938 entries, byte-identical, reading refreshed. No commentary lead IDs. Investigate remaining eight spans per [uncertainties](../commentary/uncertainties.md).

## Round 2 · redirect handoff
[Pass-002 r2](redirect/r2/review.md) compared repeated stage exits and carry-release idioms against dispatch and stack contracts. Added R2-interlude and R2-actor, 4 Static Code bytes proposed for independent review, zero annotated. 10 bytes remain in 8 intervals. Prior routes retained. If both approved six isolated returns remain. [Ledger and controls](redirect/r2/results), [leads](leads.json).

## Round 3 · disassembly active
Pass-002, review R2-interlude and R2-actor independently.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

Physical 8 KiB PRG bank | Code | Data incl. text | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
0 | 648 | 7544 | 8192 | 0
1 | 340 | 7851 | 8191 | 1
2 | 0 | 8192 | 8192 | 0
3 | 184 | 8008 | 8192 | 0
4 | 0 | 8192 | 8192 | 0
5 | 184 | 8008 | 8192 | 0
6 | 0 | 8192 | 8192 | 0
7 | 184 | 8008 | 8192 | 0
8 | 0 | 8192 | 8192 | 0
9 | 184 | 8008 | 8192 | 0
10 | 0 | 8192 | 8192 | 0
11 | 184 | 8008 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 184 | 8008 | 8192 | 0
14 | 1011 | 7181 | 8192 | 0
15 | 6629 | 1563 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 184 | 8008 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 184 | 8008 | 8192 | 0
20 | 0 | 8192 | 8192 | 0
21 | 184 | 8008 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 184 | 8008 | 8192 | 0
24 | 7846 | 345 | 8191 | 1
25 | 7343 | 848 | 8191 | 1
26 | 757 | 7435 | 8192 | 0
27 | 205 | 7987 | 8192 | 0
28 | 348 | 7844 | 8192 | 0
29 | 184 | 8008 | 8192 | 0
30 | 7474 | 715 | 8189 | 3
31 | 6495 | 1696 | 8191 | 1
Whole file | 41120 | 221033 | 262153 | 7

Unknown physical offsets, one byte each, $030AC, $31F45, $32D96, $3C71B, $3CA03, $3CFF4, $3E418.

- R2-interlude verified at $3CF23+3 fixed [null,null,30,31] $CF13. Static Code 0.92. $CDC8 BEQ and $CED3 countdown with BNE +11 around the $CEE4 jump converge on $CDE9. The identical jump ends the same task graph immediately before called $CF16, with a parallel duplicated first interlude exit at $CD80/$CDEF. Stop slots 6 through 12 step 2, map scene window, draw message and tail sleep with $C97B preserved. This coherent current target and sibling duplication favor a redundant exit over stale data. $CF10 jumps to $CCEA. No fallthrough or known entry. Only on contrary bank or entry evidence.
- R2-actor rejected at $31F45+1 [24,25,30,31] $9F35. The dispatch frame supports RTS and type $28 starts at $9F36, but the six comparison tails all test carry from JSR and skip release by +3. Here CMP #$10 feeds BCS +0 into release on both paths. Type $27 returns for low phase via BCC backwards, opposite the BCS condition. The paired logic supports the existing hit handler through JMP, without distinguishing a vestigial return from a spare byte. Reopen with an independent terminal convention for phase tests or new entry evidence.

[Checks and annotation](d3/apply.py), [lead history](leads.json), [remaining six decisions](redirect/r2/review.md), [controls](redirect/r2/results). Reused [scenarios](scenarios.json) covering natural play and edited later combat, boss, credits and shop. No new runtime claims. Additional play or forced returns would not distinguish these isolated bytes. All connected task and actor paths are mapped.

Incomplete. Next review [pass-003 source](../generated/pass-003/game.asm) for commentary, then consider whether a shared convention predicts isolated $60 bytes at both code and data boundaries. Validated internal map and export, all 930 earlier regions preserved. [Checkpoint](pass-003-verification.json) byte-identical. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · commentary active
Pass-003 verified. R2-interlude accepted, R2-actor rejected. Carry forward reviewed source.

## Round 3 · commentary verified, redirect active
Pass-003 unchanged. [Readable source handoff](../commentary/progress.md), 938 entries, fresh verification and reading copy. No new lead IDs. Review seven isolated bytes.

R3 [plan](redirect/r3/plan.md) active. Both fixed data boundaries follow JMP QueueVideoRows. Compare that transfer's other boundaries and phase, alignment and selector controls.

## Round 3 redirect · pass-003 incomplete
[Rejection review](redirect/r3/review.md), [exact ledger](redirect/r3/results), [leads](leads.json). Seven single bytes remain among 262,160. Tested shared video-transfer boundaries, alignment, phase conditions and setter tails. Neither an inert trailer nor a vestigial return uniquely predicted. R2-actor remains rejected, no new ready IDs, zero proposed or accepted bytes. Later combat, shop and credits reviewed. Pending coordinator assessment.

## Round 3 · coordinator rejection assessment and final acceptance in progress

I accept [r3](redirect/r3/review.md) as structural exhaustion for pass-003. Checked [reference search](redirect/r1/interim), [return controls](redirect/r2/results), [comparison method](redirect/r3/test.py), [primary ledger](redirect/r3/results) and source including the score, setter, scroll reset, actor, palette, row and message paths. Source at FinishModeActorHit confirms both outcomes reach FreeActor. Phase tests leading to release and the earlier low-phase skip do not predict an extra exit here. Unlike the accepted duplicated interlude target, the byte encodes no matching destination. The repeated QueueVideoRows boundary is real but both trailing bytes are in dispute. The service consumes dimensions, and the separate empty-slot branch explains the independently established return near DrawPlayerMenu. No slot width predicts either trailer as with R1-screen. The score restore and cursor loop perform their own stack handling. The setter returns directly and the title reset already returns. These constraints rule out required continuations without ruling out vestigial code or proving data. No caller requirement imposed. No corrected inference or productive test identified. Reviewed scenario progression including artificial ending and credits. No further classification cycle justified. Seven gaps remain. Final editorial gate pending.

## Round 3 · terminal handoff, classification incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

[Final handoff](handoff.md) · [pass-003](pass-003-verification.json) · [lead decisions](leads.json) · [rejection review](redirect/r3/review.md) · [commentary](../commentary/progress.md) · [editorial audit](../commentary/audit.json).

No change to pass-003 at acceptance. Recounted unique physical offsets and confirmed seven gaps. Configured store and map validators passed. Input and rebuilt images from baseline, all three checkpoints and final commentary match the workspace SHA-256. Confirmed current source hash, frozen inputs, refreshed reading copy, 938 reviewed entries and 1,826 reviewed unit records. No open ready leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) include 11 additional final documents and omit only six prior copies of phase instructions. Checked game metadata and all Markdown selections. No archive run, publication or cleanup.

## Pass-004 · User-authorized closure

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before mutation the unique physical complement of pass-003 matched the authorized decimal offset and length pairs exactly, including the 16-byte header in addressing.

`[[12460,1],[204613,1],[208278,1],[247579,1],[248323,1],[249844,1],[255000,1]]`

The [prior review](redirect/r3/review.md) left each $60 ambiguous between RTS and spare storage. Under the user's explicit exception, [map.annotate](d4/apply.py) assigned only these bytes unlabeled generic Data with Manual provenance and zero confidence in the structural interpretation. Meaning remains unknown. $B09C uses [0,1,30,31], $9F35 and $AD86 use [24,25,30,31], and $C70B, $C9F3, $CFE4 and $E408 use fixed [null,null,30,31]. The [lead decisions](leads.json) stand, including rejection of R2-actor as inferred code. No new research, play or execution claims. The [scenarios](scenarios.json) still cover 5,968 ROM instruction starts including 3,912 natural starts.

All 32 physical 8 KiB PRG banks (0 through 31) individually have 8,192 classified bytes and zero unknown. The header has 16 classified and zero unknown. All 931 earlier regions survived unchanged. Internal validation, save, export, portable validation and recount passed. The [pass-004 rebuild](pass-004-verification.json) matched input/game.nes byte for byte in toolkit verification and cmp. [No toolkit issues found](toolkit-issues.md).

Handoff for commentary and audit of [pass-004 source](../generated/pass-004/game.asm) and [map](../maps/pass-004.json). Classification is complete under the authorized exception. Preserve the uncertainty of the seven manual assignments.

## Round 4 · disassembly verified, commentary active

Input pass-003, output pass-004. No lead IDs consumed or produced. All 938 regions carry evidence or the explicit exception. The 262,153 evidence-backed bytes comprise 41,120 code, 220,773 data including the header and 260 text. Seven further bytes are Manual Data. The other-content column includes text and manual assignments.

Physical bank | Code | Other content | Of which Manual | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 0 | 0
0 | 648 | 7544 | 0 | 0
1 | 340 | 7852 | 1 | 0
2 | 0 | 8192 | 0 | 0
3 | 184 | 8008 | 0 | 0
4 | 0 | 8192 | 0 | 0
5 | 184 | 8008 | 0 | 0
6 | 0 | 8192 | 0 | 0
7 | 184 | 8008 | 0 | 0
8 | 0 | 8192 | 0 | 0
9 | 184 | 8008 | 0 | 0
10 | 0 | 8192 | 0 | 0
11 | 184 | 8008 | 0 | 0
12 | 0 | 8192 | 0 | 0
13 | 184 | 8008 | 0 | 0
14 | 1011 | 7181 | 0 | 0
15 | 6629 | 1563 | 0 | 0
16 | 0 | 8192 | 0 | 0
17 | 184 | 8008 | 0 | 0
18 | 0 | 8192 | 0 | 0
19 | 184 | 8008 | 0 | 0
20 | 0 | 8192 | 0 | 0
21 | 184 | 8008 | 0 | 0
22 | 0 | 8192 | 0 | 0
23 | 184 | 8008 | 0 | 0
24 | 7846 | 346 | 1 | 0
25 | 7343 | 849 | 1 | 0
26 | 757 | 7435 | 0 | 0
27 | 205 | 7987 | 0 | 0
28 | 348 | 7844 | 0 | 0
29 | 184 | 8008 | 0 | 0
30 | 7474 | 718 | 3 | 0
31 | 6495 | 1697 | 1 | 0
Whole file | 41120 | 221040 | 7 | 0

## Round 4 · commentary verified, redirect closure active

[Pass-004 commentary](../commentary/progress.md) preserved the prior reviewed work and reconciled the seven changed regions. All 938 entries and 1,826 unit records reviewed. [Verification](../commentary/verification.json) byte-identical with refreshed reading copy. No lead IDs consumed or produced. Pass-004 unchanged. Redirect limited to closure under the user exception.

## Round 4 · redirect closed, coordinator audit pending

Pass-004 covers 262,160 bytes continuously with zero unknown. All 931 pass-003 regions remain unchanged. The seven single-byte additions are generic Manual Data under the user exception. The [r3 review](redirect/r3/review.md) still applies. Neighboring exits and copy bounds leave spare storage and uncalled RTS plausible. The assignments provide no new evidence of a separator convention, alternate exit or entry path. No new research or reachability claims. [r4](leads.json) added or updated no IDs and has no ready leads. Disk free 23G, scratch 20K.

## Round 4 · terminal handoff under the seven-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Pass-004 unchanged through commentary, redirect and acceptance. Of these bytes, 262,153 have structural evidence and seven have only user-authorized Manual Data assignments. No additional lead IDs or execution claims. The [r3 rejection review](redirect/r3/review.md) remains valid. The paired row and palette boundaries do not independently establish a separator, and the phase branch cannot select a return. No role was inferred from the exception.

[Editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for 938 regions and 1,826 unit records. Confirmed the frozen baseline, inventory, annotated source hash and refreshed reading copy. Validated the store and portable map with the configured binary. Both [checkpoint](pass-004-verification.json) and [commentary](../commentary/verification.json) passed fresh verification. Independently linked both object files and compared every byte to the unchanged input. SHA-256 142b0b88b72697fc6c78f30211b21b53d9f33e96597273bf39818f0fb253f5c1.

[Final handoff](handoff.md) · [lead history](leads.json) · [gameplay](gameplay.md) · [toolkit report](toolkit-issues.md) — no toolkit issues found. Checked the archive document contract. [Options](../archive-options.json) preserve the game profile, fallback record and 14 additional documents. Only nine superseded instruction copies are marked for omission. No archive, cleanup or publication performed.
