# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly handoff, incomplete

ROM classification: 99.99% (131077 / 131088 bytes classified; 11 bytes unknown).

|Physical 8 KiB bank|Code|Data including images and text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|62|8130|0|
|5|0|8192|0|
|6|0|8192|0|
|7|0|8192|0|
|8|7808|384|0|
|9|7679|504|9|
|10|0|8192|0|
|11|0|8192|0|
|12|440|7752|0|
|13|0|8192|0|
|14|6035|2156|1|
|15|6916|1275|1|
|Total|28940|102137|11|

[pass-001 verification](pass-001-verification.json) passed internal validation, portable validation and byte-identical assembly rebuild. [Checkpoint](../maps/pass-001.json) SHA256 fb8b2010596ae292d41d07a11c05366a7719fc13d30508c741652a88579efabc, [assembly](../generated/pass-001/game.asm). [Internal state](state.json) and [current map](../maps/current.json) saved. All 492 annotations have evidence. Commentary and full editorial review pending. [Toolkit report](toolkit-issues.md), no toolkit issues found.

[Reproducible scenarios](scenarios.json) and [gameplay notes](gameplay.md) document unedited Area 1, artificial Areas 2 to 4, fortress, bonus and ending nametable. Accepted aggregate coverage spans 3103 ROM instructions (6342 bytes), including 2144 (4413 bytes) on the unmodified combat route. Repeated routes overlap. Static code adds 22598 bytes. [Context and control-flow analysis](p1/cfg.py), [region evidence](p1/build.py), [validation and residuals](p1/build.log). No incoming leads in leads.json.

Physical unknowns, hex inclusive, are 1284C, 128CE, 12A7B, 12EC7, 1353D, 13632–13635, 1C8D8 and 1ECB4. Investigate recurring jumps with trailing RTS and possible shared or redundant return sites in redirect. No claim of dead code. Further stage repetition unlikely to resolve these isolated boundaries.

### Round 1 evidence and open tests

Physical offsets include header. Static discover_context at C008 and C0C6, reset slots [0,1,14,15], budget 500, observed disabled, showed register and PPU initialization and NMI saves. C2B5 seeds page-one return frames via C3A8, C3BA and C3BB for even id 02..10 hex. C39B restores registers and RTS adds one. These yield task roots C3CE, CD60, E320, F260, F288, F250, E050 and F240. C2F5 stops the current task. Fixed code uses unknown low slots and [14,15] high slots. D287 selects [4,5] for 9E00, F250 [8,9] for 8000, F240 [12,13] for 9860. Saved accepted coverage offsets match contextual roots. All retained trace segments had zero aggregate drops. Nothing inferred from next PC alone.

[Local traversal](p1/cfg.py) uses lengths from the configured toolkit source for a finite graph over physical starts and checks official flow, unsupported opcodes and overlap. The unresolved indirect jumps and three explicit banked calls in [log](p1/build.log) were treated separately. 8007 limits object IDs to 0..7A, 8026 jumps using 8029 words, D71F dispatches the corresponding spawn record via D731 to handlers which initialize matching object arrays via D827 and return to the spawn loop. D827 begins immediately after that table. F0BB masks to 16 command words. B02E indirectly selects fixed E4xx stubs with shared map-transfer setup. Handler contracts agree across entries and merge without conflicting boundaries. No natural selector claim for every entry.

Additional static contracts include frame choice at A29B with 0658/063C and 053A, B2B8 score conversion parallel to B2AE, three 16-bit pointer increments at 99FB..9A0F matching adjacent 9A10, CE11 setup falling into CE1F, D98E free-slot search with carry return, D9C5 position update with F0 wrap, DD5D parameter clearing before DD1E, DDDB position storage and DDF0 composite helpers. FC72 derives a sprite id, FD1E supplies zero to FD20 and FE3C calls E02B and forces a zero result. No fetch is inferred by these contracts.

