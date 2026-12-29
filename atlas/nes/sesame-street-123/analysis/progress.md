# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace, no checkpoint or incoming leads. Verification and outcome pending.

### Round 1 result, disassembly incomplete

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

Internal state counts 24209 Code, 7893 Data, 678 Text and 32768 Image (41339 combined non-code). Observed 5801 bytes and Static 59747. Later reward samples also reached static paths. No raw export gaps counted. No incoming leads. [Investigation](investigation.md) records contracts and physical intervals, [scenarios](scenarios.json) lists paths, RAM edits and gains with linked frame and instruction evidence in ../traces/r1. [Gameplay](gameplay.md) records sources and version.

| Physical bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |4698|3494|0|
| PRG 1 |8091|101|0|
| PRG 2 |6022|2170|0|
| PRG 3 |5398|2790|4|
| CHR 0 |0|8192|0|
| CHR 1 |0|8192|0|
| CHR 2 |0|8192|0|
| CHR 3 |0|8192|0|

Confirmed two menus, Ernie instructions and matching, Astro counting, first and final activities, additional countdown input, menu return, assisted completion flight and subsequent return to Astro menu. Last two Astro menu attempts during reward were still mid-flight, then afterReward reached the delay loop and resumeAstro confirmed the menu. Frame windows with zero detail retention deliberately drop event detail, zero aggregate drops. A 100-frame trace pilot timed out in 30s after 65 frames, discarded and restarted cold with bounded sampling. match.png pilot repeated as match2 with RAM storage separated. No claims of natural completion. Ordinary play gains diminished, no connection to sole remaining gap established.

