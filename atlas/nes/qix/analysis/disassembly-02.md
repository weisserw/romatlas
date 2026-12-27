## Round 2 · pass-002 incomplete

ROM classification: 99.99% (131072 / 131088 bytes classified; 16 bytes unknown).

24226 code and 106846 data including header. [Verification](pass-002-verification.json) byte-identical after successful map.validate, [map](../maps/pass-002.json), [source](../generated/pass-002/game.asm). Commentary still on pass-001.

|8 KiB bank|code|data|unknown|
|---|---:|---:|---:|
|header|0|16|0|
|0|7189|995|8|
|1|5967|2224|1|
|2|3276|4914|2|
|3|4301|3890|1|
|4|0|8189|3|
|5|1249|6943|0|
|6|0|8192|0|
|7|1880|6311|1|
|8|0|8192|0|
|9|91|8101|0|
|10|0|8192|0|
|11|91|8101|0|
|12|0|8192|0|
|13|91|8101|0|
|14|0|8192|0|
|15|91|8101|0|

[All seven leads](leads.json) verified Static by [independent checks](pass2.py) and source review against [r1 evidence](redirect/r1/review.md). Fixed banks 0,1 with upper 2,3 except palette on 4,5. R1-01EB0 completes the 50-tile perimeter, verifying the separate interior except $91. R1-02C7B selects shadow addition independently of register fields. R1-00CD6 follows X wrap, R1-0161A takes final failure with all four masks zero for nibble E, R1-07DE2 is the explicit overflow jump destination. BRK only, no evidence of safe resumption at stacked PC+2 or reachability. R1-0AE59 and R1-07DFB are generic zeros paired before FF bank slack after exact palette and RTS respectively, no control or pointer conflict. No universal trailer inferred. No retries warranted without conflicting evidence.

Remaining physical hex half-open ranges from internal map

000B1..000B2, 004B8..004B9, 012C8..012C9, 0133D..0133E, 01374..01378, 03926..03927, 0434C..0434D, 044E4..044E5, 07DE3..07DE4, 08015..08018, 0F558..0F559

Reuse [progression](scenarios.json) through cap, loss, initials and split. No new execution claim. No additional meaningful progression target or connected unresolved dispatch found. Carry [residual review](redirect/r1/review.md) into commentary and redirect, especially the walker comment at $44E4 where RTS already exits and $7DE3 after BRK without independent entry. Recheck possible return stubs only with distinct structural evidence. [NES-01](toolkit-issues.md) remains a nonblocking missing feature. No new findings. Disk 21 GiB free, scratch absent.
