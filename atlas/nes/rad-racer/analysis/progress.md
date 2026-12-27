# Disassembly progress

[Final handoff](final.md) · Pass 003 · 131086 evidence-backed bytes and two Manual exceptions. [Prior decision](terminal.md).

## Round 1 — disassembly active

Input is the initialized workspace with no checkpoint or incoming leads. First baseline pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

| 8 KiB bank | Code | Other classified | Total classified | Unknown | Observed instruction bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 135 | 8056 | 8191 | 1 | 1 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 330 | 7862 | 8192 | 0 | 330 |
| 10 | 595 | 7597 | 8192 | 0 | 303 |
| 11 | 314 | 7878 | 8192 | 0 | 237 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 6436 | 1754 | 8190 | 2 | 3423 |
| 15 | 2208 | 5984 | 8192 | 0 | 1649 |
| Total | 10018 | 121067 | 131085 | 3 | 5943 |

All 454 map regions have evidence, with 4,075 static code bytes and 5,943 sampled instruction bytes (5,431 normal and 512 additional under RAM edits, 2,792 unique ROM starts). RAM executed at 225 distinct sampled addresses and contributes zero ROM execution coverage. Other classified includes the header, data, text, images and 512-byte upload template. Commentary review remains separate.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical to workspace SHA-256 2a871d3205d176c810d57f8b3eab65842f53f73c296c57d010fd591a3a25ab58. map.validate passed, internal store equals [current](../maps/current.json) and [checkpoint](../maps/pass-001.json), map SHA-256 ac19281277c6c4459342749a124b0b7491c9e85c642eb8821e6c27ae7d04f6c6. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) has one missing feature for uploaded code views, no blocker.

No incoming leads. [Scenarios](scenarios.json) include exact windows, resets, patches, captures and distinct-start gains. [Game notes](gameplay.md). Natural F1 race, 3D, traffic, rollover, pause and Course 5 selector. Artificial Course 8, Game Over, finish to Course 2 and ending. Course 8 added zero starts beyond earlier sample systems, ending added distinct code. Further repetitive courses unlikely to address the three isolated gaps. No natural completion inferred.

Unknown single bytes (file offsets) are $07811, $1C250 and $1C30A. Review the intro stub and adjacent returns in redirect. See [investigation](investigation.md) and [pass handoff](pass1/handoff.md).

## Round 1 — commentary active

Input pass-001, output pending. [Disassembly handoff](pass1/handoff.md) flags INTRO1 and RET1 for redirect.

Round 1 commentary finished against unchanged pass-001. All 457 entries reviewed, [reading copy](../commentary/reading-after.asm) refreshed, [verification](../commentary/verification.json) byte-identical. [Handoff](../commentary/handoff.md) carries INTRO1 and RET1 with register and branch constraints.

## Round 1 — redirect active

Input pass-001 plus current commentary. Review INTRO1 and RET1 and any other supported questions.

## Round 1 redirect • pass-001 unchanged

[Research and complement](redirect/r1-static/handoff.md), [primary checks](redirect/r1-static/check.txt), [leads](leads.json). No prior redirect. Extended edge checks with mask idioms, interrupt contract, paired exit orientations, upload, sprite and raster domains. INTRO1 ready for independent generic data review. RET1a and RET1b blocked separately. No map changes. 1 proposed byte, 0 accepted. 131085/131088 classified. File $07811, $1C250 and $1C30A unknown. Loaded map validates and matches verified pass-001. No new execution, unchanged scenarios. [Toolkit issues](toolkit-issues.md) NES-01 missing uploaded views, no blocker. Next phase disassembly.

## Round 2 — disassembly active

Input pass-001, INTRO1 ready. RET1a and RET1b retained for review.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| 8 KiB bank | Code | Other classified | Total classified | Unknown | Observed instruction bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 135 | 8057 | 8192 | 0 | 1 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 330 | 7862 | 8192 | 0 | 330 |
| 10 | 595 | 7597 | 8192 | 0 | 303 |
| 11 | 314 | 7878 | 8192 | 0 | 237 |
| 12 | 0 | 8192 | 8192 | 0 | 0 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 6436 | 1754 | 8190 | 2 | 3423 |
| 15 | 2208 | 5984 | 8192 | 0 | 1649 |
| Total | 10018 | 121068 | 131086 | 2 | 5943 |

