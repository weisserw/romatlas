# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · disassembly incomplete

ROM classification: 99.98% (131065 / 131088 bytes classified; 23 bytes unknown).

24223 code, 106842 data including header, 176 Static regions with evidence. 39 labels. Editorial pass pending. [Trace summary](summary1.json) and [contexts](fetch1.json) cover 4827 distinct physical opcode starts, 3852 with at least one non-artificial aggregate. Trace details discarded at capacity zero, no aggregate drops. Startup 180 traced frames timed out at 60 seconds in a separate probe. Fresh session used selective tracing.

Unknown physical intervals in hex, end exclusive

000B1..000B2, 004B8..004B9, 00CD6..00CD7, 012C8..012C9, 0133D..0133E, 01374..01378, 0161A..0161B, 01EB0..01EB1, 02C7B..02C7C, 03926..03927, 0434C..0434D, 044E4..044E5, 07DE2..07DE4, 07DFB..07DFC, 08015..08018, 0AE59..0AE5A, 0F558..0F559

|8 KiB bank|code|data|unknown|opcode starts|
|---|---:|---:|---:|---:|
|header|0|16|0|0|
|0|7187|994|11|1903|
|1|5967|2223|2|1106|
|2|3276|4914|2|639|
|3|4300|3889|3|894|
|4|0|8189|3|0|
|5|1249|6942|1|31|
|6|0|8192|0|0|
|7|1880|6311|1|241|
|8|0|8192|0|0|
|9|91|8101|0|0|
|10|0|8192|0|0|
|11|91|8101|0|0|
|12|0|8192|0|0|
|13|91|8101|0|0|
|14|0|8192|0|0|
|15|91|8101|0|13|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical, map.validate passed. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). No incoming leads. See [scenarios](scenarios.json) for modes, level transition, Spritz, cap and Game Over. One missing input validation/documentation feature, no blocker in [toolkit issues](toolkit-issues.md). Disk 21 GiB free, scratch absent.

[Static traversal](graph1.py) follows decoded control flow and separately supplied local entry contracts. Reset $FF90 static discover_context gave 17 candidates through first mapper write, no diagnostics. Identical page trailers all have reset vectors and copied RAM bootstrap. Its ROM source is structurally code, without claiming ROM execution. Control $0A fixes low PRG, $854B clocks upper page. $8003 and $8039 interrupt stubs, $8000 entry and low JMP slots root traversal. Upper 1 is gameplay, 2 title and overlays, 3 menu and audio. Rejected initial blanket page 3 at gameplay calls due to data collisions. Compare $A771 and page 1 $DD66 parallel call sequences versus explicit page 3 around $B185. Cross-checked all traced ROM contexts against graph. $FA64 indirect targets sampled by analysis.pointers and all reviewed against continuation contracts. Checked local references, repeated mask/record families, title and mode PPU transfers, FF runs and boundaries before [annotation](pass1.py). Generic blocks do not establish precise internal formats. Evidence for contiguous code regions describes structural roots, with execution contexts recorded separately. Do not rerun initial annotation on existing state.

Redirect should compare orphan RTS/RTI, EA and BRK-like boundaries with duplicated handlers, queue exits and nearby operand reads. Distinguish deliberate trap paths from intervening constants. Routine decoding alone does not settle isolated bytes.

Round 1 redirect complete on unchanged pass-001. [Investigation and rejection review](redirect/r1/review.md), [complement](redirect/r1/ledger), [seven ready proposals](leads.json) R1-01EB0, R1-02C7B, R1-00CD6, R1-0161A, R1-07DE2, R1-0AE59 and R1-07DFB. 23 unknown, zero accepted here. Added two artificial milestones. No new toolkit issue. 21 GiB free, scratch absent.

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

## Round 2 redirect disposition

[Rejection review](redirect/r2/review.md) on pass-002 found no new actionable lead. The [structural audit](current-audit.json) preserves the eleven physical gaps with bank and CPU starts, both map checks and the checkpoint rebuild result. All seven round 1 leads were accepted in pass-002. No additional bytes were proposed or accepted in r2. The remaining 16 bytes still admit competing interpretations as code and data. The strongest stub patterns lack a supporting control or stack contract. Indexed access checks did not support extending the neighboring tables. The [commentary](../commentary/uncertainties.md) records unresolved meanings separately.