[Gap inspection](p1/gaps.py) compared indexed references, possible call bytes, neighbors and record patterns. Apparent calls inside tile pages, e.g. BDC1 physical, interrupt aligned bitplane patterns without coherent surrounding flow. E359 selects map data [10,11] or [6,7]. Large data blocks establish non-code with internal boundaries unresolved. Final 02 after the nine Game Over glyphs cannot stand alone as an ordinary instruction and is classified generic. Annotation scripts are a round record against empty state only. Reuse saved maps for further work.

Redirect test: in PRG [8,9,14,15] compare JMP E00A, RTS, JSR DD67 across A83C, A8BE, AA6B, AEB7. Compare B52A and B622, both JMP B464 followed by RTS after JMP B45F. Assess these as parallel structural fragments including stack and target contracts, separate from actual execution. Fixed C8C8 follows eight signed coordinate pairs consumed with a masked doubled index, ECA4 follows an RTS before indexed ECA5. Lone 60 values may be spare returns or data. Neither decoding nor missing fetch settles them. No previous lead was rejected. No general stopping conclusion for redirect.

## Round 1 redirect handoff

[Attempt r1-tail](redirect/r1-tail/handoff.md) on pass-001, no map changes. Structural comparison with anchored exits yielded [ready leads](leads.json) init-tail, arc-jump and arc-return for independent disassembly review (4 + 3 + 2 proposed, zero accepted). Fixed C8C8 and ECA4 remain ambiguous. All 11 original unknowns remain in state. Per-bank counts and verification unchanged. [Gameplay checklist](scenarios.json) expanded with artificial vehicle and ending display visits. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 disassembly handoff, incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|Physical 8 KiB bank|Code|Data including images and text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|62|8130|0|
|5|0|8192|0|
|6|0|8192|0|
|7|0|8192|0|
|8|7808|384|0|
|9|7688|504|0|
|10|0|8192|0|
|11|0|8192|0|
|12|440|7752|0|
|13|0|8192|0|
|14|6035|2156|1|
|15|6916|1275|1|
|Total|28949|102137|2|

[Independent check](p2/check.py), [decoded paths](p2/check.log), [annotations](p2/apply.py), [validation and counts](p2/apply.log). All three [leads](leads.json) verified as Static code in PRG 9 [8,9,14,15]. Physical hex inclusive. init-tail adds four RTS at 1284C, 128CE, 12A7B and 12EC7 matching the fort exit. arc-jump adds the retirement JMP at 13632–13634 matching 1353A. arc-return adds two RTS at 1353D and 13635 matching three intervening or adjacent projectile exit layouts. No entry assumed. Retry only on contrary evidence.

[State](state.json) preserves all 492 previous annotations. All 499 regions have evidence. [Current export](../maps/current.json) matches [pass-002](../maps/pass-002.json), SHA256 df74e86af822d5339346e92fe5edb29db5dc9f1696e944113ee6aa2881bc6fdc. Internal and portable validation succeeded and [assembly](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md), no toolkit issues found.

Reused [scenarios](scenarios.json) including Area 1 combat, edited later areas, fortress, tank and ending. No new executions. Map retains 6342 Observed bytes, 22607 Static code bytes. Replaying these routes would not resolve the two fixed singleton gaps 1C8D8 and 1ECB4. Refresh commentary for pass-002, including former raw gap comments, then assess fixed bytes in redirect. Editorial review pending.

### Independent review of r1-tail

[Prior tests](redirect/r1-tail/handoff.md), [recorded ROM checks](p2/check.log). Actor type numbers decimal. The scan JSRs an indirect vector with X the actor and a return into the slot increment. The handlers use balanced calls. No bank change within the proposed fragments.

