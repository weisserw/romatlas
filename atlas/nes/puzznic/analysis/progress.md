# Disassembly progress

At initialization, baseline and classification had not run. See the latest handoff below.

## Pass 001 — disassembly, incomplete

ROM classification: 99.93% (65509 / 65552 bytes classified; 43 bytes unknown).

Internal [state](state.json) after map.validate, save and export. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both byte-identical to input SHA-256 98ec7f44b4ef591b90f9f8a8028210e9d083ef9095653c4ed8c22a4c2e080391. [Checkpoint map](../maps/pass-001.json), [generated source](../generated/pass-001/game.asm). 634/634 regions have evidence, 51 labels. Commentary review pending.

| Physical storage | Code | Data incl. image | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |7675|496|21|
| PRG 1 |2449|5728|15|
| PRG 2 |3504|4681|7|
| PRG 3 |2037|6155|0|
| CHR 0, 1, 2, 3 each |0|8192|0|
| Total |15665|49844|43|

Unknown physical hex inclusive 00D5-00D7, 0451, 04A2, 068E-0690, 0737-0739, 0748, 0F12-0F14, 1265-1267, 15D6-15D8, 2209-2217, 5116-511B, 54E3. See [investigation](investigation.md) for static contracts, evidence and redirect tasks. No inherited leads.

[Scenarios](scenarios.json) include both modes, movement, retry, password, final stages, ending and continue. [Sampled starts](routes1.jsonl) by row as name, actions, extra traced frames, cumulative CPU starts since restore. First five attempted presses were neutral due to using button/pressed instead of NES buttons array. Corrected effective inputs in scenarios. Initial abandoned 120-frame full trace timed out, fresh session used one-frame samples. Trace detail rolled over (256), no aggregate drops. 1303 controller-only starts (2673 bytes), 1498 starts in sequences containing edits (3038 bytes including any preceding clean samples), union 1675 starts (3402 bytes). Observed provenance restricted to sampled instruction spans. Further play yielded little structural gain. See [gameplay](gameplay.md). Next phase full commentary then redirect.

[Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary in progress

Initialized workspace → baseline → pass-001. Disassembly consumed and produced no lead IDs. Commentary input is pass-001, all classified ranges pending.

## Round 1 — commentary handoff

Input and output structural checkpoint pass-001 unchanged, no lead IDs consumed or assigned. [Commentary progress](../commentary/progress.md) records complete current-source review, fresh byte-identical verification and refreshed [reading copy](../commentary/reading-after.asm). [Redirect questions](../commentary/uncertainties.md) include the one-byte ContinueClock source and password menu shortcuts. Classification remains 99.93% with 43 unknown bytes. No toolkit issues found. Final editorial audit reserved.

## Round 1 redirect handoff

Pass-001 structural state and commentary unchanged. ROM classification: 99.93% (65509 / 65552 bytes classified; 43 bytes unknown). Same exact bank counts and complement in [ledger](redirect/r1-contracts/ledger). No inherited leads, added R1-tile, R1-tails, R1-calls, R1-grid, R1-title and R1-returns in [leads](leads.json). Proposed for independent review 1 data + 42 possible detached code bytes, accepted 0 in redirect. Review weak returns, flag load, and grid fragments separately. No claim of caller, combined helper or execution. [Findings](redirect/r1-contracts/findings.md) give contracts, counterexamples, complete methods, limits and routes. Both password browsers visited without edits. Artificial tests confirmed Puzznic ending and 16-5 decoder overrun. [Scenarios](scenarios.json) updated. No further productive avenue identified before independent review. Prior byte-identical verification stands, no map or source edits. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — pass-002 disassembly

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Pass-001 → pass-002. Verified [leads](leads.json) R1-tile (1 data), R1-tails (15 code), R1-calls (6), R1-grid (15), R1-title (3), R1-returns (3). All Static. [Investigation](investigation.md) and [comparison](check2.log) explain discrete instructions, unresolved entry, weaker terminal returns and rejected combined grid contract. Reused [scenarios](scenarios.json), including both endings and password browsers. No additional runtime sampling. Observed map coverage remains 3402 bytes.

|Physical|Code|Data including image|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|7695|497|0|
|PRG 1|2464|5728|0|
|PRG 2|3511|4681|0|
|PRG 3|2037|6155|0|
|CHR 0–3 each|0|8192|0|
|Total|15707|49845|0|

[Internal state](state.json) validated, saved and exported. 651/651 regions with evidence, 52 labels. [Checkpoint](../maps/pass-002.json) and [source](../generated/pass-002/game.asm) passed [byte-identical verification](pass-002-verification.json), input SHA-256 98ec7f44b4ef591b90f9f8a8028210e9d083ef9095653c4ed8c22a4c2e080391. Structural coverage complete. Full current commentary refresh and final editorial audit pending. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary handoff

Pass-002 → pass-002 unchanged. All six R1 leads incorporated through the verified map. No new lead IDs. [Previous commentary](round-1/commentary/) preserved before refresh. [Current review](../commentary/progress.md) covers 651 entries and 357 named units with no deferred ranges. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Detached instruction reachability and some data meanings remain [uncertain](../commentary/uncertainties.md). Ready for redirect. Editorial audit pending. [Report](toolkit-issues.md) — no toolkit issues found.

## Redirect 002

Pass-002 unchanged. [Boundary review](redirect/r2-boundaries/findings.md) checked indexed readers, split operands and audio/flash grammar. [Ledger](redirect/r2-boundaries/result) confirms 0 unknown, 0 proposed and 0 newly accepted. No new or updated leads. Reused progression through both endings. Detached entry remains unresolved. Continue to final editorial audit and verification. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 terminal handoff — whole-ROM structural classification and editorial acceptance complete

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Pass-002 unchanged through redirect and final acceptance. The coordinator confirmed contiguous, non-overlapping evidence for 15,707 code bytes and 49,845 data bytes including CHR. The configured binary validated the store and portable map. Both match the frozen commentary inputs and [checkpoint](../maps/pass-002.json). All six [leads](leads.json) verified, none pending. Observed map coverage is 3,402 bytes. Detached entries and some data uses remain [uncertain](../commentary/uncertainties.md), particularly the three isolated returns. See [scenarios](scenarios.json) for artificial progression versus controller input.

The [editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for all 651 regions and 683 records across 357 named units. The [reading copy](../commentary/reading-after.asm) matches current source. Both rebuilt images matched the input SHA-256. [Archive options](../archive-options.json) retain both redirect plans and findings and the older commentary handoff and questions. Only the three duplicate round 1 instructions are omitted from the additional documents. No archive, cleanup or publication performed. Disk check showed 21 GiB available and 12 MiB scratch. [No toolkit issues found](toolkit-issues.md).
