
### Round 1 disassembly handoff — incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Verified baseline then pass-001 and refined [pass-001-reviewed](pass-001-reviewed-verification.json), map SHA256 db95991a2a1042ae341acff96dad0724a1e47672ed1aacccd945ee8c628f2713. Internal validation and export succeeded, generated/pass-001-reviewed byte-identical. 25,275 code and 236,881 noncode bytes. 619/619 evidence entries, 58 labels. Commentary pending. 4,820 unique observed instruction starts cover 10,194 bytes including artificial samples and alternate entries (10,178 in primary Observed regions). No leads consumed. See investigation.md, scenarios.json and pass1 scripts. One open question, bank 10 $BEA8 password setup fragment vs tail data [15EB8,15EBC). No terminal decision. [Toolkit report](toolkit-issues.md), no toolkit issues found.

|Physical bank|Code|Noncode|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–9 each|0|8192|0|
|10|1611|6577|4|
|11|938|7254|0|
|12|5570|2622|0|
|13|3377|4815|0|
|14|6903|1289|0|
|15|6876|1316|0|
|CHR 0–15 each (8 KiB)|0|8192|0|
