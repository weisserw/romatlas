# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round01 disassembly — pass-001-disassembly, incomplete

ROM classification: 75.62% (198239 / 262160 bytes classified; 63921 bytes unknown).

17,369 Code (9,625 Observed;7,744 Static),49,798 Data,131,072 Image. Header16; PRG/CHR per-bank counts and exact evidence-backed totals are [final-counts](evidence/final-counts.json) and [progress](progress.md). 883 annotated regions, all carry evidence; explicit bank-aware views on code. 5,610 distinct retained ROM instruction starts;2RAM starts separately, never attributed to ROM upload. Natural title/menu/story/USA dojo; artificial China/Japan/Italy/Egypt/finalroom/ending narrative. Credits/finalboss mechanics unresolved.

Lead outcomes persisted in [leads](leads.json): L01 data/header/CHR verified;L02 wrong-game guide/$19 rejected;L03 F6 completion rejected;L04 wrongbank stage init superseded byL05 corrected12/13 contract verified;L06 ending35bit0 verified artificially. Concrete next questions Q01 bank-aware dispatch/object contracts,Q02 bank11audio records,Q03 neighboring tables after forced conditional branches,Q04 boss/ending timers. Details/routes/screens in [scenarios](scenarios.json), sources/uncertainty in [gameplay](gameplay.md). Do not repeat failed unchanged recipes; v2 explicitly corrects effective bank precondition.

Positive generic-data evidence: pointer/record/tile-coordinate repetitions, full-byte visual review and boundary marker consistency in banks0-3/6-7; no conflicting code in expanded6942-root closure, no data-barrier diagnostic. Consumers/nearby fixed data paths inspected; exact semantic partitions unresolved and not asserted. Mixed/ambiguous banks remain unknown. Static conditional-fallthrough errors localized in [review](evidence/final-static-review.md),4newcandidatebytes excluded. Code roles are independent of natural reachability.

Baseline established once; all intermediate checkpoints preserved. Final [verification](pass-001-disassembly-verification.json) confirms byte-identical ca65/ld65 assembly, mapSHA58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee; inputSHA unchanged. Explicit map/state save/validate/export succeeded. Current-source commentary still required. This is one easy-gain phase handoff, not terminal method exhaustion or game completion. [Toolkit report](toolkit-issues.md): no toolkit issues found; no edits. Own helper/lifecycle interruptions corrected with durable evidence and historical records retained. No cleanup/publishing performed.

## Round01 redirect — ready combined batch, unaccepted

See round01-redirect-handoff.md and redirect/round01-20261204-a/proposal.json. R01-Q01..Q04 ready after connected dispatch, mapper/stack, audio, geometry, residual helper and runtime ending/boss investigations. Proposed63874unknownbytes,0accepted,47localized ambiguousbytes retained. Primary evidence distinguishes structuralStatic contracts from observed runtime fetches; bank/CPU views explicit. Corrected highinitializer count2, audio command30, audioFFtail213+identity, actualvectorsFF5F/FF84/E173, and acceptedinstructionroot coverage, with prior attempts preserved. No terminal exhaustion claim; next independent disassembly verifies batch. No toolkit issues found.

## Round02 disassembly — verified combined batch, incomplete

ROM classification: 99.98% (262113 / 262160 bytes classified; 47 bytes unknown).

Q01..Q04verified independently:27250Code+36624Data newlyStatic; cumulativeCode44619/Data86422/Image131072,Observed9625/Static252488. [Primary structural review](round02-review/structural-review.md) explains dispatchselector,ordinary/specialstackreturn,MMC3mode,effectivebank,IRQandData contracts. [Freshdecodeaudit](round02-review/decode-audit.json) checks13056instructions/318ranges/320views; [direct-byteconsumerchecks](round02-review/structure-audit.json) preserve correctedvectors/highstage2entries/audioidentity and zero directcontroltoData/Unknown. Parsedconsumergraphreproduced; no unchangedgameplayreplay. Broadsavedending/finalformscenarios retained, naturaldefeat unclaimed.

