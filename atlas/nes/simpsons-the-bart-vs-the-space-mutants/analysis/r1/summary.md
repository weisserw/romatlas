
## Round 1 disassembly — verified incomplete

Loaded empty state. No incoming or attempted lead IDs. Baseline [report](baseline-verification.json) byte-identical. Saved and validated [state](state.json), [export](../maps/current.json) and [pass-001 map](../maps/pass-001.json) SHA-256 4371d76e20eed9a7e78d1ff8073f7419fb053f3566d6f4ebff3de75a751b7480. [pass-001 verification](pass-001-verification.json) confirms [assembly](../generated/pass-001/game.asm) byte-identical. No editorial review yet. All 985 regions carry evidence. [Exact residuals](r1/unknown.txt) are inclusive file offsets. [Toolkit report](toolkit-issues.md) has one missing feature NES-001 affecting direct CHR upload code, no confirmed or suspected bugs. Next phase commentary.

ROM classification: 67.70% (177478 / 262160 bytes classified; 84682 bytes unknown).
Code/data/unknown in bytes, bank order. PRG in 8 KiB, CHR in 4 KiB. Header 0/16/0. Total 18193/159285/84682.
PRG 0–7  1217/65/6910, 61/96/8035, 667/16/7509, 151/13/8028, 762/24/7406, 620/178/7394, 1894/8/6290, 1467/38/6687
PRG 8–15  911/8/7273, 1181/0/7011, 6/8186/0, 0/8192/0, 6/8186/0, 0/8192/0, 4683/0/3509, 4567/118/3507
CHR 0–7  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/50/4046
CHR 8–15  0/3019/1077, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 16–23  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 24–31  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
Observed code 11726 static code 6467 labels 57 gaps 235

[Fetch contexts](r1/finalctx.json) contain 5,480 distinct physical ROM starts (3,839 on unedited routes, 1,641 additional with edits), plus 218 RAM starts excluded from ROM coverage. [Scenarios](scenarios.json), [game notes](gameplay.md), [route log](r1/main.jsonl), [flow](r1/flow) and [investigation](investigation.md) retain replay, results, effective banks and structural evidence. Summary counts in trace include artificial distinctions. No aggregate drops. Zero detail capacity intentionally discards individual events. Early all-event trial timed out during frame 28, discarded before new session. Final route completed within budgets. Failed position shortcut and unknown boss spawn setup remain for redirect alongside PRG inline records and callbacks.
