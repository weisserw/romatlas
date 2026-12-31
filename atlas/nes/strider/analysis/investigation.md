# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001 incomplete

ROM classification: 99.98% (262119 / 262160 bytes classified; 41 bytes unknown).

|8 KiB PRG|Code|Data incl. text|Classified|Unknown|Sampled opcode starts|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|2388|5804|8192|0|928|
|1|7|8185|8192|0|3|
|2|7655|514|8169|23|1396|
|3|6312|1875|8187|5|519|
|4|0|8192|8192|0|0|
|5|7|8185|8192|0|0|
|6|0|8192|8192|0|0|
|7|7016|1176|8192|0|0|
|8|0|8192|8192|0|0|
|9|7|8185|8192|0|0|
|10|0|8192|8192|0|0|
|11|7|8185|8192|0|0|
|12|0|8192|8192|0|0|
|13|7|8185|8192|0|0|
|14|1763|6428|8191|1|73|
|15|7|8185|8192|0|0|
|16|0|8192|8192|0|0|
|17|7|8185|8192|0|0|
|18|0|8192|8192|0|0|
|19|7|8185|8192|0|0|
|20|0|8192|8192|0|0|
|21|7|8185|8192|0|0|
|22|0|8192|8192|0|0|
|23|7|8185|8192|0|0|
|24|0|8192|8192|0|0|
|25|7|8185|8192|0|0|
|26|0|8192|8192|0|0|
|27|7|8185|8192|0|0|
|28|7750|442|8192|0|153|
|29|8042|150|8192|0|223|
|30|7508|683|8191|1|1676|
|31|5552|2629|8181|11|803|
|Total|54070|208049|262119|41|5774|

All 325 regions have evidence, 65 labels, no commentary audit yet. 4656 natural sampled physical instruction starts plus 1118 additional artificial-only starts. 12047 code bytes covered by sampled instructions including operands.

[Detailed evidence, contracts and residual review](p1/notes.md) · [Routes, patches and trace gains](scenarios.json) · [Verified checkpoint](pass-001-verification.json) · [Toolkit issues](toolkit-issues.md)

No incoming leads. Verified static dispatch and inline barriers plus natural Kazakh, password, encounter and pause routes. Artificial late stages and credits visited, boss initiation only, rendering artifacts on patched routes. Residuals concern short stubs and data boundaries, exact complement in notes. map.validate, save and export succeeded. Checkpoint pass-001 byte-identical. Two nonblocking NES protocol/documentation issues (buttons and discovery budget), no toolkit edits. Next phase full current-source commentary then redirect.

## Redirect r1-stubs on pass-001

[Review](redirect/r1-stubs/review.md), [ledger](redirect/r1-stubs/ledger.txt), [proposals](leads.json). S1 service grid (19), S2 contact returns (7), S3 readback returns (2) ready for independent review. All 41 still unknown. Other 13 discussed separately. Stage 6 row seven movement sampled under an artificial spawn. See scenarios.json.

## Round 2 disassembly · pass-002 incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

|8 KiB PRG|Code|Data incl. text|Classified|Unknown|Sampled opcode starts|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|2388|5804|8192|0|929|
|1|7|8185|8192|0|3|
|2|7668|522|8190|2|1462|
|3|6314|1875|8189|3|524|
|4|0|8192|8192|0|0|
|5|7|8185|8192|0|0|
|6|0|8192|8192|0|0|
|7|7016|1176|8192|0|0|
|8|0|8192|8192|0|0|
|9|7|8185|8192|0|0|
|10|0|8192|8192|0|0|
|11|7|8185|8192|0|0|
|12|0|8192|8192|0|0|
|13|7|8185|8192|0|0|
|14|1763|6428|8191|1|73|
|15|7|8185|8192|0|0|
|16|0|8192|8192|0|0|
|17|7|8185|8192|0|0|
|18|0|8192|8192|0|0|
|19|7|8185|8192|0|0|
|20|0|8192|8192|0|0|
|21|7|8185|8192|0|0|
|22|0|8192|8192|0|0|
|23|7|8185|8192|0|0|
|24|0|8192|8192|0|0|
|25|7|8185|8192|0|0|
|26|0|8192|8192|0|0|
|27|7|8185|8192|0|0|
|28|7750|442|8192|0|153|
|29|8042|150|8192|0|223|
|30|7509|683|8192|0|1677|
|31|5563|2629|8192|0|1016|
|Total|54097|208057|262154|6|6060|