47bytes/13intervals exactly retained per [residuals](redirect/round01-20261204-a/final-residual.json); no universalcaller/semanticsprerequisite, localizedCode/Dataambiguities persist. [Counts](round02-review/final-counts.json) include perbank/provenance andexactunknowns; [freshverification](pass-002-disassembly-verification.json) byte_identical=true,mapSHAa534ea3e68e51f20215654709f17325300179427791a39b00c349139cc2aaa14,ROMunchanged. Save/export/validate complete. Priorcommentary untouched; newsource needscommentary/finaleditorial. No toolkit issues found; [report](toolkit-issues.md). No toolkit/inputedits/archive/publication/deletion. Exactnextphase compacthandoff round02-disassembly-handoff.md; no terminalexhaustion claim.

## Round03 disassembly complete — pass-003-disassembly, incomplete

ROM classification: 99.99% (262143 / 262160 bytes classified; 17 bytes unknown).

Independent role review accepted R02-Q01 17Code, Q02 6Code, Q03 7Data through four map.annotate calls, all Static. Total Code44642, Data86429, Image131072; 1384 regions. Provenance Observed9625, Static252518; execution coverage unchanged, no new natural selection asserted. [Review](round03-review/structural-review.md), [fresh primary decode audit](round03-review/decode-audit.json), [annotations](round03-review/annotation-results.json), [counts/exact residual](round03-review/final-counts.json). Field/carry joins, balanced same-mask calls, actual NMI latch readers, independent finite selector domains and exact boundaries reviewed separately from reachability. Existing annotations/views/provenance all preserved.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7009 | 1180 | 3 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4678 | 3 |
| 9 | 6527 | 1663 | 2 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1952 | 2 |
| 15 | 6884 | 1301 | 7 |

Header16Data; all16CHR8KiB banks each8192Image/0Unknown.17Unknown bytes/10intervals exactly match [localized dispositions](redirect/round02-20261204-a/residual-if-accepted.json). R02-Q04 remains blocked on NES-001; existing overlapping interior entries remain intact. [Toolkit report](toolkit-issues.md): one missing feature, zero confirmed/suspected bugs; faithful overlapping representation blocks only2bytes. No toolkit edit.

map.validate/save/export succeeded. [Fresh verification](pass-003-disassembly-verification.json) byte_identical=true, mapSHA5cf47332bf3103ad388859b8ac3241fc60cd3208d7bb9d2934cee7bedf1ea2ef; ROMSHA6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e unchanged. Currentmap equals freshcheckpoint map. Broad saved gameplay/later-stage/final-form/TheEnd evidence and reproducible recipes in scenarios.json reused; no useful new question warrants unchanged replay. No new runtime patch. Prior commentary/source/constants preserved unchanged; newly classified source requires commentary and eventual final editorial audit. No commentary preparation, archive, publication, deletion/cleanup or baseline overwrite. Disk28GiBfree, scratch96KiB. This is one completed easy-gain pass, not terminal exhaustion or ROM completion. Compact handoff [round03-disassembly-handoff.md](round03-disassembly-handoff.md).

Round03 redirect: /root/romatlas-batch/6a10a2ec6dfc612f2e3b139f12623ac6bf0c1043710c9a56794719cc59f0d32e/workspace/analysis/redirect/round03-20261204-a/findings.md reviews exact residuals and materially reopens bare8A58 JMP using independently branch-selected neighboring full6byte motion-tail phrase, not caller availability. R03-Q01 ready3StaticCode in proposal.json;0accepted. Other avenues assessed with actual countercontract limits; no additional positive proof. Current17Unknown, predicted14ifaccepted;2NES001 separate. No unchanged replay, map/source/toolkit/ROM edits.

## Round04 disassembly complete — pass-004-disassembly, incomplete

ROM classification: 99.99% (262146 / 262160 bytes classified; 14 bytes unknown).

