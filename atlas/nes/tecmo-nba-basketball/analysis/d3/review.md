# Round 3 disassembly · pass-003

The user explicitly authorized a structural proof exception for the exact remaining physical complement, limited to ten bytes. The [pass-002 checkpoint](../../maps/pass-002.json), internal state and portable current map all had SHA-256 b871acd4e78ca1610d0701da4664d9e43147e0d0ebb4583faefb6eae6cb45bed before editing. Marking each physical byte of each non-Unknown region independently in all three files left exactly [[49396,1],[100284,2],[123255,1]] in decimal offset and length, including the header. All four bytes encode $60.

| Physical inclusive | PRG bank | CPU alias | Effective slots | Manual region | Prior ambiguity |
|---|---:|---|---|---:|---|
| $C0F4 | 6 | $80E4 | 6,7,14,15 | 1316 | Prompt reads end after ten tiles. The next byte could be separate data, padding or a return. |
| $187BC–$187BD | 12 | $87AC–$87AD | 12,13,14,15 | 1317 | Four two-entry actor planes end before the pair. Constants, padding, returns and mixed roles remain possible. |
| $1E177 | 15 | $E167 | ?,?,14,15 | 1318 | The upload already returns. A second return or a spare byte before the camera constants remains plausible. |

The [review](../redirect/r2/review.md) and [comparisons](../redirect/r2/results.txt) still apply. Aliases describe neighboring context only. No execution views, labels, use or reachability claims were added. The three map.annotate calls used generic Data of unknown meaning, Manual provenance and confidence 0.0 to indicate no structural proof. All 1,311 existing region records compare equal. No new gameplay, redirect tests or leads.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

This map count includes four authorized fallback bytes. Evidence supports 393,228 bytes (55,794 code and 337,434 non-code). Internal map.validate passed before and after. map.save and map.export produced identical state and portable files matching [pass-003](../../maps/pass-003.json) SHA-256 baf868b7416b20e8c335029d4f2a370c85e4202fcc578a1897e79c7560891b38. Portable validation and [byte-identical rebuild](../pass-003-verification.json) passed. Input SHA-256 unchanged. See [progress](../progress.md) for bank counts. Editorial review pending.
