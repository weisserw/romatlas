# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round01 active investigation
- R01-L01 (verified): reset C000 and copied152-byte MMC1 bootstrap, exact code clone throughC097 across all8 PRG16KiB banks. Only actual observed copy has natural runtime claim; clones are Static with explicit execution views.
- R01-L02 (verified): CHR separate image storage with coherent planar tile samples per4KiB bank; header and vector data separately bounded.
- R01-L03 (verified structural): generic scene data physical180A8..1BC20 after copiedRTS, repeated tile-index/attribute-like domains and1024-byte repetition; detailed schema/consumer unresolved, not required for genericData. Later mixed tail remains unknown. Inspected every512-byte slice and boundaries (bank12-13-inspection.json).
- R01-L04 (verified): menu cursor0770 domain0..4 (cmp5); Select cycles, Start chooses; map piece bitfield0766==0F unlocks final destination. Tested artificial town/countryside/road with movement/jump/action frames. Hotel initially attempted too early during forced-cursor movement; corrected settled-cursor attempt in progress. Not a rejection of hotel route.
- R01-L05 (ready for redirect): physical1C132..1C146 ten-word mode handler table C122..C136, bounded by direct branch targetC136 and coherent targets in effective bank4/5. Modes0,2,3,9 observed. Static branch extensions inspected in static-extension-inspection.json (229 bytes before final observations).
- R01-L06 (ready for redirect): pending transition RAM0471 consumed atC443..C53F. Values50/51 select modes8/5; other nonnegative values become room37 and initialize room state. Current-room contracts, boss rooms and ending route need consumer/room-table tracing. Text congrats consumer is bank10 nearCPU9A20..9A51, textbase9A51 (physical15A61), sets pending51 after timer. This gives a concrete ending-entry research target without arbitraryPC forcing.

## Round01 final outcome

ROM classification: 60.75% (159272 / 262160 bytes classified; 102888 bytes unknown).

| PRG8K bank | Code | Data | Unknown |
|---:|---:|---:|---:|
|0|680|0|7512|
|1|214|6|7972|
|2|310|0|7882|
|3|241|6|7945|
|4|164|119|7909|
|5|2530|6|5656|
|6|480|0|7712|
|7|0|617|7575|
|8|415|464|7313|
|9|36|6|8150|
|10|708|222|7262|
|11|0|6|8186|
|12|152|8040|0|
|13|0|7190|1002|
|14|3506|20|4666|
|15|2040|6|6146|

CHR4K0–31 each4096 image/0 unknown; header16 data. Counts and exact gap complement: round01/counts-final.json and round01/unknown-final.json. Final verification: round01-disassembly-verification.json (byte-identical).

- R01-L05 verified: mode handler pointer data annotated; coherent connected static branch extensions added (100 additional bytes after final observations; earlier candidate229-byte batch overlapped later observations). Sources static-extension-inspection.json and remaining-static-initial.json.
- R01-L06 partial: pending0471 room initialization contract verified by room23 shortcut. Candidate claim “room23 is final hotel roof because hotel starts18 and countryside starts24” rejected by actual initialized cavern frame (room23-ready.ppm); this falsifies contiguous-room-group premise only, not the transition contract or other roof/ending hypotheses. Retrying room23 unchanged to seek hotel roof is unproductive. Trace room dispatch/object-state callbacks to determine terminal trigger; bank10 renderer99F1..9A50 and message9A51..9AEA independently prove ending structure, not caller selection.
- R01-L07 verified static: renderer physical15A01..15A61 and154-byte stream15A61..15AFB. Consumer initializes PPUDATA address from command pairs, translates glyphs/spaces, terminates atFF and timer writes0471=51. Complete coherent contract and bounds; real caller remains unknown. ending-renderer-inspection.json.
- R01-L08 ready: residual banked code/data discovery. Use exact unknown complement, observed contexts, actual direct-call contracts and inline-data barriers; manual callee roots work around NES-001. Do not infer data from nonexecution or require natural gameplay for static roles. PRG banks contain mixed code/data even when dominated by maps; inspections atC0A8/100A8/140A8 found genuine code, so broad whole-bank data shortcuts are unsupported.