R03-Q01 verified:3StaticCode bytes physical35432..35435, CPU8A58..8A5B banks[4,5,14,15]. Fresh both ordered pairs, independent BNE selecting second tail, shared object motion/ordinary stack and exact following array boundary support duplicate motion-tail structure. Actual entry/natural reachability remains unknown; execution coverage unchanged. [Independent review](round04-review/structural-review.md), [fresh decodes](round04-review/decoded.txt), [annotation](round04-review/annotation-results.json), [exact counts/residuals](round04-review/final-counts.json). All prior regions/views/provenance preserved. Totals Code44645, Data86429, Image131072; 1385 regions, Observed9625/Static252521 bytes.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7012 | 1180 | 0 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4678 | 3 |
| 9 | 6527 | 1663 | 2 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1952 | 2 |
| 15 | 6884 | 1301 | 7 |

Header16Data; each of16CHR8KiB banks8192Image/0Unknown.14Unknown/9intervals match [residual dispositions](redirect/round03-20261204-a/residual-if-accepted.json). Two overlapping80prefix bytes remain blocked by existing NES-001; other12bytes retain structural ambiguity, not representation blockers. [Toolkit report](toolkit-issues.md): one existing missing feature, zero confirmed/suspected bugs, no new issues or toolkit edits.

map.validate/save/export passed; [fresh checkpoint verification](pass-004-disassembly-verification.json) byte_identical=true; mapSHA8b52b0a89c9843f5e77be799f54811b776afff27b0d6f9ea0d45420b948bf1c0. ROM unchanged. Prior commentary/source and constants hash-checked unchanged; commentary now requires new3byte atom and full current-source review, final editorial pending. Broad saved progression including artificial later levels/final forms/TheEnd reviewed and reused; no new useful runtime question, no replay or patch. One bounded disassembly pass complete; no terminal exhaustion decision. Disk28GiBfree/scratch96KiB; no cleanup, archive, publication or baseline overwrite. [Compact handoff](round04-disassembly-handoff.md).

## Round04 redirect — ready reset clauses, unaccepted

R04-Q01 proposes6StaticCode in separatelyreviewableE316/FFF7 subclaims. [Findings](redirect/round04-20261204-a/findings.md) correct prior universal proofbenchmark and separate structuralrole from EF98 actualreturn. [Proposal](redirect/round04-20261204-a/proposal.json), [remaining-residual review](redirect/round04-20261204-a/rejection-review.md), [current exact complement](redirect/round04-20261204-a/residual.json). Current14Unknown/9intervals; proposed6/accepted0; predicted8unknown if bothaccepted. TwoNES001bytes representationblocked distinct from six predictedstructuralbytes. No terminalexhaustion or ROMcompletion claim. Readabilitycomplete; finaleditorialpending. No map/source/toolkit/ROM edits or unchangedruntime replay.

## Round05 disassembly complete — pass-005-disassembly, incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

R04-Q01 independently verified both subclaims,6 Static Code bytes: E316 physical[123686,123689) ending-call/reboot clause; FFF7 physical[131079,131082) separately bounded footer reset trampoline. Both JMP FF84, banks[12,13,14,15]. Fresh reset/boot review confirms SP reset discards old frame and initializes boot; separate accepted-call/next-entry and debug-scalar/hardware-vector boundaries establish exact claims. Literal tagged reset metadata considered, lacking local format support against combined code constraints. EF98 remains nonreturning; no actual entry, natural reboot or vector route through FFF7 asserted. [Independent review](round05-review/structural-review.md), [fresh primary decode](round05-review/decoded.txt), [annotations](round05-review/annotation-results.json), [exact counts](round05-review/final-counts.json). Prior regions/views/provenance preserved. Code44651/Data86429/Image131072; 1387regions; Observed9625/Static252527.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7012 | 1180 | 0 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4678 | 3 |
| 9 | 6527 | 1663 | 2 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1952 | 2 |
| 15 | 6890 | 1301 | 1 |

Header16Data;16CHR8KiB banks each8192Image/0Unknown. Remaining8Unknown/7intervals equal [predicted exact complement](redirect/round04-20261204-a/residual-if-accepted.json): six structural ambiguities plus two NES-001 prefixes. Localized [residual rejection review](redirect/round04-20261204-a/rejection-review.md) reused without expanding negative results. Existing interior entries retained. [Toolkit issues](toolkit-issues.md): existing NES-001 missing feature, zero confirmed/suspected bugs, no new issues or toolkit edits.

