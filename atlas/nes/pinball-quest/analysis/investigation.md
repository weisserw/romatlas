# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Code 16430, non-code 245730 including 122880 Image. All 657 regions have evidence. 4366 observed ROM opcodes spanning 8987 bytes including RAM-edited scenarios. Natural subset 3192 opcodes spanning 6572 bytes. No execution claim for remaining static code.

|8 KiB physical PRG|Code|Data|Unknown|
|---|---:|---:|---:|
|0|2864|5328|0|
|1|1505|6687|0|
|2|199|7993|0|
|3|1017|7175|0|
|4|385|7807|0|
|5|26|8166|0|
|6|222|7970|0|
|7|26|8166|0|
|8|222|7970|0|
|9|26|8166|0|
|10|329|7863|0|
|11|164|8028|0|
|12|167|8025|0|
|13|26|8166|0|
|14|7414|778|0|
|15|1838|6354|0|
|CHR 0–15 each|0|8192|0|
|Header|0|16|0|

No incoming leads. Internal validation passed. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically against workspace SHA-256. [Verified map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm), [state](state.json), [routes](scenarios.json), [evidence](d1/notes.md). Structural pass complete pending independent review. Full commentary and editorial verification outstanding. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


## Redirect r1 · pass-001

[Audit and review](redirect/r1/notes.md) confirm the unchanged ledger above. 0 unknown, 0 new classification proposals, 0 ready leads. 191 additional artificial ROM instruction starts within classified code. Scene 5/3 confirmed as shop with purchase and board transition. [Checklist](scenarios.json) includes stopper selection. No toolkit issues found in [report](toolkit-issues.md). Final editorial and verification gates remain.