Scope: startup, menu, five area entrances and representative inputs plus one room shortcut and coherent static slices. No exhaustive rare interactions, no boss defeat and no ending visit; redirect has concrete room/caller/data questions. Natural later-stage reachability is not asserted from artificial patches. Runtime bridge environment termination was worked around with direct bounded RPC and persistent per-step logs; no missing trace is cited. Toolkit NES-001 is missing feature, not a blocker. Whole-ROM remains incomplete and current-source commentary pending.

## Round01 redirect combined research handoff
See analysis/round01-redirect-handoff.md and analysis/redirect/round01-contracts-20261127/result.md. Maps frozen159272 classified/102888 unknown. Proposed101901 additional bytes (25455 code/76446 data);987 provisional residual, not accepted classification. Updated R01-L06/L07/L08. Broad artificial terminal-message and interlevel portrait/dialog visits recorded; natural final route/boss identity unresolved. Coherent static actor/audio/scene/mode graphs and independent data avenues followed. No terminal exhaustion claim; AAFB mixed code/data contract review is an explicit remaining strongest inference method, not an unchanged arbitrary execution test.

## Same redirect AAFB continuation
Preserved prior101901-byte proposal. Added954 supported proposal bytes through frozen19-byte audio clone, localized3-byte transition,255-byte texture, connected audio ABI and independent typed object/player/menu/PPU contracts. Mixed text/clear-loop and nibble-glyph blocks split by consumer domains/endpoints. Combined102855 proposed bytes/33 provisional residual; no map changes. Current additive handoff analysis/round01-redirect-continuation-handoff.md, evidence analysis/redirect/round01-aafb-continuation-20261127. Remaining isolated RTS/JMP and transition insufficiency reviewed locally; arbitrary execution would not discriminate roles. Not a terminal exhaustion claim.

## Round02 disassembly completed — incomplete ROM

ROM classification: 99.99% (262127 / 262160 bytes classified; 33 bytes unknown).

Accepted102855 additional bytes:25978Code/76877Data. Total37454Code/93601Data/131072Image. Independent review corrected physical46C2..46C8 from proposed genericData to Static object-kind clear helper using0320/X-slot ABI, allocator/zero-empty consumer and exactRTS/neighbor boundary; preceding53 mask/ramp bytes remainData. Primary review: round02/review.md, object-clear-contract.md, primary-audit.json. All492 previous regions exactly preserved;310newCode+117newData regions=919total. All classified regions have evidence; all new code views bank-qualified. Static code is not runtime coverage.

|PRG8K bank|Code|Data|Unknown|
|---:|---:|---:|---:|
|0|815|7377|0|
|1|225|7966|1|
|2|6915|1274|3|
|3|7942|246|4|
|4|173|8018|1|
|5|4274|3913|5|
|6|1102|7090|0|
|7|0|8192|0|
|8|946|7246|0|
|9|36|8156|0|
|10|1803|6389|0|
|11|0|8192|0|
|12|152|8040|0|
|13|0|8192|0|
|14|6879|1312|1|
|15|6192|1982|18|

Header16Data; CHR4K0–31 each4096Image/0Unknown. Full exact counts and14-gap33-byte complement: round02/counts-final.json and unknown-final.json. Residuals:6 isolatedRTS bytes,8 isolatedJMP instructions,3-byte AAFB transition; code/data interpretation remains materially ambiguous, not merely unexecuted.

Execution evidence reused208 newly accepted physical instruction starts/457bytes from saved artificial ending/interlevel/scene contexts, independently matched by physical/CPU/bank and positive hits; no unchanged experiments repeated. Prior4666 unique physical starts plus208=4874 supported physical starts across retained natural/artificial records. No new gameplay visit/boss/natural ending claim. Saved representative five areas, cavern shortcut, interlevel dialog and congrats overlay remain valid; proper ending initialization/natural progression unresolved.

