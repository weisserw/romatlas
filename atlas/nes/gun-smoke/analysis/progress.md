# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no baseline or prior leads. Separate worker assigned.

## Pass 001 • Gun.Smoke USA • incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The rounded percentage hides two gaps. The 16-byte header plus the following banks contain 19,399 code and 111,687 non-code bytes. All 649 annotations have structural evidence. Retained trace samples cover 3,025 distinct instruction starts spanning 6,006 bytes, including artificial states. No prior leads in leads.json. [Scenarios](scenarios.json) records inputs, gains, patches and captures. Natural title, stage 1 action and menu, then all five later areas, final boss task, stage clear, narrative and terminal branch by RAM edits. Abbreviated initialization left stale graphics in boss and ending captures. Full route, later boss phases and correctly rendered credits unverified.
| PRG 8 KiB | Code | Data incl. image/text | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 1477 | 6715 | 8192 | 0 | 99 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 1860 | 6332 | 8192 | 0 | 264 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 535 | 7657 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 561 | 7630 | 8191 | 1 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 604 | 7588 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 444 | 7747 | 8191 | 1 | 90 |
| 12 | 2399 | 5793 | 8192 | 0 | 1830 |
| 13 | 2838 | 5354 | 8192 | 0 | 207 |
| 14 | 2952 | 5240 | 8192 | 0 | 1551 |
| 15 | 5729 | 2463 | 8192 | 0 | 1965 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically. map.validate succeeded, state.json saved and ../maps/current.json exported. Frozen map ../maps/pass-001.json SHA-256 0369dd771e3383238b9ad46c414ec3fc3a8cb0b6cc21461ca1b4901344e13a9d, source ../generated/pass-001/game.asm. No editorial review yet. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next review the two isolated $60 bytes at file $0E140 (page 3 CPU $A130, slots [6,7,14,15]) and $1612F (page 5 CPU $A11F, [10,11,14,15]). Both follow sleep and unconditional loop-back, immediately before a called helper. No direct branch or local word pointer to either. Compare task epilogues across pages and possible stack transfers. They could be redundant RTS epilogues or non-code separators. Their placement alone and absence of execution did not resolve this pass. [Investigation](investigation.md) gives the structural audit and unresolved selector caveat. Preserve all prior work.

## Round 1 — commentary active

Input pass-001 verified, map SHA-256 0369dd771e3383238b9ad46c414ec3fc3a8cb0b6cc21461ca1b4901344e13a9d. Coordinator checked 649 regions and reported the rounded percentage with both unknowns. No prior commentary.

Commentary round 1 in progress. Prepared 651-region scaffold, reviewed compact instruction flows across eight pages and recorded names in analysis/{names1,groups1,ram1,tables1}. Assembly application, prose and verification in progress. New redirect question C1 in commentary/uncertainties.md concerns the stage-five entry column decoded as RTI at file $121F7.

## Round 1 — commentary handoff

