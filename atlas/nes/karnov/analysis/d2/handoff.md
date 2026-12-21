
## D2 · pass-002 · incomplete

ROM classification: 100.00% (196621 / 196624 bytes classified; 3 bytes unknown).

Loaded pass-001 state, retained all 999 annotations. Added three Static Data annotations without execution claims, now 1002 with evidence, code 37,249 bytes and other classified 159,372. [Leads](../leads.json) R1-A/S/P verified. [Independent checks](../d2/check.py) and [results](../d2/results.txt) supplement [R1 review](../redirect/r1/handoff.md). Effective banks [*,13,14,15] for A4AD, [*,*,14,15] for FC91 and FE6B. Physical hex, single bytes.

* R1-A 1A4BD closes the gap between JMP A499 and TickAudio service A4AE. BRK would resume inside JSR at KIL via unchanged C200 interrupt return. No supported halt convention. Zero's purpose uncertain.
* R1-S 1FCA1 corresponds to the operand in STA $73,X after correcting every relocation including the split stacked return across 474 bytes. FC90 is already a selected RTS. Starting at FC91 instead hits KIL at FC95.
* R1-P 1FE7B repeats the high operand and entire six-byte tail of the relocated palette path. FE6A already ends dispatch cases. INC would alter stack or adjacent RAM and consume the #1 argument stored by C2C7. Weaker inference but coherent boundaries. No claim of original build order.

Rechecked neighboring code and consumers for 17974 (11:B964), 17B9D (11:BB8D), 1C4F2 (14:C4E2). Arena indexing ends before B964. Stacked B964 and BB8D enter the following handlers after RTS increments. Nametable calculation returns at C4E1 and attribute service starts C4E3. Spare returns versus leftover bytes remain unresolved. No connected gaps. Reopen for a distinct computed entry or independently bounded residue pattern. Artificial RTS tests would return under either hypothesis. Reused [D1 scenarios](../scenarios.json), including ordinary play, stage shortcuts, dragon, ending and game over. No new route likely to resolve these seams. Execution sample unchanged at 3646 opcodes including artificial branches, 2556 natural.

Internal validation passed. Initial request with code views on data correctly rejected before save, corrected to record bank context in evidence. [Export](../../maps/pass-002.json) SHA256 3d170e80efdb0b331403903ec25479ad3a805b363e3b6d2b108850663ea9b1e4 passed stock validation and [byte-identical verification](../pass-002-verification.json) of [source](../../generated/pass-002/game.asm). C1 untouched. Next refresh commentary across current source and review residuals in redirect. [Report](../toolkit-issues.md) — no toolkit issues found.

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
