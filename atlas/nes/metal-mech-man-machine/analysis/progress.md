# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no input checkpoint or leads. Baseline pending.

## Round 1 — disassembly pass 001b, incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

The rounded figure conceals seven single-byte gaps. 27,807 bytes of code and 234,346 bytes of non-code (header, mixed PRG data, padding and CHR). All 1,206 regions carry structural evidence, 115 have labels. Full source commentary and editorial review remain outstanding. No leads supplied. See [investigation](investigation.md), [gameplay](gameplay.md) and [replay checklist](scenarios.json).

| Physical PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 604 | 7588 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 1210 | 6980 | 8190 | 2 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 1087 | 7105 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 51 | 8141 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 75 | 8117 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 2167 | 6025 | 8192 | 0 |
| 12 | 8191 | 0 | 8191 | 1 |
| 13 | 4934 | 3256 | 8190 | 2 |
| 14 | 5735 | 2455 | 8190 | 2 |
| 15 | 3753 | 4439 | 8192 | 0 |
| Header | 0 | 16 | 16 | 0 |
| CHR banks 0–15, each | 0 | 8192 | 8192 | 0 |

Remaining file offsets in hex are 7C87, 7E7C, 19E66, 1B0C8, 1B0E1, 1C84E and 1CA2E. Five isolated $60 bytes and two $38 bytes lack settled code versus filler evidence. Redirect should compare the paired audio engines and carry-return paths described in the ledger. No other gaps.

[Fetch counts](pass1/stats.py) across retained samples are 5,579 unique physical instruction starts spanning 11,660 bytes. Unedited runs account for 4,198 starts and 8,743 bytes. Edited runs add 1,381 starts and 2,917 bytes beyond that set. The map marks 11,391 bytes Observed. Additional late cockpit and final-area samples overlap Static classifications. Per-sample effective slots, gains, frames, RAM, patches and trace summaries are linked in scenarios. Capacity zero deliberately drops detail, no aggregate overflows or sample budget stops. Level 1 and cockpit credits through ordinary play, stages 2–6, game over and victory via edits. Distinct boss not confirmed.

The [baseline](baseline-verification.json), [first checkpoint](pass-001-verification.json) and corrected [pass-001b](pass-001b-verification.json) all rebuilt byte-identically. The correction refined a tile terminator and uniform tail provenance without changing totals. map.validate succeeded, [state](state.json) and [current map](../maps/current.json) saved, [checkpoint map](../maps/pass-001b.json) SHA-256 bf8b8563bf7525df030d336ab3a52a89a01155792cac63482cb55a1826e3a8cc, [assembly](../generated/pass-001b/game.asm). ROM SHA-256 9db15452c34c20267dc1b74e5c37fa22868922f92dc7886e28da278ec373bf8e unchanged.

[Toolkit issues](toolkit-issues.md) has one confirmed NES input protocol/documentation bug, no blockers. Use full buttons arrays. Next phase can use the saved files directly. Scratch 4 KiB, approximately 24 GiB free at handoff.

## Round 1 — commentary active

Input pass-001b verified, no lead IDs consumed or produced by disassembly. Seven unresolved singletons.

## Round 1 — commentary handoff, pass 001b

