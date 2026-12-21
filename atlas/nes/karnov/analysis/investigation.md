# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## D1 | pass-001 | Incomplete

ROM classification: 100.00% (196618 / 196624 bytes classified; 6 bytes unknown).

999 structural annotations with evidence. Code 37,249 bytes, other classified 159,369. Sampled execution covers 3646 distinct physical opcodes (7344 instruction bytes including operands). Artificial branches included, natural sample 2,556 opcodes. Commentary and source audit pending.

|Bank|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|3251|4941|8192|0|
|PRG 10|6227|1965|8192|0|
|PRG 11|6531|1659|8190|2|
|PRG 12|5904|2288|8192|0|
|PRG 13|2093|6098|8191|1|
|PRG 14|6830|1361|8191|1|
|PRG 15|6413|1777|8190|2|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both byte identical. Internal map.validate succeeded and [current export](../maps/current.json) passed stock checks as [pass-001](../maps/pass-001.json), map SHA256 c553c40f63827f6c490da858e381bad7134f96d824568502ac26468e88812932. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. No incoming leads.

[Routes and gains](scenarios.json) and [gameplay](gameplay.md) document stages 1, 5, 7, 9, dragon and separate terminal screens. The initial 200-frame fully traced probe timed out. Short aggregate windows completed. Further play has little prospect for these isolated gaps. Frames can show displaced HUD strips. No display fidelity inference.

Physical unknowns, one byte each, for redirect after commentary
* 17974, 17B9D and 1C4F2 hex. RTS bytes at data/handler and double-return seams. Check repeated routine tails and event target bias, no direct incoming edge established.
* 1A4BD hex. Zero between JMP A499 and following JSR. Check alternate audio-engine residue or alignment.
* 1FCA1 and 1FE7B hex. Compare with 1FAC7 and 1FE74 respectively. They align with trailing operand bytes in copied sequences interrupted by preceding returns. Evaluate generic data as truncated residues separately from complete instructions.

