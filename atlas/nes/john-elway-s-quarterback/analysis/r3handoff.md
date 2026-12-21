## Pass 003 · complete under the one-byte user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Checked](r3map.py) pass-002, internal state and current export against the physical ROM. The only gap was [[29295,1]] in offset/length form, file [$726F,$7270), CPU $F25F in fixed CNROM PRG 3 with slots [0,1,2,3]. The user explicitly authorized generic Data of unknown meaning for this byte only. Region 464 records Manual provenance and zero structural confidence. [S01](redirect/r2/handoff.md) remains ambiguous. The forward jump at $F25C skips $60 and reverse selection enters $F260. Neither independent entry nor a fill convention distinguishes a detached RTS from a residual byte. No new evidence, gameplay or research. Preserve this distinction in commentary.

All 463 evidence-backed regions remain unchanged (65,551 bytes). The single manual fallback brings totals to 16,660 code and 48,892 data including header, text and images. All 464 regions have rationale. [Sampled execution](r2handoff.md) remains 3,335 natural starts covering 7,276 bytes, 3,453 starts covering 7,527 bytes including artificial routes.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|4545|3647|8192|0|
|PRG 1|4707|3485|8192|0|
|PRG 2|3759|4433|8192|0|
|PRG 3|3649|4543|8192|0|
|CHR 0..3 each|0|8192|8192|0|

Validated and saved internal state, exported [current map](../maps/current.json) and froze [pass-003](../maps/pass-003.json). [Generated assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json) with ROM SHA-256 740857631e97010c4d4816164f8333b859dce7b99f3874c46d37196b0b44c44e. Commentary remains at pass-002 pending migration. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