[Handoff and lead outcomes](pass2/handoff.md) and [independent checks](pass2/check.txt). INTRO1 verified at $07811, region 455 Static Data between the observed stub and mask store, supported by matching mask constants, return tails and interrupt contract. RET1a $1C250 and RET1b $1C30A remain blocked, each one possible extra return or spacer. [Prior rejection review](redirect/r1-static/handoff.md#ret1-rejection-review) retained without replay. All 455 regions carry evidence. All earlier annotations unchanged. No new [scenarios](scenarios.json). 4,075 static code bytes and 5,943 sampled instruction bytes including 512 additional artificial, excluding RAM execution.

map.validate passed. [Checkpoint](../maps/pass-002.json), [current export](../maps/current.json) and state SHA-256 2dcff31a69606e9ad5f868ccae1d5d71e93548a2e38b1bb99d95aab4ad012226. [Generated source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to workspace ROM. [Toolkit issues](toolkit-issues.md) NES-01 missing uploaded code views, no blocker. Next phase full current-source commentary.

## Round 2 — commentary active

Input pass-002 from [handoff](pass2/handoff.md). INTRO1 accepted. Reconcile prior review.

## Round 2 — redirect active

Input pass-002, [current commentary](../commentary/handoff.md) verified with full review. Carry RET1a and RET1b forward.

## Round 2 — redirect incomplete

Pass-002 map validated unchanged. [Joint boundary and rejection review](redirect/r2-pairs/handoff.md) compares accepted isolated returns, road call sites, inter-code spacing and local page crossings. RET1a $1C250/C240 and RET1b $1C30A/C2FA in bank 14 remain ambiguous between spare returns and spacing. Neither has a discriminating local contract. [Leads](leads.json) updated with no ready proposals, 0 proposed or accepted bytes. Reused progression and verification. 131086 / 131088 classified. [Toolkit issues](toolkit-issues.md) NES-01 unchanged. Coordinator review pending.

## Round 2 — terminal incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

[Coordinator decision and verification](terminal.md) after rejection review. Pass-002 unchanged, INTRO1 verified, RET1a and RET1b unresolved. No ready leads. [Final audit](../commentary/audit.json) passed after redirect, all regions reviewed and reading copy refreshed. No archive or publication performed.

## Round 3 disassembly • pass-003 • complete under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

**Authorization.** The user explicitly authorized generic Data of unknown meaning for this batch of at most ten remaining bytes. A physical coverage scan including the header confirmed the exact pass-002 complement `[[115280,1],[115466,1]]`. Only those two one-byte ranges changed via map.annotate, both Manual with confidence 0 in fixed bank 14 [*,*,14,15].

| Lead | File inclusive | CPU | Region |
|---|---|---|---|
| RET1a | $1C250–$1C250 | $C240 | 456 |
| RET1b | $1C30A–$1C30A | $C2FA | 457 |

**Evidence.** The [prior review](terminal.md) could not distinguish a spare RTS from a spacing byte in either case. Both hypotheses remain unresolved. The exception adds two accounting assignments and no structural proof. Evidence-backed coverage remains 131086 / 131088. All 455 prior regions match pass-002 exactly, including INTRO1. No research, gameplay or new reachability claims. Sampled instruction coverage remains 5,943 bytes, including 512 from artificial scenarios.

| 8 KiB bank | Code | Other classified | Total classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 135 | 8057 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 330 | 7862 | 8192 | 0 |
| 10 | 595 | 7597 | 8192 | 0 |
| 11 | 314 | 7878 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 6436 | 1756 | 8192 | 0 |
| 15 | 2208 | 5984 | 8192 | 0 |
| Total | 10018 | 121070 | 131088 | 0 |

Internal validation, export validation and [checkpoint](../maps/pass-003.json) validation passed. State, current export and checkpoint share SHA-256 `e10760fe5a048f692ad248da3bc0344634dcf8fcd0405273d05cd7f49150ea77`. The [fresh rebuild](pass-003-verification.json) matched the unchanged input byte for byte. [Toolkit issue NES-01](toolkit-issues.md) remains unrelated to the exception. Commentary pending.

## Round 3 commentary on pass 003

[Readability complete](../commentary/handoff.md) across 457 entries and 548 unit records. Preserved [round 2](round-2/commentary/) and carried 455 unchanged regions. Reviewed both Manual generic Data exceptions with explicit spare RTS versus spacing uncertainty. No deferred ranges or new leads. Fresh [verification](../commentary/verification.json) matched all 131088 bytes and [reading copy](../commentary/reading-after.asm) refreshed. Editorial audit pending after redirect.

## Round 3 redirect on pass 003

[Closure review](redirect/r3-closure/handoff.md) confirmed contiguous coverage of 131088 bytes including two Manual assignments. Evidence-backed coverage remains 131086. RET1a and RET1b retain spare RTS versus spacing ambiguity. No added, updated or ready leads. Editorial audit pending.

## Round 3 final acceptance

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass 003 terminal handoff](final.md). Store and map validation passed. [Strict editorial audit](../commentary/audit.json) passed for 457 regions and 548 units with a fresh byte-identical rebuild and refreshed reading copy. No pending editorial work. The two Manual assignments remain separate from the 131086 structurally supported bytes. No new leads or toolkit issues. NES-01 remains nonblocking.