map.validate/save/export passed, [fresh checkpoint](pass-005-disassembly-verification.json) byte_identical=true, mapSHA 45e75dd788df12c61e82d395cfda7b34851eabb93e4313c9ba5bb008ab256f24. All prior commentary files and ROM hash-checked unchanged. Broad saved later-level/final-form/TheEnd progression reused; connected boot/ending code already classified, no useful changed runtime question, no replay/patch. One bounded pass complete, no terminal exhaustion or ROM completion claim. Prior commentary readability complete but new6bytes require next full current-source commentary; final editorial pending. Disk28GiBfree/scratch96KiB; no deletion/cleanup, archive, publication or baseline overwrite. [Compact handoff](round05-disassembly-handoff.md).

Classification remains INCOMPLETE: 100.00% is rounding of 99.99694842844065%, not completion; 8 bytes remain Unknown.

## Round05 redirect
Primary-artifact and present-source review localized FF/BRK negative contracts and compared singleton/generic-data alternatives against accepted static clauses. No new useful inference/test or ready proposal. Exact residual and formal terminal rejection review in redirect/round05-20261204-a/. Six ambiguous bytes plus two NES-001 blocked prefixes, eight total. No unchanged replay or unknown sweep. Terminal incomplete subject to coordinator review; resumable if role constraints or overlap representation change.

## Explicit user-authorized residual fallback — pass-006-manual-fallback

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This classification accounting includes 8 bytes of explicitly authorized Manual generic Data, not newly evidence-backed structural conclusions. Prior 262152 evidence-backed bytes and every existing region/view/provenance remain unchanged. Before mutation, exact internal complement was verified as 8 bytes in 7 intervals, within the user's <=10-byte limit: [67031,67032), [73570,73571), [73667,73668), [77164,77166), [116290,116291), [118013,118014), [123263,123264). User authorized only this complement as generic Data with Manual provenance and unknown meaning. No code/data ambiguity was resolved by new evidence; no semantic role or natural reachability is claimed. Prior six structural ambiguities and two NES-001 overlapping-prefix interpretations remain historically valid, with existing interior entries preserved. NES-001 remains an unfixed missing feature; fallback classification does not repair overlapping-code representation. Reused prior bounded investigation/rejection reviews, without new research or runtime activity.

| PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 7012 | 1180 | 0 |
| 5 | 5090 | 3102 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 |
| 8 | 3511 | 4681 | 0 |
| 9 | 6527 | 1665 | 0 |
| 10 | 2220 | 5972 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5686 | 2506 | 0 |
| 13 | 1477 | 6715 | 0 |
| 14 | 6238 | 1954 | 0 |
| 15 | 6890 | 1302 | 0 |

Totals: Code 44651, Data 86437, Image 131072; provenance Observed 9625, Static 252527, Manual 8. Header16Data and each of16CHR8KiB banks8192Image, zero unknown. Exact before/after counts and annotations: analysis/manual-fallback/before.json, final-counts.json, annotation-results.json. map.validate/save/export passed; fresh pass-006-manual-fallback checkpoint byte_identical=true, mapSHA 51327b49204a66c25660f10413b6c7311855aa98797660724601b9971c68b8d0; current map byte-equals checkpoint map. ROM hash unchanged; all prior regions and prior commentary hash-checked unchanged. No new toolkit issues or edits; existing report analysis/toolkit-issues.md retained.

This pass completes the authorized fallback classification; it does not establish evidence-backed non-code identity for the eight fallback bytes. Prior evidence-only classification remains 262152/262160. New fallback source requires a separate commentary/readability review and editorial acceptance before final completion accounting. Separate commentary was not performed. All prior history/checkpoints retained; no archive, publication, deletion or cleanup. Disk checked before work:28GiB free; scratch96KiB. Compact next-phase handoff: analysis/manual-fallback-handoff.md.