Static evidence in [graph.py](d1/graph.py), [scan.py](d1/scan.py), [make.py](d1/make.py), [refine.py](d1/refine.py) and state region evidence. Historical construction scripts require empty state, do not replay over current work. Reset C000, NMI C1DB and IRQ C200 fixed by physical vectors and initial [0,1,14,15]. Reset discovery probe stopped at conservative propagation (20 candidates). Extended with analysis.decode successors, R6/R7 setter inspection C302/C30D, bank-local A000 jump interfaces 9–13, CFBA mode targets, C831 inline dispatch barriers, B241/B267 stacked RTS targets plus one, E0AF updates, A60B audio commands and matching duplicate entity paths. Consistent register/stack contracts, branch joins and separation from table runs, no unofficial decode accepted. Observed roots cross-checked by CPU address and physical offset. Map views constrain relevant slots only. Detailed traces in d1/*.json retain actual aliases and sampled banks. No execution claim for static tails. In particular A94D in bank 13 consumes two stream bytes and stores through A95F. Sound ID indexing is biased by two, ID zero bypasses lookup at A119 and the first sound header pointer starts A960. A971/A97E table words do not justify decoding inside resources.

Non-code inspection included references, table repetition and neighboring boundaries. Stage banks 0–8 share palette setup and stage layout readers, with additional title and scene resources. Sparse bank tails and repeated bit fields are data without assumed fill purpose. CHR pattern backing separate from CPU. Validation and coverage do not resolve semantic uncertainty.

## R1 · pass-001

[Exact complement, methods, primary evidence, decisions and limits](redirect/r1/handoff.md). Three one-byte static data proposals pending, three more single bytes unresolved. No classification changes.

## D2 · pass-002 · incomplete

ROM classification: 100.00% (196621 / 196624 bytes classified; 3 bytes unknown).

Loaded pass-001 state, retained all 999 annotations. Added three Static Data annotations without execution claims, now 1002 with evidence, code 37,249 bytes and other classified 159,372. [Leads](leads.json) R1-A/S/P verified. [Independent checks](d2/check.py) and [results](d2/results.txt) supplement [R1 review](redirect/r1/handoff.md). Effective banks [*,13,14,15] for A4AD, [*,*,14,15] for FC91 and FE6B. Physical hex, single bytes.

* R1-A 1A4BD closes the gap between JMP A499 and TickAudio service A4AE. BRK would resume inside JSR at KIL via unchanged C200 interrupt return. No supported halt convention. Zero's purpose uncertain.
* R1-S 1FCA1 corresponds to the operand in STA $73,X after correcting every relocation including the split stacked return across 474 bytes. FC90 is already a selected RTS. Starting at FC91 instead hits KIL at FC95.
* R1-P 1FE7B repeats the high operand and entire six-byte tail of the relocated palette path. FE6A already ends dispatch cases. INC would alter stack or adjacent RAM and consume the #1 argument stored by C2C7. Weaker inference but coherent boundaries. No claim of original build order.

Rechecked neighboring code and consumers for 17974 (11:B964), 17B9D (11:BB8D), 1C4F2 (14:C4E2). Arena indexing ends before B964. Stacked B964 and BB8D enter the following handlers after RTS increments. Nametable calculation returns at C4E1 and attribute service starts C4E3. Spare returns versus leftover bytes remain unresolved. No connected gaps. Reopen for a distinct computed entry or independently bounded residue pattern. Artificial RTS tests would return under either hypothesis. Reused [D1 scenarios](scenarios.json), including ordinary play, stage shortcuts, dragon, ending and game over. No new route likely to resolve these seams. Execution sample unchanged at 3646 opcodes including artificial branches, 2556 natural.

Internal validation passed. Initial request with code views on data correctly rejected before save, corrected to record bank context in evidence. [Export](../maps/pass-002.json) SHA256 3d170e80efdb0b331403903ec25479ad3a805b363e3b6d2b108850663ea9b1e4 passed stock validation and [byte-identical verification](pass-002-verification.json) of [source](../generated/pass-002/game.asm). C1 untouched. Next refresh commentary across current source and review residuals in redirect. [Report](toolkit-issues.md) — no toolkit issues found.

|Bank (each)|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0–8|0|8192|8192|0|
|PRG 9|3251|4941|8192|0|
|PRG 10|6227|1965|8192|0|
|PRG 11|6531|1659|8190|2|
|PRG 12|5904|2288|8192|0|
|PRG 13|2093|6099|8192|0|
|PRG 14|6830|1361|8191|1|
|PRG 15|6413|1779|8192|0|
|CHR 0–7|0|8192|8192|0|

## D3 · pass-003 · complete under the user’s batch exception

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

196,621 structurally supported bytes (37,249 code and 159,372 other) plus three user-authorized generic Data fallbacks. The exception to structural proof applies only to the exact pass-002 physical complement, rechecked before annotation as decimal offset and length pairs [[96628,1],[97181,1],[115954,1]]. All three are $60 with unknown meaning. [R2](redirect/r2/handoff.md) and the coordinator rejection review still leave a standalone RTS and residue plausible. Manual provenance, zero confidence, no labels or execution claims.

|File inclusive|MMC3 slots $8000/$A000/$C000/$E000|CPU|Prior ambiguity|
|---|---|---|---|
|0x17974–0x17974|?,11,14,15|$B964|ArenaPoints stops at B963 and event 13 enters B965|
|0x17B9D–0x17B9D|?,11,14,15|$BB8D|BB8C returns and event 15 enters BB8E|
|0x1C4F2–0x1C4F2|?,?,14,15|$C4E2|C4E1 returns and paired calls enter C4E3|

Header 16 classified, 0 unknown. Each PRG bank 0–15 and CHR bank 0–7 has 8,192 classified and 0 unknown. PRG 11 has 8,190 supported plus 2 fallbacks and PRG 14 has 8,191 plus 1. All other counts are supported. No ready leads, new research, gameplay or execution gains. D2 lead outcomes unchanged.

[Checks](d3/results.txt) verified all 1,002 original annotations retained and 1,005 total. Internal validation, state save, current map export, portable validation and [byte-identical checkpoint](pass-003-verification.json) succeeded. [No toolkit issues found](toolkit-issues.md). Commentary refresh pending.

### Pass-003 physical coverage

Counts apply to each bank in a grouped row. The first two numeric columns have structural support. Manual Data counts only the user-authorized exception.

|Bank|Code|Other supported|Manual Data|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0–8|0|8192|0|0|
|PRG 9|3251|4941|0|0|
|PRG 10|6227|1965|0|0|
|PRG 11|6531|1659|2|0|
|PRG 12|5904|2288|0|0|
|PRG 13|2093|6099|0|0|
|PRG 14|6830|1361|1|0|
|PRG 15|6413|1779|0|0|
|CHR 0–7|0|8192|0|0|
|Total|37249|159372|3|0|

[R3 closure](redirect/r3/handoff.md) retained the R2 ambiguity. No new leads. [Final editorial audit](../commentary/audit.json) and byte-identical verification passed.
