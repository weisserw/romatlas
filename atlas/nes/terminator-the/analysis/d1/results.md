## D1 • pass-001 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounded. Code 27,253 bytes across 12,165 starts. Other classified bytes 234,903 including header, data, padding, text and CHR. All 717 regions have structural evidence, 79 labels. No full commentary review yet. 5,531 unique opcode starts account for 12,157 instruction bytes, including 7,693 on unedited routes and 4,464 additional bytes in edited scenarios. This is sampled instruction coverage including operands. [Replay and incremental gains](scenarios.json), [exact states](d1/run.jsonl), [method and evidence](investigation.md). No incoming leads.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and byte-identical. RPC map.validate passed, [internal](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Map SHA256 98a349adc87712fe568efbff8ca5482d5c904e669b275c08b2d21c46623609d8. ROM SHA256 acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Physical offsets in hex, half open. Remaining [139C2,139C3) and [1C3D5,1C3D8). Review B9B2 in pair 8/9 and fixed C3C5 independently after commentary. The self-jump has stronger internal structure than the isolated return. Further blind play has low expected value for these exact sites.

