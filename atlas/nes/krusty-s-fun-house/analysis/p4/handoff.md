
# Round 4 disassembly · pass-004 · user-authorized batch exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Map coverage under the explicit user exception includes 34,121 code and 359,111 data bytes. Independent structural evidence remains at 393,228 bytes (34,121 code and 359,107 data). All 1,373 previous regions are unchanged.

The exact physical complement of pass-003 was verified as decimal offset and length pairs `[[25947,1],[101886,1],[246115,1],[260844,1]]`, four bytes within the ten-byte limit. Only these four received generic Data via map.annotate with Manual provenance, confidence zero and unknown meaning (IDs 1374–1377). All are $60. The round 3 review leaves an RTS stub and a separator plausible in each case. PRG3 $A54B follows a shared return, PRG12 $ADEE lacks the timer branch of similar exits, PRG30 $8153 precedes the branch target and PRG31 $FADC follows a mask update tail jump. The user authorized this disposition despite unresolved code versus data. No reachability claim or new gameplay. Prior execution remains 13,400 sampled bytes including edits. All three previous leads remain verified.

[Prior review](../redirect/r3/handoff.md) · [Checkpoint](../../maps/pass-004.json) · [Verification](../pass-004-verification.json) · [Source for commentary](../../generated/pass-004/game.asm). Validation passed and rebuild was byte-identical. Saved state, current export and checkpoint share SHA256 12f218f3d6a450039eeecc51d4bf434d9cd0682bc9f754ccf9a0f78d8ea9bb8e. [Report](../toolkit-issues.md) — no toolkit issues found.

|Storage|Code|Data including exceptions|Manual additions|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|3689|4503|0|0|
|PRG 1|1093|7099|0|0|
|PRG 2|2559|5633|0|0|
|PRG 3|2267|5925|1|0|
|PRG 4|0|8192|0|0|
|PRG 5|0|8192|0|0|
|PRG 6|0|8192|0|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|0|8192|0|0|
|PRG 11|1541|6651|0|0|
|PRG 12|4753|3439|1|0|
|PRG 13|0|8192|0|0|
|PRG 14|0|8192|0|0|
|PRG 15|0|8192|0|0|
|PRG 16|0|8192|0|0|
|PRG 17|0|8192|0|0|
|PRG 18|0|8192|0|0|
|PRG 19|0|8192|0|0|
|PRG 20|0|8192|0|0|
|PRG 21|3335|4857|0|0|
|PRG 22|981|7211|0|0|
|PRG 23|0|8192|0|0|
|PRG 24|0|8192|0|0|
|PRG 25|0|8192|0|0|
|PRG 26|0|8192|0|0|
|PRG 27|0|8192|0|0|
|PRG 28|0|8192|0|0|
|PRG 29|0|8192|0|0|
|PRG 30|6709|1483|1|0|
|PRG 31|7194|998|1|0|
|CHR 0–15 each|0|8192|0|0|