* init-tail, verified. Independently locating DFE8 tests from table entries 100, 103, 106, 113 and 114 gives five BNE destinations immediately following the same one-byte slot between E00A tail and DD67 projection. AF41 branches back into it at AF3D. E00A merges bit 02 via E024 then returns. The other four handle visibility differently, explaining loss of the back edge. The common coordinate adjustment and patch draw and precise working return position in the fort distinguish this from arbitrary padding. Other E00A sites can omit it.
* arc-jump, verified. From table entries 75 and 77, 126 of 130 bytes through the proposed RTS agree. Differences are the attribute immediate, hit displacement to each burst handler and relocated internal JMP to each projection stub. B551 targets B52A, corresponding exactly to B622. Both delegate to B464 then 8224 which clears flags indexed by X and returns. B626/B629 select shared impact logic, removing the need for a local timeout branch. This relocation and functional match supports a retained stub.
* arc-return, verified with lower confidence. Across consecutive types 74 through 78 every flight ends with projection, retirement and one return before separately targeted impact code. In 74, 76 and 78 the BCCs select B467, B59D and B66A immediately after release. Types 75 and 77 forward the first two operations into 74, including its successful projection return. Both age branches independently delimit their own third slot by skipping directly to impact at B52E and B626. This five-handler sequence and the dispatcher contract favor retained local RTS over copied spare data. Neither preceding JMP falls through. Player grenade BDB8 starts impact without a spare return, so this inference is specific to the enemy group.
* Fixed [null,null,14,15]. Rechecked the [direction routine](../commentary/reading-after.asm#L10700) and [row loop](../commentary/reading-after.asm#L15435) against the prior reference tests. C8C8 sits after the masked eight pairs and ECA4 after the independently targeted ECA3 return before the ECA5 base. These bounds exclude simple table extensions. Neither has a corresponding working slot like bank 9, and no non-code run spans either. Redundant RTS and spare data remain credible. Reopen on independent structural parallels, constructed entries or overlapping data consumption. Existing direct flow and indirect domains reviewed in round 1 have no pending connected targets.

## Round 2 redirect

[Fixed singleton rejection review](redirect/r2-fixed/handoff.md) and [boundary and stack checks](redirect/r2-fixed/check.log) confirm 131086 classified with 1C8D8 and 1ECB4 unresolved. Comparable working slots match preceding returns only. No new evidence for generic data or a separate return. No new actionable lead.

## Round 3 disassembly handoff, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes two user-authorized exceptions. Independent structural evidence still covers 131086 bytes. Before editing, [pass-002](../maps/pass-002.json), state and current export matched exactly. Independent interval checks found only [[116952,1],[126132,1]] unknown including the header in physical addressing. Solely by explicit user batch authorization, map.annotate assigned unlabeled generic Data with Manual provenance and confidence 0 to 0x1C8D8 (ID 500, CPU $C8C8) and 0x1ECB4 (ID 501, CPU $ECA4), fixed [null,null,14,15]. Meaning unknown. [Prior rejection](redirect/r2-fixed/handoff.md) stands. The pairs end at $C8C7 and the map row loop exit at $ECA3 precedes words at $ECA5. Neither gap distinguishes spare data from a retained RTS. No new execution or reachability inference. Reused [gameplay](scenarios.json) and all three verified [leads](leads.json), none ready.

28,949 code (6,342 Observed and 22,607 Static), 102,139 data including the 16-byte header and two Manual exceptions. Zero unknown in every bank. PRG code/data counts are 0/8192 each in 0–3, 5–7, 10–11 and 13, 62/8130 in 4, 7808/384 in 8, 7688/504 in 9, 440/7752 in 12, 6035/2157 in 14 and 6916/1276 in 15.

All 499 earlier regions preserved. Internal and portable validation passed. [State](state.json), [export](../maps/current.json) and [pass-003](../maps/pass-003.json) share SHA256 fdd403a13af302c5db1769775ffd1f91d02aa778dd103a9ace3e71de667aa771. [Checkpoint rebuild](pass-003-verification.json) byte-identical to unchanged input. Refresh commentary and editorial review for the two exceptions. [Toolkit report](toolkit-issues.md), no toolkit issues found.