The rounded percentage leaves six unknown bytes at [4020,4022), [6130,6131), [6167,6169), [1C76C,1C76D) in file hex. [Independent review](p2/notes.md), [tests](p2/check.txt) and [lead history](leads.json). Verified S1 19, S2 7 and S3 2, plus seven additional RTS sites by comparing all ten one-byte inter-procedure gaps against called returns. Static additions only. All 349 regions have evidence, 65 labels. Reused [scenarios](scenarios.json) including the patched stage 6 encounter and partial credits. 4656 natural and 1404 artificial-only sampled opcode starts cover 12671 instruction bytes. No new execution claimed.

[RPC validation, save and export](p2/run.log) succeeded. [Verified pass-002](pass-002-verification.json) rebuilt byte-identically. Map SHA-256 85528070d9b3477d5d8ab2f1deb8d57733e55c8845573cde594814fe93010fa7. [Toolkit report](toolkit-issues.md) retains two nonblocking protocol/documentation bugs for controller inputs and discovery budgets. No new issue. Next refresh full-source commentary and review the data-adjacent boundaries in redirect.

## Round 2 redirect • r2-edge

[Pass-002 analysis and residual review](redirect/r2-edge/review.md), [lead S4](leads.json). Compared entire service entry grids with the off-grid C4D8/9 and CBF6 counterexamples. Propose [4020,4022) as Static generic data. No map edits, all six bytes still unknown. Data-adjacent return controls failed to distinguish [6130,6131), [6167,6169) and [1C76C,1C76D). Reused broad gameplay evidence. Readability and verification unchanged. Two existing [protocol bugs](toolkit-issues.md) remain nonblocking. No new issue. Independent disassembly review next.

## Round 3 disassembly · pass-003 incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

|8 KiB PRG|Code|Data incl. text|Classified|Unknown|Sampled opcode starts|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|2388|5804|8192|0|929|
|1|7|8185|8192|0|3|
|2|7668|524|8192|0|1462|
|3|6314|1875|8189|3|524|
|4|0|8192|8192|0|0|
|5|7|8185|8192|0|0|
|6|0|8192|8192|0|0|
|7|7016|1176|8192|0|0|
|8|0|8192|8192|0|0|
|9|7|8185|8192|0|0|
|10|0|8192|8192|0|0|
|11|7|8185|8192|0|0|
|12|0|8192|8192|0|0|
|13|7|8185|8192|0|0|
|14|1763|6428|8191|1|73|
|15|7|8185|8192|0|0|
|16|0|8192|8192|0|0|
|17|7|8185|8192|0|0|
|18|0|8192|8192|0|0|
|19|7|8185|8192|0|0|
|20|0|8192|8192|0|0|
|21|7|8185|8192|0|0|
|22|0|8192|8192|0|0|
|23|7|8185|8192|0|0|
|24|0|8192|8192|0|0|
|25|7|8185|8192|0|0|
|26|0|8192|8192|0|0|
|27|7|8185|8192|0|0|
|28|7750|442|8192|0|153|
|29|8042|150|8192|0|223|
|30|7509|683|8192|0|1677|
|31|5563|2629|8192|0|1016|
|Total|54097|208059|262156|4|6060|

[S4 verified](p3/notes.md) as Static generic Data at file [4020,4022). [Independent check](p3/check.txt) distinguishes the audio page branch from player slot five. [Lead history](leads.json). Three gaps remain at [6130,6131), [6167,6169) and [1C76C,1C76D) in file hex. Independent returns and data still compete. All 350 regions have evidence, 65 labels. [Prior scenarios](scenarios.json) cover title, password, transfer, attack, pause and encounter plus artificial facility, desert, boss movement and partial corrupted credits. Reused 4656 natural and 1404 artificial-only sampled starts covering 12671 instruction bytes. No new execution.

[Validation, save and export](p3/run.log) succeeded. [Verified checkpoint](pass-003-verification.json) byte-identical, [map](../maps/pass-003.json) SHA-256 5460dea8ceb5617df29de4e71c1fc9257c467b8cac8ff5f480b7528e6b3bea71. [Toolkit report](toolkit-issues.md) retains two nonblocking controller and discovery protocol bugs. No new issue. Refresh full current-source commentary including slot five, then redirect.

