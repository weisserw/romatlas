# Round 2 disassembly handoff for pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a structural evidence exception for exactly the remaining two bytes. Loading and validating pass-001 and scanning physical offsets including the header for gaps and explicit Unknown regions yielded exactly [[92060,1],[124648,1]] in offset and length form, within the ten-byte limit. The saved pre-edit state matches pass-001. Only these two map.annotate records were added as generic Data of unknown meaning with Manual provenance, confidence 0.5 and no label or execution view. The original 749 records are unchanged. The two exceptions remain ambiguous between an isolated return and noncode.

- ID 750 covers [$1679C,$1679D), CPU $A78C with PRG [10,11,14,15]. Neither split dispatch selects it and the flag rows start one byte later.
- ID 751 covers [$1E6E8,$1E6E9), CPU $E6D8 with PRG [*,*,14,15]. BCC +0 reaches the preceding return on either outcome. The push routine starts one byte later.

No new leads, scenarios or execution claims. Round 1 covered bosses, artificial rescue and credits. Sampled fetches remain 7,821 bytes including 2,037 artificial-only. Of 751 annotated regions, 749 have prior structural support and two use the user exception. Totals are 33,442 code and 228,718 other classified bytes. Classification is complete under that exception. Current-source commentary and editorial verification remain pending.

Internal map.validate passed. map.save, map.export and the validated pass-002 map match SHA256 5eedd21f0a32d928a441c1254f3bd88417129255234b66c451b416ea99b877b1. python3 run.py checkpoint pass-002 returned byte_identical true. Input SHA256 remains 3f10699d1d0b39451c80dfd0fd78ceb1205e767ae53197b159b59206839f07f9. Disk free 20 GiB, scratch 464 KiB. There were no toolkit issues found.

|Physical bank|Code|Data incl. images, padding and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|7|8185|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|7|8185|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|7|8185|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|7|8185|8192|0|
|PRG 8|5421|2771|8192|0|
|PRG 9|7|8185|8192|0|
|PRG 10|7221|971|8192|0|
|PRG 11|5233|2959|8192|0|
|PRG 12|1057|7135|8192|0|
|PRG 13|2341|5851|8192|0|
|PRG 14|7045|1147|8192|0|
|PRG 15|5089|3103|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
