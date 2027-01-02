# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 — pass-001 disassembly

No incoming leads. All ranges below use hexadecimal CPU addresses with 16 KiB page numbers unless explicitly physical. UxROM maps page k as [2k,2k+1,14,15]. Fixed code maps [null,null,14,15] since the low slots change independently. All sampled execution contexts are retained in the files indexed by [scenarios](scenarios.json). Reset starts [0,1,14,15]. EC1C saves the page ID from 8000 and EC21 selects Y via FFD0,Y. EC28 restores. EC2D/EC3E provide a separate page 6 save and restore. Cross-window calls were inspected at their call sites, including D4B8 still under the page 5 select at D4AC. The interrupted-NMI path at EB1E selects page 6 directly. This preserves physical identity without assuming fixed addresses select a low page.

### Evidence

- D1-Vectors verified. EA23 waits on status twice, initializes RAM and enters the EA7A loop. EA8A saves registers for NMI, EB04 is the shared RTI. Static-only discover_context returned 36 candidates on the three roots with max_instructions 4000 and no diagnostics or budget stop. [Graph](d1/graph.py) extends with individual analysis.decode results, accepted contexts, explicit wrapper calls and inline dispatch. C4BF pops a JSR return, doubles A and jumps through an adjacent LE table. Each listed table was reviewed against handler boundaries, selector loads and working control flow. analysis.pointers checked addresses only. No overlapping instruction extents. E155 is unconditional from A=1, preserving E157 weapon damage data. Reachability beyond sampled fetches unclaimed.
- D1-Static verified. Additional coherent entries include C455 restoring division, C481 shift-add, C4A7 alternate register operands, C4E7 matching subtraction, C515 shorter score input, C845 alternate display cycle, CFA7 controller recording matching CE6F fields, E9FF port-two sprite manipulation and page 5 938F object frame lookup. Page 6 915D repeats the DF0C tail at 9165 in adjacent signed speed paths, with no claim of fallthrough. These contracts are independent of actual use. See [region definitions](d1/classify.py) and [source](../generated/pass-001/game.asm). The map construction scripts describe the initial empty-map pass only. Do not reapply over live state.
- D1-Data verified. [Parser](d1/streams.py) checks C7D1 and D67B directories using C731 and D7F3 destination, literal, repeat, redirect and end markers. These cover pages 1 through 4 up to uniform suffixes. Page 3 has overlapping references into a shared stream and the map counts that span once. Page 0 contains nested frame directories and placement records after 821A. Page 5 holds projection, movement, wave and tile data and page 6 contains display, audio and carrier approach records. Fixed tail sample settings via A16D bound two DMC sources. Remaining mixed groups were inspected for control conflicts, indexed references, repeated records and non-instruction patterns. Group bounds denote storage classification, not exact original logical tables.
- D1-Play verified as sampled. [Gameplay](gameplay.md) separates external hypotheses. [Routes](scenarios.json) list new opcode starts by set difference in listed order. Route tokens are frame-name/frame-count/held-buttons, plus joins buttons, absent field releases all. Numbers after slash are decimal. Hex address=hexbytes writes successive RAM bytes. Power means start, the second entry continues from ready. Other bases identify d1/NAME.snap. Load or import and reassert port 1 buttons. [Harness](d1/live.py) uses [frame stepping](d1/play.py), max_operations 99000000 and timeout_ms 90000 per segment. No budget stops. trace.clear before each recorded sample, capacity 0 Instruction detail intentionally discarded, aggregate_dropped zero. JSON links are analysis.contexts aggregates. Unlinked segments untraced. RAM edits were made from restored snapshots or during recorded branches. No register edits needed. Initial single-button RPC probes supplied no buttons and were neutral. Corrected calls use the full buttons array. No earlier state edits survived restoration.
- Natural [training](d1/fight.png) reached frame 3714. Restoring fight in [12,13,14,15] and resetting $2E/$5C/$90 entered CFE0 combat setup. Distinct stage sprite bases and terrain verified. The FD command at page 5 95D7 sets $3B. Simulating it and clearing enemy slots allowed D139 to select encounter 6. D453/D48B alignment checks motivated the additional final-target patch. See [target](d1/target.png), [tanker](d1/supply.png), [approach](d1/carrier.png). The D3DB landing step invokes 916C in page 6. Setting $5C=4/$9E=0 simulates success at D3F2. C248 accepts mission 4 for [ending](d1/hero.png), then [scroll](d1/byline.png) and [restart](d1/endcard.png). Direct [medal](d1/honor.png) and loss [game over](d1/fall.png) branches were distinct. No natural late-stage route claimed. Further repeated scroll samples yielded zero new starts and no remaining broad gameplay gap suggested a direct solution to the five residuals.

### D1-Returns — deferred to redirect