Fresh checkpoint maps/round02-disassembly.json; generated/round02-disassembly/game.asm; analysis/round02-disassembly-verification.json. map.validate passed and generated rebuild byte-identical SHA57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0; mapSHA40f409c4d6ffbb214e65b030702e048faf9ee369decfc79a1caeddf997063d85. maps/current.json and analysis/state.json match. Original commentary/source/game.asm,symbols.inc and verification hashes preserved (round02/final-identities.json). Current-source commentary was complete for prior checkpoint; new102855bytes await full current-source review, so readability is not asserted for expanded source.

Lead R01-L08 verified supported batch with correction/history; R01-L06 retains natural ending/boss uncertainty; R01-L07 existing renderer retained. One substantive pass complete; next full current-source commentary then redirect residual/rejection review. No terminal exhaustion claim. Toolkit0confirmed bugs/0suspected bugs/1missing feature NES-001, nonblocking, no new issue; see toolkit-issues.md. No ROM/toolkit/commentary edits, cleanup, archive or publication.

## Round02 redirect contract review
Six-byte interleaved player veneer proposal R02-L01; source-produced6A boss/defeat and initialized1C cave68 boss/action evidence. Proper ending blocked by missing valid final arena stream/collision initialization; bounded gate/checkpoint/exit tests saved. All other currently actionable residual methods closed on scoped evidence. See analysis/redirect/round02-contract-review-20261127/result.md and rejection-review.md; handoff analysis/round02-redirect-handoff.md.


## Round03 disassembly — incomplete

ROM classification: 99.99% (262133 / 262160 bytes classified; 27 bytes unknown).

Exact percentage 99.98970094598718%. Accepted6StaticCode bytes R02-L01 after independent anchored four-veneer review (round03/review.md; primary-decode.json). Prior919regions preserved exactly;921total. Total37460Code/93601Data/131072Image. All classified regions have evidence; new code views [unknown,unknown,14,15]. No observed/natural entry claim. Execution coverage unchanged by these Static annotations; prior4874 supported physical instruction starts plus redirect artificial boss evidence remain separate from structural coverage.

|PRG8K bank|Code|Data|Unknown|
|---:|---:|---:|---:|
|0|815|7377|0|
|1|225|7966|1|
|2|6915|1274|3|
|3|7942|246|4|
|4|173|8018|1|
|5|4274|3913|5|
|6|1102|7090|0|
|7|0|8192|0|
|8|946|7246|0|
|9|36|8156|0|
|10|1803|6389|0|
|11|0|8192|0|
|12|152|8040|0|
|13|0|8192|0|
|14|6879|1312|1|
|15|6198|1982|12|

Header16Data; CHR4K0–31 each4096Image/0Unknown. Exact counts/complement round03/counts-final.json and unknown-final.json:27unknown/12intervals. Remaining isolated returns/transfers and AAFB transition retain scoped uncertainty in redirect/round02-contract-review-20261127/rejection-review.md; no unchanged failed experiments replayed. Completed boss/progression evidence reused; proper ending remains unproved.

map.validate passed; fresh maps/round03-disassembly.json and generated/round03-disassembly verified byte-identical by round03-disassembly-verification.json. Map/state SHA f58e771c9394b3637817b88866b524a97a54e20b840b01e59eea09a0219019a4. ROM SHA unchanged57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0. All commentary files hash-preserved (round03/final-identities.json);933entry/870unit prior readability retained but new6bytes require commentary update. Final editorial audit pending. Toolkit0confirmed/0suspected/1existing nonblocking missing featureNES-001 (toolkit-issues.md), no new issue. No ROM/toolkit/commentary edits, archive,cleanup or publication. Handoff round03-disassembly-handoff.md; next full current-source commentary.