## Round 3 redirect · pass-003 incomplete

[Rejection review](redirect/r3-consumers/review.md), [exact ledger and tests](redirect/r3-consumers/results.txt), [empty lead batch](leads.json). Trigger lists share a terminator. The hypothetical fifth frame group loses directional symmetry. Both title streams stop independently of the gap. No role established for [6130,6131), [6167,6169) and [1C76C,1C76D) file hex. Zero proposed or accepted, 262156/262160 classified. [Verified checkpoint](pass-003-verification.json), [bank counts](p3/counts.md), gameplay and readability unchanged. [Two existing protocol bugs](toolkit-issues.md) nonblocking. No new issue or execution. Coordinator review pending.

The coordinator accepted the [round 3 rejection review](redirect/r3-consumers/review.md) after reproducing its results and comparing the primary evidence with prior accepted cases. See [terminal handoff](progress.md). Classification remains incomplete with four unknown bytes.

## Round 4 disassembly · pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a one-time generic Data fallback for the exact pass-003 remainder within a ten-byte limit. The internal state matched both prior exports. Its physical complement including the header was exactly [[24880,1],[24935,2],[116588,1]] in decimal offset and length. The 350 existing regions remain unchanged. Evidence-backed coverage remains 262,156 bytes (54,097 code and 208,059 non-code including text). Four additional bytes count only under the exception. Total mapped non-code is 208,063. IDs 351–353 use Manual provenance and zero confidence. Meaning and code versus data remain unresolved.

* File [$6130,$6131), bank 3, $A120 in [2,3,30,31]. The trigger suffix leaves an unpaired byte before SelectAuxFrame. Spare storage and an independent return remain possible.
* File [$6167,$6169), bank 3, $A157–A158 in the same view. A full fifth frame group crosses a call. A short pair of IDs, returns or a mixture remain possible.
* File [$1C76C,$1C76D), bank 14, $875C in [14,15,30,31]. Neither title stream needs the byte after the looping writer. Separator and independent return remain possible.

S1–S4 remain verified. No new research or execution. Prior samples remain 4,656 natural and 1,404 artificial-only starts covering 12,671 instruction bytes. Both prior toolkit issues remain nonblocking. State validation, save, export and checkpoint validation passed. The pass-004 rebuild is byte-identical. Map SHA-256 0cb1de187b281171edc75038153c81086565ea435743ff164957374f6a9ad948. Handoff for commentary review on pass-004 should retain the three uncertainties and distinguish manual coverage from proof.

[Application](p4/apply.py) · [Validation](p4/run.log) · [Checkpoint](pass-004-verification.json) · [Toolkit findings](toolkit-issues.md) · [Prior review](redirect/r3-consumers/review.md)

|Physical PRG bank|Code|Evidence-backed non-code|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|2388|5804|0|8192|0|
|1|7|8185|0|8192|0|
|2|7668|524|0|8192|0|
|3|6314|1875|3|8192|0|
|4|0|8192|0|8192|0|
|5|7|8185|0|8192|0|
|6|0|8192|0|8192|0|
|7|7016|1176|0|8192|0|
|8|0|8192|0|8192|0|
|9|7|8185|0|8192|0|
|10|0|8192|0|8192|0|
|11|7|8185|0|8192|0|
|12|0|8192|0|8192|0|
|13|7|8185|0|8192|0|
|14|1763|6428|1|8192|0|
|15|7|8185|0|8192|0|
|16|0|8192|0|8192|0|
|17|7|8185|0|8192|0|
|18|0|8192|0|8192|0|
|19|7|8185|0|8192|0|
|20|0|8192|0|8192|0|
|21|7|8185|0|8192|0|
|22|0|8192|0|8192|0|
|23|7|8185|0|8192|0|
|24|0|8192|0|8192|0|
|25|7|8185|0|8192|0|
|26|0|8192|0|8192|0|
|27|7|8185|0|8192|0|
|28|7750|442|0|8192|0|
|29|8042|150|0|8192|0|
|30|7509|683|0|8192|0|
|31|5563|2629|0|8192|0|
|Total|54097|208059|4|262160|0|