Input and output map pass-001 unchanged (0369dd771e3383238b9ad46c414ec3fc3a8cb0b6cc21461ca1b4901344e13a9d). No incoming lead IDs. [Commentary](../commentary/progress.md) covers 649 classified regions plus both explained unknowns, all 651 scaffold entries reviewed. 855 unit fragments verified for contiguous physical bounds and valid source labels. [Fresh rebuild](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found. No final audit performed.

New redirect question [C1](../commentary/uncertainties.md) concerns the apparent RTI at file $121F7 indexed as entry column zero. Verify the proposed boundary correction against the six entry tables and indirect transfers. Also retain $0E140 and $1612F as unknowns and the separate stage-selector caveat. No classification edits in commentary.

## Round 1 — redirect active

Input pass-001 and verified round 1 commentary. Review C1, both unknowns and the selector caveat together. No incoming ready leads.

## Round 1 — redirect handoff

Pass-001 unchanged, map and state SHA-256 0369dd771e3383238b9ad46c414ec3fc3a8cb0b6cc21461ca1b4901344e13a9d. [Review and exact ledger](redirect/r1-boundaries/review.md), [leads](leads.json), [scenarios](scenarios.json). No incoming IDs. Added ready C1 (one code-to-data correction), R1-Final and R1-Fourth (one proposed Static RTS each). Accepted zero bytes here. Still 131086/131088 classified with 19399 code, gaps [0E140,0E141) and [1612F,16130). The principal task family and independently located exit slots add evidence beyond direct-edge absence. The final gait clone is stronger than the fourth action helper and requires separate review. Selector alternate decode confirmed without a working route. Artificial gameplay demonstrated second phase, reward, both narrative scenes, credits scrolling and terminal hold. Text and rows skipped, residual prior rows at terminal. All sampled starts inside classified code, zero aggregate drops. No toolkit issues found. No rebuilding, classification or editorial changes in redirect. Next independently review all three proposals in disassembly.

## Round 2 — disassembly active

Input pass-001. Independently review C1, R1-Final and R1-Fourth from redirect-001. Reuse prior verified gameplay and improved ending results.

## Pass 002 • structural classification complete, editorial review pending

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

651 evidence-bearing regions, 19,400 code and 111,688 non-code including the 16-byte header. [Independent check](check2.py) and [output](check2.txt) use frozen pass-001 boundaries and the original ROM. [Application](apply2.py) applies only to the old state. Verified C1 (one code-to-data correction), R1-Final and R1-Fourth (one Static RTS each). [Lead history](leads.json) and [redirect evidence](redirect/r1-boundaries/review.md). None of these three bytes has a saved fetch. Neither return is a fallthrough from the task or a proven entry.

|8 KiB PRG bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|1477|6715|8192|0|
|2|0|8192|8192|0|
|3|1860|6332|8192|0|
|4|0|8192|8192|0|
|5|535|7657|8192|0|
|6|0|8192|8192|0|
|7|562|7630|8192|0|
|8|0|8192|8192|0|
|9|603|7589|8192|0|
|10|0|8192|8192|0|
|11|445|7747|8192|0|
|12|2399|5793|8192|0|
|13|2838|5354|8192|0|
|14|2952|5240|8192|0|
|15|5729|2463|8192|0|

[Scenarios](scenarios.json) reused without new patches. The union of 29 retained trace samples covers 3,319 starts and 6,611 instruction bytes, including artificial states. All starts match classified instructions. Natural opening, action and equipment menu plus artificial later stages, final second phase, reward, both scenes, scrolling and hold cover the relevant milestones. [Playback](redirect/r1-boundaries/phase-route.txt) skips dialogue and rows and leaves stale text. More play would not discriminate the unreferenced return positions. No continuous victory or working stage selector established.

map.validate succeeded, analysis.unknown returned zero. Saved state.json, exported ../maps/current.json and verified [pass-002](pass-002-verification.json) byte-identical. [Frozen map](../maps/pass-002.json), state and export SHA-256 f1b8d5cc63c4f36e60451b8ee1183424ad84799876a04f340495f16676206a8b. [Generated assembly](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next refresh full commentary against pass-002 and perform editorial verification. Prior commentary remains unchanged.

## Round 2 — commentary active

Input pass-002, all three leads accepted. Coordinator verified the internal partition and reported the exact percentage before commentary. Preserve round 1 and reconcile the changed boundaries and selector explanation.

## Round 2 — commentary handoff

[Pass-002 commentary](../commentary/progress.md) covers 651 reviewed regions, 859 unit records and all 131088 bytes. No deferred ranges. [Round 1](round-1/commentary/) preserved before preparation. Reconciled C1, both static returns, selector overlap and assisted ending observations with the [redirect results](redirect/r1-boundaries/review.md). [Fresh verification](../commentary/verification.json) byte-identical, reading copy refreshed. No new gameplay runs. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial audit reserved for coordinator.

## Round 2 — redirect active

Pass-002 and current reviewed source. No open leads. Check remaining structural questions and disposition before final acceptance.

## Round 2 — redirect handoff

[Review](redirect/r2-review/review.md) on pass-002. 131088/131088 classified, 19400 code and 111688 non-code. No map change, no unknown ranges and no ready leads. Checked local control targets, heading bounds, arena transfer limits and bank aliases. [Artificial service route](redirect/r2-review/after.py) delayed controls until dialogue finished and confirmed both purchases and subsequent mount strength. [Scenarios](scenarios.json) updated. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Proceed to editorial audit and final verification.

## Terminal handoff — round 2, pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and editorial review complete. The [current inventory](current-audit.json) reconciles the header and sixteen PRG banks with 19,400 code and 111,688 non-code bytes. The 38 retained aggregate samples include artificial states and cover 3,469 distinct starts spanning 6,917 bytes. [Scenarios](scenarios.json) distinguish play from edited states. No continuous victory or complete credits playback claimed.

The configured release binary validated both internal state and portable map. State, current map, frozen commentary inputs and [pass-002](pass-002-verification.json) agree on SHA-256 f1b8d5cc63c4f36e60451b8ee1183424ad84799876a04f340495f16676206a8b. The [editorial review](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [rebuild](../commentary/verification.json) cover the final [source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm). No toolkit issues found. See [report](toolkit-issues.md).

[Leads](leads.json) C1, R1-Final and R1-Fourth verified. The [first review](redirect/r1-boundaries/review.md) explains each decision. The [second review](redirect/r2-review/review.md) produced no new lead. Both return slots are static inferences with no known incoming edge. [Remaining uncertainties](../commentary/uncertainties.md) include the selector route and some resource details. [Archive options](../archive-options.json) preserve both reviews, plans and the earlier handoff. Only superseded copies of phase instructions are excluded as scratch. No archive or publication performed.