## Round03 residual redirect — terminal recommendation
No new supported classification proposal. Exact 27-byte complement and current-neighbor/primary rejection review: analysis/redirect/round03-residual-review-20261127/rejection-review.md. Accepted interleaved veneers were removed from residual ledger. Existing sound rejection scope retained after evidence-policy comparison with audio/object-clear/transfer contracts. R01-L06 stale ready status reconciled with completed recipe/exhausted supported ending methods; history preserved. No new gameplay replay; terminal incomplete recommendation awaits coordinator inspection, not ROM completion. Full handoff: analysis/round03-redirect-handoff.md.

Round03 coordinator correction reopened SAME phase: overlooked established125472 JMP materially changes local transfer evidence at125478. Additive review/primary/proposal in analysis/redirect/round03-transfer-continuation-20261127/ supports R03-L01 three Static bytes for independent disassembly. Earlier terminal record retained but superseded. Related smaller cluster investigated consistently; no further supported proposal. No unchanged experiment replay.


## Round03 disassembly — incomplete

ROM classification: 99.99% (262136 / 262160 bytes classified; 24 bytes unknown).

Exact percentage 99.99084528532194%. Accepted3StaticCode bytes R03-L01 after independent anchored three-transfer review (round04/review.md; primary-decode.json). Prior921regions preserved exactly;922total. Total37463Code/93601Data/131072Image. All classified regions have evidence; new code views [unknown,unknown,14,15]. No observed/natural entry claim. Execution coverage unchanged by these Static annotations; prior4874 supported physical instruction starts plus redirect artificial boss evidence remain separate from structural coverage.

|PRG8K bank|Code|Data|Unknown|
|---:|---:|---:|---:|
|0|815|7377|0|
|1|225|7966|1|
|2|6915|1274|3|
|3|7942|246|4|
|4|173|8018|1|
|5|4274|3913|5|
|6|1102|7090|0|
|7|0|8192|0|
|8|946|7246|0|
|9|36|8156|0|
|10|1803|6389|0|
|11|0|8192|0|
|12|152|8040|0|
|13|0|8192|0|
|14|6879|1312|1|
|15|6201|1982|9|

Header16Data; CHR4K0–31 each4096Image/0Unknown. Exact counts/complement round04/counts-final.json and unknown-final.json:24unknown/11intervals. Remaining isolated returns/transfers and AAFB transition retain scoped uncertainty in redirect/round02-contract-review-20261127/rejection-review.md; no unchanged failed experiments replayed. Completed boss/progression evidence reused; proper ending remains unproved.

map.validate passed; fresh maps/round04-disassembly.json and generated/round04-disassembly verified byte-identical by round04-disassembly-verification.json. Map/state SHA 7cb50775f9bd458e95d9471e3b99a5bef7392e749ee29fc18272d5e18918bd6b. ROM SHA unchanged57dbc3139488f3edc9510b25220c03ac17a52d5a5478b312b10cf239013d86b0. All commentary files hash-preserved (round04/final-identities.json);933entry/872unit prior readability retained but new3bytes require commentary update. Final editorial audit pending. Toolkit0confirmed/0suspected/1existing nonblocking missing featureNES-001 (toolkit-issues.md), no new issue. No ROM/toolkit/commentary edits, archive,cleanup or publication. Handoff round04-disassembly-handoff.md; next full current-source commentary.

## Final terminal disposition
Workflow terminal incomplete accepted after coordinator primary-evidence review and autonomous EA16 correction. Current262136/262160classified (99.99%);24unknown11intervals, no readylead/interrupted frontier. Full current-source commentary/finaleditorial933entries/873units and byteidentity/store/map verification passed. Prior counts/rejections above are historical, superseded only where explicitly corrected. Final conclusions, residuals, scope and reopening criteria: terminal-handoff.md, completion-audit.md and coordinator-audit.md. Proper ending remains unproved; representative artificial bosses/area actions and exact unsuccessful shortcuts are preserved. No archive/cleanup/publish.
