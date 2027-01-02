# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (393219 / 393232 bytes classified; 13 bytes unknown).

Internal state counts include 55785 code and 337434 non-code (including the header and CHR). All 1292 regions have evidence, 91 labels. Editorial review pending. Execution sampled 6336 unique PRG instruction starts out of 25704 classified, including 5063 ordinary (10829 bytes) and 1273 additional artificial-only (2711 bytes). Remaining 42245 code bytes Static. No incoming leads in leads.json.

| Physical PRG 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
|0|0|8192|0|
|1|3069|5123|0|
|2|0|8192|0|
|3|700|7492|0|
|4|0|8192|0|
|5|4456|3736|0|
|6|6497|1691|4|
|7|3729|4463|0|
|8|2445|5747|0|
|9|665|7527|0|
|10|7292|898|2|
|11|5746|2445|1|
|12|6704|1485|3|
|13|2219|5972|1|
|14|4663|3529|0|
|15|7600|590|2|
|Header|0|16|0|
|CHR 0–31 each (8 KiB)|0|8192|0|

[Contracts and data review](d1/evidence.md) • [Scenarios](scenarios.json) • [Game](gameplay.md) • [Traces and inputs](d1/routes.jsonl). Title, preseason action, scoring, team/player records and automatic regular season confirmed. RAM shortcuts independently demonstrated overtime, final stats, playoffs and championship scroll. No natural late-season claim. Static discoveries exhausted straightforward dispatch closure. Later action sampled more already-classified paths.

[Baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both byte-identical. Internal map.validate and portable validation passed. [Map](../maps/pass-001.json) SHA-256 64bf4b1b40d5a2069929632b374207bf31edf2b81c60d357269b04f71f349212. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next phase should review the current source. Redirect should check alternate entry and indexed extents in these physical gaps, with pair conventions in evidence.md. At D879–D87A pair 3 CPU 9869, B1 86 could load (86),Y before the ASL table path at 986B. Check callers and uses of 86, plus alternate pointer interpretation. Remaining bytes all 60. C0F4 follows menu tiles, C441 follows a JMP, 149D0 follows a JMP, 15F20 precedes the 9F11 indexed constants, 16236 precedes A227 dispatch, 187BC–187BD follow paired actor constants, 1928F and 1A119 follow tail calls, 1E177 precedes E168 constants, 1ED8F follows the banked JMP at ED7C. Check indexing and independent return contracts or repeated compiler patterns across equivalent JMP exits. An isolated RTS encoding or absence of an edge alone does not distinguish code from data. No promising direct button route to these individual bytes. This is an easy-gain handoff, not terminal exhaustion.

## Round 1 redirect • pass-001

[Exact ledger and comparative review](redirect/r1/review.md) covers all 11 intervals and 13 unknown bytes. R1-S identifies the regular schedule lookup and corrects data attribution. R1-T isolates the six post-absolute-JMP candidates for independent review. Five bytes remain open outside proposals. [Ending extension](redirect/r1/end.py) reached staff credits and returned to the menu.

## Round 2 disassembly • pass-001 → pass-002 • incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

55794 code, 337434 non-code. All 1311 regions evidenced, 93 labels. [R1-S and R1-T](leads.json) verified, no new IDs. [Review and evidence](d2/review.md) covers the regular-side prefix D879–D87A, corrected schedule attribution F53F–FE96, six inferred detached returns and an additional indirect dispatch peer at 16236. Nine new Static bytes, no new reachable-path claim.

| Physical PRG 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
|0|0|8192|0|
|1|3069|5123|0|
|2|0|8192|0|
|3|700|7492|0|
|4|0|8192|0|
|5|4456|3736|0|
|6|6500|1691|1|
|7|3729|4463|0|
|8|2445|5747|0|
|9|665|7527|0|
|10|7294|898|0|
|11|5747|2445|0|
|12|6705|1485|2|
|13|2220|5972|0|
|14|4663|3529|0|
|15|7601|590|1|
|Header|0|16|0|
|CHR 0–31 each (8 KiB)|0|8192|0|

[Scenarios](scenarios.json) reused through staff roll and menu return. [Trace check](d2/check.txt) adds 54 artificial-only starts (110 bytes). Sampled 6390 of 25712 starts, 5063 ordinary (10829 bytes) and 1327 additional artificial-only (2821 bytes). 42144 Static code bytes. No further productive gameplay route identified.

Internal and portable map validation passed. [Map](../maps/pass-002.json) matches state and current, SHA-256 b871acd4e78ca1610d0701da4664d9e43147e0d0ebb4583faefb6eae6cb45bed. [Source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Commentary unchanged pending migration, including the [redirect corrections](redirect/r1/review.md) on prompt width, page XOR and zero-width sends. Recheck source after observed region splits. Open C0F4, 187BC–187BD and 1E177 still ambiguous between return bytes and adjacent data or padding. Redirect should weigh the newly accepted post-jump evidence against these different boundaries. Editorial acceptance pending.

## Round 2 redirect conclusion

The [boundary tests and rejection review](redirect/r2/review.md) on pass-002 left C0F4, 187BC–187BD and 1E177 unknown. [Coordinator review](progress.md) accepted the limited scope of the counterexamples. R1-S and R1-T remain verified in [lead history](leads.json). The current [commentary](../commentary/progress.md) supersedes the pending migration above.

## Round 3 disassembly · pass-002 → pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data of unknown meaning for the four bytes at $C0F4, $187BC–$187BD and $1E177. Internal and portable complements both matched [[49396,1],[100284,2],[123255,1]] before editing. [Manual annotations and prior review](d3/review.md) preserve the ambiguity between returns, data and padding after the prompt, after the actor planes and before the camera constants. The map counts 55,794 code and 337,438 non-code. Evidence supports 393,228 bytes. Four Manual bytes have zero confidence and count only under this exception. All 1,311 prior regions remain unchanged, with three fallback records added.

| 8 KiB PRG bank | Code | Evidence-backed non-code | Manual Data | Unknown |
|---|---:|---:|---:|---:|
|0|0|8192|0|0|
|1|3069|5123|0|0|
|2|0|8192|0|0|
|3|700|7492|0|0|
|4|0|8192|0|0|
|5|4456|3736|0|0|
|6|6500|1691|1|0|
|7|3729|4463|0|0|
|8|2445|5747|0|0|
|9|665|7527|0|0|
|10|7294|898|0|0|
|11|5747|2445|0|0|
|12|6705|1485|2|0|
|13|2220|5972|0|0|
|14|4663|3529|0|0|
|15|7601|590|1|0|
|Header|0|16|0|0|
|CHR 0–31 each|0|8192|0|0|

[Leads](leads.json) R1-S and R1-T remain verified, none ready. No new scenarios or redirect work. [Execution sample](d2/check.txt) remains 6,390 of 25,712 starts including 1,327 artificial-only. Internal and portable validation passed. State and current match [pass-003](../maps/pass-003.json), SHA-256 baf868b7416b20e8c335029d4f2a370c85e4202fcc578a1897e79c7560891b38. [Generated source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Current-source editorial review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · Retained redirect conclusion

[Pass-003](../maps/pass-003.json) has an empty unknown complement and [no ready leads](leads.json). The user expressly authorized [Manual generic Data of unknown meaning](d3/review.md) with zero confidence at decimal physical offset and length pairs `[[49396,1],[100284,2],[123255,1]]`, including the header in the offsets. This accounts for four of 393,232 bytes. Evidence supports the other 393,228.

The [round 2 rejection review](redirect/r2/review.md) and [comparisons](redirect/r2/results.txt) still apply. Ten prompt writes end before 49396. The two-index actor planes end before 100284–100285. The column upload returns before 123255 and the camera loads start after it. Those boundaries leave each $60 ambiguous between RTS, separate data and padding, including mixed roles for the pair. No reachability inference or new experiment. See the [terminal handoff](progress.md).
