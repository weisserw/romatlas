
## Round 3 disassembly — pass-003 complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence supports 262,158 bytes (32,298 code and 229,860 other). The user explicitly authorized a batch exception to structural proof only for the two singletons below. Any mismatch or a total above ten bytes required a stop. No new structural proof or execution evidence was added. Observed code remains 11,016 bytes. The data total including both exceptions is 229,862.

Independent physical coverage checks of the [prior state](state-before-pass-003.json), export and [pass-002](../maps/pass-002.json) agreed on exactly [[63259,1],[124323,1]] in decimal offset and length including the header. The [terminal review](terminal-review.md) found an ambiguous $60 after each unconditional jump, before a separate entry. Neither a return instruction nor residue was established. Physical [63259,63260) in PRG 7 at $D70B and [124323,124324) in PRG 15 at $E593 alone received generic Data via map.annotate, provenance Manual, confidence 0, meaning unknown. No labels, execution views or reachability claims were added.

|Physical bank|Code|Other evidence|Manual fallback|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG 0|0|8192|0|8192|0|
|PRG 1|2086|6106|0|8192|0|
|PRG 2|2789|5403|0|8192|0|
|PRG 3|1857|6335|0|8192|0|
|PRG 4|2360|5832|0|8192|0|
|PRG 5|2160|6032|0|8192|0|
|PRG 6|1355|6837|0|8192|0|
|PRG 7|1650|6541|1|8192|0|
|PRG 8|3753|4439|0|8192|0|
|PRG 9|142|8050|0|8192|0|
|PRG 10|0|8192|0|8192|0|
|PRG 11|0|8192|0|8192|0|
|PRG 12|0|8192|0|8192|0|
|PRG 13|1450|6742|0|8192|0|
|PRG 14|5774|2418|0|8192|0|
|PRG 15|6922|1269|1|8192|0|
|CHR 0–15 each|0|8192|0|8192|0|

[Lead history](leads.json) retains nine verified groups and r001-review blocked on interpretation. The exception resolves the mapping decision only. No ready leads, repeated gameplay, RAM edits or renewed investigation. Reopen the interpretation only with new independent evidence as described in [redirect 002](redirect002.md). [Toolkit issue](toolkit-issues.md) NES-001 remains nonblocking with the array input workaround.

map.load and map.validate passed. After annotation, validation, save and export, all 949 earlier regions matched exactly. The [checkpoint](../maps/pass-003.json), internal state and [current export](../maps/current.json) match byte for byte. [Checkpoint verification](pass-003-verification.json) passed stock validation and confirmed a byte-identical [source](../generated/pass-003/game.asm) rebuild against the unchanged ROM SHA-256. Editorial verification for this checkpoint is pending.
