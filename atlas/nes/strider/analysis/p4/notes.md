## Round 4 disassembly · pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a one-time generic Data fallback for the exact pass-003 remainder within a ten-byte limit. The internal state matched both prior exports. Its physical complement including the header was exactly [[24880,1],[24935,2],[116588,1]] in decimal offset and length. The 350 existing regions remain unchanged. Evidence-backed coverage remains 262,156 bytes (54,097 code and 208,059 non-code including text). Four additional bytes count only under the exception. Total mapped non-code is 208,063. IDs 351–353 use Manual provenance and zero confidence. Meaning and code versus data remain unresolved.

* File [$6130,$6131), bank 3, $A120 in [2,3,30,31]. The trigger suffix leaves an unpaired byte before SelectAuxFrame. Spare storage and an independent return remain possible.
* File [$6167,$6169), bank 3, $A157–A158 in the same view. A full fifth frame group crosses a call. A short pair of IDs, returns or a mixture remain possible.
* File [$1C76C,$1C76D), bank 14, $875C in [14,15,30,31]. Neither title stream needs the byte after the looping writer. Separator and independent return remain possible.

S1–S4 remain verified. No new research or execution. Prior samples remain 4,656 natural and 1,404 artificial-only starts covering 12,671 instruction bytes. Both prior toolkit issues remain nonblocking. State validation, save, export and checkpoint validation passed. The pass-004 rebuild is byte-identical. Map SHA-256 0cb1de187b281171edc75038153c81086565ea435743ff164957374f6a9ad948. Handoff for commentary review on pass-004 should retain the three uncertainties and distinguish manual coverage from proof.

[Application](./apply.py) · [Validation](./run.log) · [Checkpoint](../pass-004-verification.json) · [Toolkit findings](../toolkit-issues.md) · [Prior review](../redirect/r3-consumers/review.md)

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