Current-source readability complete across all classified ranges. [Review and verification details](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [byte-identical rebuild](../commentary/verification.json), [seven redirect questions by physical range](../commentary/uncertainties.md). The 1,213 reviewed entries include 567 distinct named units and seven explained unknown bytes. Classification remains incomplete at file offsets $7C87, $7E7C, $19E66, $1B0C8, $1B0E1, $1C84E and $1CA2E. Map, state and prior execution counts unchanged. No new structural lead IDs or experiments. Final editorial audit pending. [Toolkit report](toolkit-issues.md) remains one confirmed protocol bug, no blocker. Scratch 4 KiB and about 24 GiB free.

## Round 1 — redirect active

Input pass-001b, commentary verified against input and frozen state. No prior lead IDs.

## Round 1 — redirect handoff, pass-001b

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

Rounded only. [R1-STOP](leads.json) ready for independent disassembly review at $1B0C8 and $1B0E1, two proposed static SEC bytes, zero accepted during redirect. [Review](redirect/r1-contracts/review.md) and [ledger](redirect/r1-contracts/audit.txt) identify all seven one-byte gaps with effective slots and both neighbors. R1-DIR $7C87/$1C84E, R1-TICK $7E7C/$1CA2E and R1-IMPACT $19E66 lack a discriminator between redundant returns and data. $19E66 follows the third landing impact, before the fall setup. Preserve this correction on the next commentary pass.

[Final chamber trials](scenarios.json) reached the dedicated type $2C actor and distinguished the six-hit branch via edits. Total sampled coverage now 6,380 starts / 13,314 bytes, 801 starts / 1,654 bytes added in artificial runs. Unedited coverage unchanged at 4,198 / 8,743. All new starts matched existing instructions. State, maps, source, prior verification and per-bank counts unchanged. [Toolkit issues](toolkit-issues.md) still one confirmed protocol bug, no blockers. Scratch 4 KiB and approximately 24 GiB free.

## Round 2 — disassembly active

Input pass-001b, R1-STOP ready for independent review. Preserve prior commentary.

## Round 2 — disassembly pass 002, incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

27,809 code and 234,346 non-code bytes. All 1,208 regions have evidence, 117 labels. [Per-bank totals](pass2/validation.txt) follow the pass 001b table above with only PRG 13 changed to 4,936 code, 3,256 non-code, 8,192 classified and zero unknown. Rows 16–31 denote CHR 0–15, plus a 16-byte non-code header.

[R1-STOP verified](investigation.md#pass-002--independent-review-of-r1-stop) at $1B0C8 and $1B0E1, both Static SEC. [Control comparison](pass2/results.txt) and four caller checks support the structure. Known branches skip these bytes. No new reachability claim. [Leads](leads.json) R1-DIR $7C87/$1C84E, R1-TICK $7E7C/$1CA2E and R1-IMPACT $19E66 remain blocked, each $60 could be a redundant return or data. Preserve the correction that $19E66 precedes BeginMechFall. [Prior review](redirect/r1-contracts/review.md) still applies. Reused [scenarios](scenarios.json) covering all six stages, credits, loss, ending and chamber actor. No new execution. 6,380 sampled starts spanning 13,314 bytes, including 4,198 starts spanning 8,743 bytes unedited. Map Observed remains 11,391 bytes.

map.validate succeeded. [Saved state](state.json), [current map](../maps/current.json) and [pass-002](../maps/pass-002.json) SHA-256 145f799a3cfc721cf6724f6fff802b1135be27c2e027d0639545ce410abc9211. [Generated assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). Input unchanged. Refresh commentary against pass-002, then redirect. [Toolkit report](toolkit-issues.md) retains one confirmed controller protocol bug, no blockers. Scratch 4 KiB and 24 GiB free.

## Round 2 — commentary active

Input pass-002, R1-STOP accepted. Preserve round 1 and correct R1-IMPACT note and chamber observations.

## Round 2 — commentary handoff, pass 002

[Complete current-source review](../commentary/progress.md), [byte-identical verification](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm). [Round 1 preserved](round-1/commentary/). All 1,213 entries reviewed, 569 distinct named units cover 262,155 classified bytes. Updated R1-STOP, corrected the landing boundary and integrated chamber evidence. [Remaining gaps](../commentary/uncertainties.md) for redirect are R1-DIR $7C87/$1C84E, R1-TICK $7E7C/$1CA2E and R1-IMPACT $19E66. No new leads, execution or map changes. Final audit pending. [Toolkit report](toolkit-issues.md) has one confirmed controller protocol bug, no blocker. Scratch 4 KiB and 24 GiB free.

## Round 2 — redirect active

Input pass-002, commentary and frozen state verified. Assess joint evidence across R1-DIR, R1-TICK and R1-IMPACT.

## Round 2 — redirect handoff, pass 002, incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Rounded only. [Joint review](redirect/r2-joint/review.md), [ledger and controls](redirect/r2-joint/results.txt) and [lead history](leads.json). R1-DIR $7C87/$1C84E, R1-TICK $7E7C/$1CA2E and R1-IMPACT $19E66 remain blocked. The return pattern is stronger than an isolated opcode. Every comparable anchored post-JMP return has a separate exit path. A retained inert $60 and redundant RTS remain indistinguishable. No ready IDs, zero proposed or accepted bytes. No supported revised test remains.

[Pass 002](pass-002-verification.json), [per-bank and annotation totals](pass2/validation.txt), [commentary](../commentary/progress.md) and [scenarios](scenarios.json) unchanged. 27,809 code, 234,346 non-code, 1,208 annotated regions. No new execution. Sampled 6,380 starts spanning 13,314 bytes including 4,198 starts spanning 8,743 unedited. Map Observed 11,391 bytes. Final editorial audit pending. [Toolkit issues](toolkit-issues.md) retains one confirmed controller protocol bug, no blocker. Scratch 4 KiB and 24 GiB free.

## Coordinator rejection review and final editorial acceptance in progress

Reviewed pass-002 [masked controls](redirect/r2-joint/results.txt), [joint reasoning](redirect/r2-joint/review.md), [prior local references and tail transfers](redirect/r1-contracts/audit.txt), [lift exits](pass2/results.txt) and corresponding source boundaries. The 27 controls independently need a one-byte exit. That requirement disappears for the four post-JMP gaps, and the inline return already joins both carry paths before the fifth gap. The matching audio pairs share layout, while the separate landing sequence ends with the caller's restore. Spacing evidence weighs against alignment but cannot distinguish retained inert bytes from redundant return instructions. Unlike the lift setters, no complementary result operation is missing. The absence of singleton data is selection-biased. No unsupported reachability prerequisite, broader negative inference or discriminating new test found. Accept structural exhaustion with five unknown bytes. No ready leads. Final commentary acceptance follows at unchanged pass-002.

## Terminal handoff — round 2, pass-002, structurally incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

The percentage rounds up. The five unresolved file offsets are $7C87, $7E7C, $19E66, $1C84E and $1CA2E. See [coordinator review above](#coordinator-rejection-review-and-final-editorial-acceptance-in-progress), [joint rejection review](redirect/r2-joint/review.md) and [lead history](leads.json). No ready leads. [Scenarios](scenarios.json) distinguish artificial late progression from ordinary input. A natural chamber defeat remains unverified.

[Checkpoint](../maps/pass-002.json) and [verification](pass-002-verification.json) remain current. Configured store and map validators both returned ok. [Editorial acceptance](../commentary/editorial-audit.md) passed with [audit](../commentary/audit.json), [fresh byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). All 1,213 entries reviewed, 569 distinct named units. Final source hash 1bb9030393787769f40da201d149693d91378e56f0fb69b26cfd41fe09538df8. One nonblocking [controller protocol bug](toolkit-issues.md). [Archive options](../archive-options.json) preserve both redirect plans and findings and prior commentary handoffs. Only copied round 1 instruction templates are marked for omission. No archive, publication or cleanup performed. Scratch 4 KiB, 24 GiB free.

## Round 3 — disassembly handoff, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This count includes five user-authorized Manual Data bytes of unknown meaning. [Independent check and per-bank totals](pass3/validation.txt) confirm the prior complement was exactly five singletons within the ten-byte limit. Every PRG and CHR bank now has 8,192 classified and zero unknown, plus 16 classified header bytes. 27,809 code and 234,351 non-code bytes, 1,213 regions and 117 labels. [R1-DIR, R1-TICK and R1-IMPACT](investigation.md#pass-003--user-authorized-batch-exception) remain structurally unresolved between redundant RTS and inert $60. No new research or execution. Observed remains 11,391 bytes.

Map validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) share SHA-256 52bf431be7e92343211bb954e1ba52ecc08ec4f15d79da23fc7e87c1586b7752. [Generated source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Refresh commentary against pass-003. [Toolkit issues](toolkit-issues.md) retains one nonblocking controller protocol bug.

## Round 3 — commentary handoff, pass 003

[Full review](../commentary/progress.md) covers all 262,160 bytes in 1,213 entries and 574 distinct named units. [Round 2 preserved](round-2/commentary/). Five [Manual Data](manual-fallback.md) bytes have location-based names and [unresolved meanings](../commentary/uncertainties.md). No new evidence, execution, classification changes or deferred readability work. [Byte-identical verification](../commentary/verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial review and audit pending.

## Round 3 — final coordinator handoff, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized the batch-only fallback for at most ten residual bytes. Pass-002, the saved state and the pre-edit export agreed on exactly five one-byte file ranges, $7C87 (31879), $7E7C (32380), $19E66 (106086), $1C84E (116814) and $1CA2E (117294). Each $60 could be a redundant RTS or an inert retained byte. We used map.annotate to assign generic Data with Manual provenance and confidence 0 solely by that instruction. The [retained conclusions](manual-fallback.md) give bank contexts and the prior ambiguity. The 262,155 evidence-backed bytes comprise 27,809 code and 234,346 non-code bytes. The five manual bytes have unknown meaning. R1-DIR, R1-TICK and R1-IMPACT gained no new evidence or ready leads. The [joint rejection review](redirect/r2-joint/review.md) stands. No further redirect research was requested for these bytes.

The configured store and map validators passed. The [checkpoint](../maps/pass-003.json) and [generated rebuild](pass-003-verification.json) match the saved map and input respectively. [Final editorial review](../commentary/editorial-audit.md), [strict audit](../commentary/audit.json) and [fresh byte-identical verification](../commentary/verification.json) passed. The [independent checks](editor/check_pass3.py) confirmed all 1,213 entries, 1,402 references to 574 distinct units, complete physical coverage, current [reading copy](../commentary/reading-after.asm) and source SHA-256 fb469b716bc102dbd369c6110033dbe971fb72e9d81138705785eced2e52351c. No pending editorial ranges. [Scenarios](scenarios.json) retain the limits on natural progression. [NES-01](toolkit-issues.md) remains the sole confirmed toolkit bug, with a workaround and no blocker.

[Archive options](../archive-options.json) account for all 26 Markdown files under analysis and commentary using the toolkit selection contract. Ten additional records are selected, including the fallback and both prior commentary handoffs. Six copied instruction templates are omitted. The [US cartridge catalog](https://nescartdb.com/profile/view/752/metal-mech-man-machine) and [NES Directory](https://nesdir.github.io/05378607_USA.html) corroborate the title and 1991 US release in [gameplay research](gameplay.md). Scratch 4 KiB, free space 24 GiB. No archive, deletion, toolkit edit or publication performed.