The only unknown bytes are 60 at file 14E83, 156B9 (page 5 CPU 8E73, 96A9) and 19CC0, 19E4D, 19F01 (page 6 CPU 9CB0, 9E3D, 9EF1). Each is a one-byte ambiguity. No matching absolute entry or observed fetch was found. 8E73 follows the last paired spawn tail jump, 96A9 follows the 9C95 base word consumed by 95FE/9603 and precedes the wave-transfer handler. The three audio examples follow JMPs to 9F8E, 9F5E and 9F9E before a new routine or note periods. A trailing return convention is plausible, but each isolated byte could instead be a spacer or data. Redirect should compare matched return paths and independently anchored routine boundaries across both subsystems, including local branch operands and embedded pointer encodings. Resolve instruction versus delimiter, without demanding a live caller or assuming that all five share one role. No ready lead was supplied or rejected. No routine replay is needed on unchanged premises.

[Validated state](state.json), [exact rebuild](pass-001-verification.json) and [progress](progress.md). Map SHA-256 ff878c12aadb61bb555112a2a0c259db568c3830c23703797295381548ae4c0f. 4862 sampled starts, 2846 natural and 2016 additional from edited runs. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

871 regions with evidence, 192 labels. Commentary review pending. Data includes all non-code structures. Observed counts instruction bytes in sampled windows, including operands.

|8 KiB bank|Code|Data|Classified|Unknown|Observed|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|529|7663|8192|0|498|
|1|0|8192|8192|0|0|
|2|0|8192|8192|0|0|
|3|0|8192|8192|0|0|
|4|0|8192|8192|0|0|
|5|0|8192|8192|0|0|
|6|0|8192|8192|0|0|
|7|0|8192|8192|0|0|
|8|0|8192|8192|0|0|
|9|0|8192|8192|0|0|
|10|4990|3200|8190|2|2469|
|11|0|8192|8192|0|0|
|12|5999|2190|8189|3|1964|
|13|1417|6775|8192|0|734|
|14|6247|1945|8192|0|3447|
|15|2038|6154|8192|0|929|
|Total|21220|109863|131083|5|10041|

## R1-tails — pass-001 redirect

[D1-Returns review and exact ledger](redirect/r1-tails/review.md), [primary checks](redirect/r1-tails/results.txt), [lead history](leads.json). The four post-jump singletons lack the separate skip branches found for six matched RTS sites. The other byte is outside the placement word, with no common third field. Local control, stack, data and display/audio cursor checks leave competing interpretations. No structural proposal or promising revised test remains. The ending's first scroll wrap exits to step 7 before another text pair. All recorded milestones visited. No new runtime evidence. No toolkit issues found.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof solely for the five residual bytes. The physical complement of pass-001 and restored `analysis.unknown` both matched the authorized decimal [offset,length] list exactly, five bytes within the ten-byte limit. `map.annotate` added IDs 872–876 as unlabeled generic Data of unknown meaning with Manual provenance and confidence 0.0 to convey unresolved structure. Evidence supports 131083 bytes. Five bytes count only by this exception.

|Physical pair|File hex|CPU alias|Effective 8 KiB slots|Prior ambiguity|
|---|---|---|---|---|
|[85635,1]|$14E83|$8E73|10,11,14,15|Spawn tail jump bypasses possible return or separator|
|[87737,1]|$156B9|$96A9|10,11,14,15|Between placement word and transfer handler, no role established|
|[105664,1]|$19CC0|$9CB0|12,13,14,15|Voice tail jump bypasses possible return or separator|
|[106061,1]|$19E4D|$9E3D|12,13,14,15|Voice tail jump bypasses possible return or separator|
|[106241,1]|$19F01|$9EF1|12,13,14,15|Voice tail jump bypasses possible return or separator|

[D1-Returns](leads.json) remains unresolved on the [existing evidence](redirect/r1-tails/review.md). No new research, gameplay, execution claims or retries. All 871 prior annotations preserved. The 876 regions retain 192 labels. Data totals include all non-code classes and the Manual subset. Observed counts sampled instruction bytes.

|8 KiB bank|Code|Data|Manual subset|Classified|Unknown|Observed|
|---|---:|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|0|
|0|529|7663|0|8192|0|498|
|1|0|8192|0|8192|0|0|
|2|0|8192|0|8192|0|0|
|3|0|8192|0|8192|0|0|
|4|0|8192|0|8192|0|0|
|5|0|8192|0|8192|0|0|
|6|0|8192|0|8192|0|0|
|7|0|8192|0|8192|0|0|
|8|0|8192|0|8192|0|0|
|9|0|8192|0|8192|0|0|
|10|4990|3202|2|8192|0|2469|
|11|0|8192|0|8192|0|0|
|12|5999|2193|3|8192|0|1964|
|13|1417|6775|0|8192|0|734|
|14|6247|1945|0|8192|0|3447|
|15|2038|6154|0|8192|0|929|
|Total|21220|109868|5|131088|0|10041|

Internal validation passed before and after save/export. [State](state.json), [export](../maps/current.json) and validated [pass-002 map](../maps/pass-002.json) share SHA-256 083f36948bd3c6a5daa1214ac40ce1d912018699dc24ad79aed0e2ac9473b38a. [Fresh assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). ROM SHA-256 unchanged at 2b13af6da7b28566166b5ddd94dca39ce763c28ce7686b9eac25d3b721cb8cc1. Handoff to current-source commentary and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