Baseline verified. map.validate succeeded, map.save and map.export completed. Both [pass-001](pass-001-verification.json) and [pass-001b](pass-001b-verification.json) verified byte-identical to SHA256 5d2c0a69e65f1e9c6984025407f5a7198cbf5e1774d2f3a87883327520a91793. Current map SHA256 dd981ef3b1ecaed9c7bd6178457ceb87981cabb722b0f074f3a2e17fa3e95ee0. See generated/pass-001b/game.asm. Next commentary, then redirect on $FE6E to $FE71 (file $7E7E–7E81 inclusive). [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blocker. Editorial review outstanding.

## Round 1 · commentary active

Input pass-001b, verified. No lead IDs produced by disassembly. Remaining question is the four-byte gap above.

### Round 1 commentary result

Current-source readability complete on pass-001b. [Handoff](../commentary/progress.md), [inventory](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/verification.json). No changes to ROM, map or internal state. Classification still 65,548 of 65,552. Review covers all 344 records including the four-byte unknown. Final editorial audit pending. [Redirect questions](../commentary/uncertainties.md) cover the skipped title bytes, the $D89F callback and CHR list, grid and screen-copy roles with [validated ranges](chr1.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · redirect active

Input pass-001b. Coordinator confirmed current frozen files, reviewed inventory, naming check, source verification digest and refreshed reading copy. No incoming lead IDs. Investigate all three commentary questions.

### Round 1 redirect result · pass-001b

[Investigation and competing interpretations](redirect/r1-title/report.md), [audit](redirect/r1-title/audit.txt), [normal matching replay](redirect/r1-title/hook.json), [scenarios](scenarios.json), [ready batch](leads.json). Combined title slot and selector contracts support independent review of R1-title as four skipped Static Code bytes. R1-hook resolves two bytes of prior Data via observed $D89F fetch. R1-mixed gives 4,015 distinct CHR data bytes and 666 PRG data bytes more specific roles. No acceptance in redirect. Classification unchanged at 65,548/65,552. Only unknown file [7E7E,7E82), bank 3 CPU [FE6E,FE72). Frozen verified pass-001b retained. Next disassembly reviews all three together. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · disassembly active

Input pass-001b and R1-title, R1-hook, R1-mixed from redirect/r1-title. Review independently and preserve prior commentary.

### Round 2 disassembly result · pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

All 387 internal regions have evidence and cover the file contiguously. 24,215 Code and 41,337 non-code (11,907 Data, 678 Text, 28,752 Image). 6,050 Observed bytes from 2,956 saved ROM instruction roots including assisted play. 59,502 Static. No new replay. Reused [scenario ledger](scenarios.json) covering both games, final activities, reward and return.

| Physical bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |4698|3494|0|
| PRG 1 |8091|101|0|
| PRG 2 |6024|2168|0|
| PRG 3 |5402|2790|0|
| CHR 0 |0|8192|0|
| CHR 1 |0|8192|0|
| CHR 2 |0|8192|0|
| CHR 3 |0|8192|0|

[Independent review and handoff](pass-002-review.md) · [lead history](leads.json). Verified R1-title as a skipped Static selector test at $FE6E with no entry claim, R1-hook as observed $D89F initialization, R1-mixed as pose, figure and screen data. Corrected the neighboring palette and menu source interpretation. map.validate, save and export passed. [pass-002 verification](pass-002-verification.json) confirms [generated source](../generated/pass-002/game.asm) byte-identical, ROM SHA256 5d2c0a69e65f1e9c6984025407f5a7198cbf5e1774d2f3a87883327520a91793, [map](../maps/pass-002.json) and state SHA256 a4ad47b0c4d1568e546aef8e786351bf45d79e19741eb68ef1e4f74968b46db6. Structural classification complete. Full current-source commentary and final editorial verification remain pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active

Input verified pass-002. All three R1 leads accepted. Coordinator checked map hash and full unique coverage. Carry forward pass-001b review by physical scope.

### Round 2 commentary result · pass-002

[Handoff](../commentary/progress.md) · [prior round retained](round-1/commentary/) · [source](../commentary/source/game.asm) · [inventory](../commentary/review.json) · [verification](../commentary/verification.json) · [reading copy](../commentary/reading-after.asm). All 387 regions reviewed, 680 logical units across 811 fragments. Current-source readability complete. Integrated R1-title, R1-hook and R1-mixed, corrected the indexed menu source and separated all sixteen sprite records. [Remaining meanings and selector bounds](../commentary/uncertainties.md) include a possible out-of-range progressive selection without evidence of natural occurrence. Classification unchanged at 65,552 of 65,552, zero unknown. No new runtime coverage. Verified byte-identical SHA256 5d2c0a69e65f1e9c6984025407f5a7198cbf5e1774d2f3a87883327520a91793. Next redirect, then final editorial acceptance. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · redirect active

Input pass-002. Verified frozen files, 387 reviewed regions, 811 reviewed unit fragments, naming and reading copy. R1 leads verified. Investigate selector boundary and remaining current-source questions.

### Round 2 redirect result · pass-002

[Report and rejection review](redirect/r2-selector/report.md) · [static results](redirect/r2-selector/check.txt) · [lead ledger](leads.json). All 65,552 bytes covered, zero unknown, no proposed or accepted changes. Selectors 36–63 alias the final list. Selector 64 would enter grid data. No natural reachability claim. Position generators agree with lane domains but caller unresolved. No new leads or runtime coverage. Proceed to final editorial audit and verification. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · final editorial acceptance active

Input pass-002, no new leads. Coordinator compared selector report and results with LocateComposite and ReadComposite. Keep current map, qualify selector behavior, verify final source.

### Round 2 · pass-002 final editorial handoff

[Editorial acceptance](../commentary/progress.md) complete. [Audit](../commentary/audit.json) passed for 387 regions and 811 reviewed fragments. Fresh rebuild byte-identical and reading copy verified. Integrated selector and lane findings with [remaining uncertainties](../commentary/uncertainties.md). No deferred ranges, classification changes, new execution claims or toolkit issues.

## Terminal handoff · round 2 · pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance passed. The coordinator checked contiguous physical coverage, evidence and provenance on 387 regions, both map validations, matching frozen files, [checkpoint verification](pass-002-verification.json), [final audit](../commentary/audit.json), source digest and expanded reading copy. Of 24,215 code bytes, 6,050 were observed in saved normal and assisted samples. The skipped title test remains Static with no known entry. The other 41,337 bytes have non-code roles. [All three R1 leads](leads.json) were verified in [round 2](pass-002-review.md). [Final redirect](redirect/r2-selector/report.md) produced no new leads. Natural selection of 64 and other [semantic questions](../commentary/uncertainties.md) remain open.

[Editorial handoff](../commentary/progress.md) · [source](../commentary/source/game.asm) · [reading copy](../commentary/reading-after.asm) · [map](../maps/current.json) · [toolkit report](toolkit-issues.md). No toolkit issues found. [Archive options](../archive-options.json) account for all 19 Markdown files under the selection contract, retaining seven additional records and omitting only three duplicate round-one instruction files. Game metadata follows the [US manual and cartridge checks](gameplay.md). No archive, cleanup or publication performed.
