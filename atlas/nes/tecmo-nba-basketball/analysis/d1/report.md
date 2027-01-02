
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

[Contracts and data review](evidence.md) • [Scenarios](../scenarios.json) • [Game](../gameplay.md) • [Traces and inputs](routes.jsonl). Title, preseason action, scoring, team/player records and automatic regular season confirmed. RAM shortcuts independently demonstrated overtime, final stats, playoffs and championship scroll. No natural late-season claim. Static discoveries exhausted straightforward dispatch closure. Later action sampled more already-classified paths.

[Baseline](../baseline-verification.json) and [pass-001 verification](../pass-001-verification.json) both byte-identical. Internal map.validate and portable validation passed. [Map](../../maps/pass-001.json) SHA-256 64bf4b1b40d5a2069929632b374207bf31edf2b81c60d357269b04f71f349212. [Generated source](../../generated/pass-001/game.asm). [Toolkit report](../toolkit-issues.md) — no toolkit issues found.

Next phase should review the current source. Redirect should check alternate entry and indexed extents in these physical gaps, with pair conventions in evidence.md. At D879–D87A pair 3 CPU 9869, B1 86 could load (86),Y before the ASL table path at 986B. Check callers and uses of 86, plus alternate pointer interpretation. Remaining bytes all 60. C0F4 follows menu tiles, C441 follows a JMP, 149D0 follows a JMP, 15F20 precedes the 9F11 indexed constants, 16236 precedes A227 dispatch, 187BC–187BD follow paired actor constants, 1928F and 1A119 follow tail calls, 1E177 precedes E168 constants, 1ED8F follows the banked JMP at ED7C. Check indexing and independent return contracts or repeated compiler patterns across equivalent JMP exits. An isolated RTS encoding or absence of an edge alone does not distinguish code from data. No promising direct button route to these individual bytes. This is an easy-gain handoff, not terminal exhaustion.
