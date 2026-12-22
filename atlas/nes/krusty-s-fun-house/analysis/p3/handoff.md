
## Round 3 disassembly · pass-003 · incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

34,121 code and 359,107 data. [r2-singleton](../leads.json) verified +1 Static generic data at physical [0183D7,0183D8), PRG12 A3C7. [Producer review](../redirect/r2/test.py) reproduced [results](../redirect/r2/results) exactly. No identified vector, indexed consumer or repeated format for $64. Adjacent delay RTS and observed player LDA independently fix bounds. [Independent check](../p3/check.py) of [round 2 source](../../commentary/source/game.asm) 8892–8990, 13388–13403, 14804–14809 and 22327–22347 against ROM strengthens the distinction. MMC3 slots [30,12,22,31] on tracked path. 85B4 installs R6=$16 then calls CD7C. CD8C loads A=$0C, SetR7 preserves A and CD91 calls A3C8. A3C7 overlap would decode unofficial NOP $AD then ORA ($03,X), both forms absent across primary starts. For every pointer result A retains bit 3, impossible for PRG22. PHA at A3CB would thus save the wrong bank for PLA and JMP SetR6 at A463–A466, breaking return to CD94. Normal A3C8 saves $0301, also supporting A480 caller. No independent alternate precondition identified. Reopen on a distinct overlap contract. No reachability inferred.

Remaining singleton $60 offsets in hex are 00655B (3:A54B), 018DFE (12:ADEE), 03C163 (30:8153), 03FAEC (31:FADC). [Prior comparison](../redirect/r2/handoff.md) remains applicable. Each return is a complete instruction compatible with a stub, yet none has a demonstrated entry or independently constrained body including it. Matching player exits at A546 and A9A4 have timer branches absent at ADEE. Reopen on distinct producer or layout evidence separating trailing return from separator. [Scenarios](../scenarios.json) already include rooms in sections three and five, pause, item play and car ending, boss unavailable. No new progression lead or useful forced-PC test. Execution unchanged at 6,119 sampled positions covering 13,400 bytes including edits, 13,394 marked Observed.

Existing regions preserved. Validation, save, export and [checkpoint](../../maps/pass-003.json) succeeded with [byte-identical rebuild](../pass-003-verification.json). Map SHA256 632357247c021bb83ca38d236549e382e506e309e75cf116e202a61dc23bb41d. [Source](../../generated/pass-003/game.asm) ready for commentary. [Report](../toolkit-issues.md) — no toolkit issues found.

|Storage|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3689|4503|8192|0|
|PRG 1|1093|7099|8192|0|
|PRG 2|2559|5633|8192|0|
|PRG 3|2267|5924|8191|1|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1541|6651|8192|0|
|PRG 12|4753|3438|8191|1|
|PRG 13|0|8192|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|0|8192|8192|0|
|PRG 16|0|8192|8192|0|
|PRG 17|0|8192|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|0|8192|8192|0|
|PRG 20|0|8192|8192|0|
|PRG 21|3335|4857|8192|0|
|PRG 22|981|7211|8192|0|
|PRG 23|0|8192|8192|0|
|PRG 24|0|8192|8192|0|
|PRG 25|0|8192|8192|0|
|PRG 26|0|8192|8192|0|
|PRG 27|0|8192|8192|0|
|PRG 28|0|8192|8192|0|
|PRG 29|0|8192|8192|0|
|PRG 30|6709|1482|8191|1|
|PRG 31|7194|997|8191|1|
|CHR 0–15 each|0|8192|8192|0|
