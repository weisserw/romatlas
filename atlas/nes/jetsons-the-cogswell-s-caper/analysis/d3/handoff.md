## Round 3 disassembly — pass-003 complete under user exception

[Pass-002](../pass-002-verification.json) matched both the loaded state and current map before editing. The physical complement computed over the whole file matched exactly `[[24296,1],[30988,1],[77863,1],[80768,1],[96897,1]]` in decimal offset and length. These are $05EE8, $0790C, $13027, $13B80 and $17A81, one byte each. [R2 review](../redirect/r2/handoff.md) and [bank contexts](../redirect/r2/results) remain valid. Each $60 follows JMP before a separately entered instruction. A residual RTS and a separator remain plausible. No direct entry or discriminating consumer was established.

The user authorized generic Data of unknown meaning for exactly these five bytes. map.annotate added Manual IDs 3226–3230. Structural evidence covers the original 393,227 bytes in 3,225 unchanged regions. Only authorization accounts for the last five. No new reachability or semantic claim. [R1-flow, R1-data and R1-veneers](../leads.json) stay verified. R2 had no ready leads. Reused [scenarios](../scenarios.json) with 8,052 observed PRG starts including artificial runs, 4,752 natural, 16,947 observed bytes. No further trials.

Internal validation, map.save and map.export succeeded. [Checkpoint validation and byte-identical verification](../pass-003-verification.json) passed for the [map](../../maps/pass-003.json) and [source](../../generated/pass-003/game.asm). Map, current export and state SHA-256 6b15119c9710ab084bb5e19e9cc0b9388afb7fcc3600eb8431cd5e1a9c717305. [Physical census](report.py) sorted the appended records and verified contiguous coverage without overlaps. Disregard invalid-unsorted-scan.txt from the first reporting attempt which assumed physical order. 61,654 code and 331,578 non-code bytes. 3,230 rationale fields, 321 labels and 497 comments. [NES-01](../toolkit-issues.md) remains one nonblocking missing feature, no bugs reported. Commentary and editorial acceptance for pass-003 pending.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

|Physical bank|Code|Data incl. text/images|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 00|1563|6629|0|
|PRG 01|2111|6081|0|
|PRG 02|5184|3008|0|
|PRG 03|4043|4149|0|
|PRG 04|335|7857|0|
|PRG 05|9|8183|0|
|PRG 06|871|7321|0|
|PRG 07|9|8183|0|
|PRG 08|7061|1131|0|
|PRG 09|6817|1375|0|
|PRG 10|7440|752|0|
|PRG 11|7467|725|0|
|PRG 12|3023|5169|0|
|PRG 13|490|7702|0|
|PRG 14|7468|724|0|
|PRG 15|7763|429|0|
|CHR 00|0|8192|0|
|CHR 01|0|8192|0|
|CHR 02|0|8192|0|
|CHR 03|0|8192|0|
|CHR 04|0|8192|0|
|CHR 05|0|8192|0|
|CHR 06|0|8192|0|
|CHR 07|0|8192|0|
|CHR 08|0|8192|0|
|CHR 09|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|CHR 16|0|8192|0|
|CHR 17|0|8192|0|
|CHR 18|0|8192|0|
|CHR 19|0|8192|0|
|CHR 20|0|8192|0|
|CHR 21|0|8192|0|
|CHR 22|0|8192|0|
|CHR 23|0|8192|0|
|CHR 24|0|8192|0|
|CHR 25|0|8192|0|
|CHR 26|0|8192|0|
|CHR 27|0|8192|0|
|CHR 28|0|8192|0|
|CHR 29|0|8192|0|
|CHR 30|0|8192|0|
|CHR 31|0|8192|0|
