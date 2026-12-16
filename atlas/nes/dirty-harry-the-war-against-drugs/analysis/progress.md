# Disassembly progress

Round 001 disassembly FINISHED; ROM incomplete. Exactly one disassembly pass. Next phase: full current-source commentary, then redirect; no terminal exhaustion claim.

ROM classification: 77.46% (304607 / 393232 bytes classified; 88625 bytes unknown).

Code 16012 bytes; data/image/header 288595 bytes. 1,747 regions, all carry evidence, 20 semantic/structural labels. Provenance byte counts: {'Observed': 10332, 'Static': 294275}. Structural classification and reachability are separate: artificial password sample fetches are accepted execution evidence only for those edited scenarios, not natural reachability. Static successors/direct-call callees remain Static.

Verified checkpoint: [maps/pass-001.json](../maps/pass-001.json), [generated/pass-001](../generated/pass-001/), [pass-001-verification.json](pass-001-verification.json). Map validation and full ca65/ld65 byte-identical rebuild passed. Baseline independently verified in baseline-verification.json. Input SHA-256 unchanged: e667b9dc03006f44b3b3ec3201d95fe4f4c3dd98bcf0510cafd7af50636663be.

Evidence: round-001/rpc.jsonl, broad-discovery.json, direct-call-extensions.json, code-blocks.json, direct-call-annotations.json, data-annotations.json, pcm-consumer.json. Exact unknown complement: round-001/unknown-complement.json (463 intervals); machine counts round-001/counts.json and bank-counts.json.

Gameplay: startup/credits/password menu and level1 combat natural; later docks and island levels visited through supported password-buffer edits. Final-level right180/up30/release90 reached building wall but no boss/ending. Inventory Select attempt did not open inventory. Detailed milestones, presses/releases/budgets, exact patches, captures and snapshots in scenarios.json and gameplay.md. Initial legacy button/pressed requests through frame988 were ignored; corrected NES buttons arrays thereafter. Do not reuse ineffective early Start route as evidence.

Execution metric separately: final trace has 4,683 distinct physical opcode offsets; toolkit reports 6,610 aggregate address keys and9,331 contextual roots, 3,851,426 fetched instruction events. Only365 sampled frames traced (zero retained detail; aggregate_dropped0), intervening progression mostly untraced. Trace detail dropped29,432,713 by intentional zero capacity, bounded aggregates preserved. Execution coverage is not whole-ROM classification.

Lead outcomes: R001-PASSWORD verified both later-stage transitions; R001-CALLS verified91 direct-call root contexts adding1,607 static bytes; R001-DATA verified288,595 data/image bytes. No alignment conflicts among broad discovered candidates. Exact stage index$0526 supported by password checker; final completion task and room/checkpoint contract unresolved. Concrete redirect recipes in leads.json. Remaining record/script banks, audio extent semantics and fixed-bank inline scheduler parameters need connected investigation. Generated source has structural evidence but has not received current-source commentary/readability review.

Toolkit report: [toolkit-issues.md](toolkit-issues.md), one confirmed documentation/validation issue NES-001, zero suspected bugs, zero separate missing features, no blockers. Configured toolkit commit b127694a7a1daadb770b659b52373db7846e05ff. No toolkit edits. Local evidence111MiB, disk29GiB free at final check; no evidence/scratch cleanup performed.

| Bank | Code | Data | Unknown |
| --- | ---: | ---: | ---: |
| Header | 0 | 16 | 0 |
| PRG00 | 0 | 8192 | 0 |
| PRG01 | 0 | 8192 | 0 |
| PRG02 | 0 | 8192 | 0 |
| PRG03 | 0 | 8192 | 0 |
| PRG04 | 0 | 2080 | 6112 |
| PRG05 | 0 | 611 | 7581 |
| PRG06 | 2174 | 0 | 6018 |
| PRG07 | 0 | 766 | 7426 |
| PRG08 | 1979 | 0 | 6213 |
| PRG09 | 807 | 68 | 7317 |
| PRG10 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 273 | 1174 | 6745 |
| PRG13 | 745 | 2382 | 5065 |
| PRG14 | 0 | 718 | 7474 |
| PRG15 | 0 | 1797 | 6395 |
| PRG16 | 0 | 8192 | 0 |
| PRG17 | 0 | 8192 | 0 |
| PRG18 | 0 | 8192 | 0 |
| PRG19 | 0 | 8192 | 0 |
| PRG20 | 0 | 8192 | 0 |
| PRG21 | 0 | 8192 | 0 |
| PRG22 | 0 | 8192 | 0 |
| PRG23 | 0 | 8192 | 0 |
| PRG24 | 0 | 8192 | 0 |
| PRG25 | 0 | 8192 | 0 |
| PRG26 | 0 | 8192 | 0 |
| PRG27 | 0 | 8192 | 0 |
| PRG28 | 0 | 400 | 7792 |
| PRG29 | 5103 | 0 | 3089 |
| PRG30 | 1861 | 0 | 6331 |
| PRG31 | 3070 | 55 | 5067 |
| CHR00 | 0 | 8192 | 0 |
| CHR01 | 0 | 8192 | 0 |
| CHR02 | 0 | 8192 | 0 |
| CHR03 | 0 | 8192 | 0 |
| CHR04 | 0 | 8192 | 0 |
| CHR05 | 0 | 8192 | 0 |
| CHR06 | 0 | 8192 | 0 |
| CHR07 | 0 | 8192 | 0 |
| CHR08 | 0 | 8192 | 0 |
| CHR09 | 0 | 8192 | 0 |
| CHR10 | 0 | 8192 | 0 |
| CHR11 | 0 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 |

## Round001 commentary — active
Phase commentary, input pass-001 (77.46%,16012 code bytes). Prepared commentary/ with frozen baseline and initial byte-identical verification. Reviewed emitted code inventory; draft semantic units for physical banks6,8,9,12,13 in analysis/commentary-round-001/edit.py, not yet applied. Remaining: bank29–31 units, all source transformations/field symbols/data and unknown notes, review credit, fresh verification and reading-after. No redirect/disassembly/toolkit change. Full readability gate pending.

Commentary batch1 applied: all emitted source has role/uncertainty explanations (163 units/7147 instructions), 258 established RAM/hardware aliases and local notes on every raw interval. Byte-identical application verification passed; final polish, source-location refresh, uncertainty record and reading-after remain before successful handoff.

## Round001 commentary — successful current-source handoff
Input maps/pass-001.json / analysis/state.json; output commentary/source/game.asm, review.json, uncertainties.md, reading-after.asm; handoff analysis/handoff-commentary-round-001.md. Full current-source readability completed across all2,210 partition regions,16,012 code bytes/7,147 instructions,163 code units and20 named data structures. All classified data and463 unknown intervals carry local notes; no unread current-source ranges remain. Semantic questions remain localized and classification is unchanged (304607/393232,77.46%;88625 unknown).

Fresh commentary/verification.json: byte_identical=true; source SHA25679172499526ccb2a4a350a1c0b617b7b09a8fe0a74ccabf4430d42e3e4188472. reading-after.asm refreshed. maps/current.json equals commentary/baseline.json; input hash unchanged. Final editorial audit remains pending, separate from commentary and whole-ROM classification. New redirect question: accepted isolated BRK CPU$d022 physical$3d032 adjacent to world-event table; inspect primary root/bounds before any correction. Existing completion-task/room-transition and residual data leads retained. Toolkit: NES-001 confirmed docs/input-validation issue, no blocker/new issue; analysis/toolkit-issues.md unchanged. No toolkit edits or cleanup/publication/archive.

Redirect round001 active: evidence/frontier in redirect/round001-contracts/frontier.md; current checkpoint pass-001 unchanged. Investigating scheduler/completion inline-word contract, accepted$d022 BRK conflict with event offset table, and independent residual data. Research only; no classification changes.

Redirect round001 complete, productive ready batch: analysis/handoff-redirect-round-001.md; leads updated with stable history. Proposals86,267 unknown bytes (25,908 code/60,359 non-code), plus1 static BRK correction; accepted0. Current checkpoint/classification unchanged304607/393232,88,625 unknown. Exact complement/dispositions and package validation in redirect/round001-contracts/. Connected fixed/service/milestone closure, actor6/7/8/9/15 continuations, sound context correction, practical generic-data inspection and source-supported artificial subarea/boss-system routes investigated. Rejected constant-sound-bank graphs and failed stale-task shortcut preserved with localized corrections; ending not reached. Next independent disassembly, not terminal exhaustion.

Round002 disassembly active: independent proposal review; durable frontier analysis/disassembly-round-002/frontier.md. Input pass-001 unchanged.

## Round002 disassembly — complete single pass, ROM incomplete

ROM classification: 99.42% (390939 / 393232 bytes classified; 2293 bytes unknown).

Accepted86,267 proposal unknown bytes (25,908 code,60,359 noncode), plus65 supplemental unknown bytes (47 code,18 data). Corrected1 existing Static BRK byte to Data. Internal kinds:41,966 Code;217,727 Data;131,072 Image;174 Text. No proposal overlap/double count; net86,332 previously unknown bytes. Independent structural review, decoder/context identity audit, inline barriers, event consumer/sentinel correction and generic noncode rationale: [review](disassembly-round-002/structural-review.md), [decode results](disassembly-round-002/decode-review.json). All11,278 proposed instructions matched exact widths/text/physical context. Supplemental18 artificial actual roots plus1 Static successor; no natural reachability inference.

Accepted all sized proposal subsets after review. Excluded unsupported evidence: invalid constant-bank sound graphs and wrong-bank stale-task frozen shortcut; no wrong-bank roots annotated. Retained112 intervals/2,293 bytes with materially ambiguous small code/data boundaries, isolated returns/veneers and mixed fragments. Exact banked residual/counts in disassembly-round-002/counts.json. No supported ordinary continuation deferred outside this reviewed batch; indirect/mapper/inline barriers retained. R001 ready lead outcomes saved in leads.json.

Reused recorded external stages0/1/2, three interior routes, corrected rooftop opponent and targeted negative health/contact experiment; no unchanged long replay. Ending remains unvisited, unsupported stage2→3 not attempted. Existing gameplay/scenarios provenance retained. This is a productive easy-gain stop, not terminal exhaustion.

map.validate ok; maps/current.json = analysis/state.json = maps/pass-002.json SHA256 `4a8b85574fd5235ad0916511b79baf5588297f88f710147202a293da9dfd84bd`. Fresh generated/pass-002 rebuild byte_identical=true, ok=true (analysis/pass-002-verification.json). ROM SHA256 unchanged `e667b9dc03006f44b3b3ec3201d95fe4f4c3dd98bcf0510cafd7af50636663be`. Prior commentary/source untouched; new full current-source readability is pending separate commentary phase. Toolkit: no new toolkit issues found; existing NES-001 unchanged, no blocker (toolkit-issues.md). No toolkit edits, archive, publication, cleanup or agents. Disk29GiB free at review; evidence retained.

| Bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG00 | 0 | 8192 | 0 |
| PRG01 | 0 | 8192 | 0 |
| PRG02 | 0 | 8192 | 0 |
| PRG03 | 0 | 8192 | 0 |
| PRG04 | 0 | 8192 | 0 |
| PRG05 | 0 | 8192 | 0 |
| PRG06 | 4612 | 3499 | 81 |
| PRG07 | 4564 | 3620 | 8 |
| PRG08 | 5181 | 2950 | 61 |
| PRG09 | 5417 | 2732 | 43 |
| PRG10 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 310 | 7882 | 0 |
| PRG13 | 745 | 7447 | 0 |
| PRG14 | 0 | 8192 | 0 |
| PRG15 | 1192 | 6998 | 2 |
| PRG16 | 0 | 8192 | 0 |
| PRG17 | 0 | 8192 | 0 |
| PRG18 | 0 | 8192 | 0 |
| PRG19 | 0 | 8192 | 0 |
| PRG20 | 0 | 8192 | 0 |
| PRG21 | 0 | 8192 | 0 |
| PRG22 | 0 | 8192 | 0 |
| PRG23 | 0 | 8192 | 0 |
| PRG24 | 0 | 8192 | 0 |
| PRG25 | 0 | 8192 | 0 |
| PRG26 | 0 | 8192 | 0 |
| PRG27 | 0 | 8192 | 0 |
| PRG28 | 0 | 8192 | 0 |
| PRG29 | 7061 | 601 | 530 |
| PRG30 | 6843 | 889 | 460 |
| PRG31 | 6041 | 1043 | 1108 |
| CHR00 | 0 | 8192 | 0 |
| CHR01 | 0 | 8192 | 0 |
| CHR02 | 0 | 8192 | 0 |
| CHR03 | 0 | 8192 | 0 |
| CHR04 | 0 | 8192 | 0 |
| CHR05 | 0 | 8192 | 0 |
| CHR06 | 0 | 8192 | 0 |
| CHR07 | 0 | 8192 | 0 |
| CHR08 | 0 | 8192 | 0 |
| CHR09 | 0 | 8192 | 0 |
| CHR10 | 0 | 8192 | 0 |
| CHR11 | 0 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 |

## Round002 commentary started
Entire prior commentary preserved in analysis/round-002/commentary-pass-001 before fresh prep. Active durable frontier: analysis/commentary-round-002/frontier.md. Current-source readability ongoing; no completion claimed.

## Round002 commentary completed

Full current-source readability complete: all3411scaffold regions,18443instructions/41966code bytes,448code units and92data/text/image units. Preserved7146valid old instruction edits and20prior data reviews by physical identity, covered all25955new code bytes; entire previous commentary preserved at analysis/round-002/commentary-pass-001 before fresh prep. All generic data and2293unknown bytes locally described; no remaining readability ranges. Fresh byte-identical verify passed; source SHA25683406a1b7a53bc95bf3f5b9f6017fdef71ec0f8fe627ea598b84d888cd57c846; reading-after refreshed. Map/state/pass002 remain4a8b85574fd5235ad0916511b79baf5588297f88f710147202a293da9dfd84bd. ROM unchanged.

Corrections include four-byte sprite records/exact$ff sentinel, sound wrapper service29/restored12+13 context, old$d022 BRK/data boundary, affected old gap prose and honest scenario/ending provenance. New concrete redirect question: Static wrap-only decode PRG31$e198..$e1ad physical254376..254397 versus indexed world/flag records; exact primary consumer/graph/source in analysis/commentary-round-002/redirect-questions.md. Classification preserved; ending unvisited. Handoff analysis/handoff-commentary-round-002.md. Final editorial_audit pending, no audit executed. No new toolkit issues found; NES-001 unchanged/no blocker (toolkit-issues.md). No toolkit/structural edits, cleanup, publication or final archive; evidence remains local. Disk28GiB free.

## Round002 redirect active
Input pass002 unchanged; current-source readability complete. Active frontier analysis/redirect/round002-boundaries/frontier.md; exact2293byte/112interval complement frozen in input-counts.json. Investigating world-action wrap decode versus bounded records, then independent residual structural/entry/inline candidates. Research only; no map/source edits or terminal claim.

## Round002 redirect — productive combined handoff
Input checkpoint remains pass002 /4a8b85574fd5235ad0916511b79baf5588297f88f710147202a293da9dfd84bd, current390939classified/2293unknown. Investigated finite world-action table, corrected returning RemoveObject premise, all supported successor continuations, independent object siblings/PPU inline/direct/rectangle/selector contracts and practical numeric/pointer/sprite data. Combined proposals2276unknown bytes (1515Code/761Data), plus21existingCode→Data and2existingData→Code corrections; accepted0in redirect. If all independently accepted17unknownbytes/9fragments remain. Exact112interval ledger and evidence in redirect/round002-boundaries/,3ready leads in leads.json, handoff handoff-redirect-round-002.md. No terminal exhaustion claim. Existing readable source/fidelity verification reused unchanged; final editorial acceptance pending. No new toolkit issues; NES-001unchanged/no blocker. No runtime replay/toolkit/map/source edits, cleanup, publication or archive; all servers stopped.

## Disassembly round003 active
Single authorized pass reviewing round002 combined proposal against primary semantics and exact physical contexts. Durable frontier analysis/disassembly-round-003/frontier.md. No map changes yet; source retained unchanged.

## Disassembly round003 — single pass complete, ROM incomplete

ROM classification: 100.00% (393215 / 393232 bytes classified; 17 bytes unknown).

Accepted all2276 reviewed unknown proposal bytes:1515 Static Code/761 Static Data. Corrected21 old Code→Data world-action bytes and2 old Data→Code BPL displacement/RTS bytes. Internal kinds{'Data': 218507, 'Code': 43462, 'Unknown': 17, 'Text': 174, 'Image': 131072}. Fresh718-node exact decode, primary stack/mapper/finite-domain/boundary/noncode review at [structural review](disassembly-round-003/structural-review.md). No supplemental unsupported expansion.17unknown bytes/9fragments retain material code/data ambiguity; productive handoff, not terminal exhaustion.

map.validate ok, map/state/pass003 equal SHA2560f20e46fcfab8fae9797b3302c47533e7162f9244049b765fa1a9067552fe424; fresh generated/pass-003 byte-identical rebuild true (pass-003-verification.json). Input unchanged; prior commentary source unchanged SHA25683406a1b7a53bc95bf3f5b9f6017fdef71ec0f8fe627ea598b84d888cd57c846. Full new current-source commentary is pending, final editorial acceptance pending. Reused broad gameplay evidence; ending unvisited/no useful new recipe. Three R002 leads verified; historical rejections preserved. No new toolkit issues found; existing confirmed NES-001 documentation/input-validation issue unchanged, no blocker ([report](toolkit-issues.md)). No toolkit edits, cleanup, deletion, publication/archive or spawning. All serve processes stopped.

| Bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG00 | 0 | 8192 | 0 |
| PRG01 | 0 | 8192 | 0 |
| PRG02 | 0 | 8192 | 0 |
| PRG03 | 0 | 8192 | 0 |
| PRG04 | 0 | 8192 | 0 |
| PRG05 | 0 | 8192 | 0 |
| PRG06 | 4692 | 3500 | 0 |
| PRG07 | 4570 | 3622 | 0 |
| PRG08 | 5238 | 2951 | 3 |
| PRG09 | 5447 | 2745 | 0 |
| PRG10 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 310 | 7882 | 0 |
| PRG13 | 745 | 7447 | 0 |
| PRG14 | 0 | 8192 | 0 |
| PRG15 | 1192 | 6999 | 1 |
| PRG16 | 0 | 8192 | 0 |
| PRG17 | 0 | 8192 | 0 |
| PRG18 | 0 | 8192 | 0 |
| PRG19 | 0 | 8192 | 0 |
| PRG20 | 0 | 8192 | 0 |
| PRG21 | 0 | 8192 | 0 |
| PRG22 | 0 | 8192 | 0 |
| PRG23 | 0 | 8192 | 0 |
| PRG24 | 0 | 8192 | 0 |
| PRG25 | 0 | 8192 | 0 |
| PRG26 | 0 | 8192 | 0 |
| PRG27 | 0 | 8192 | 0 |
| PRG28 | 0 | 8192 | 0 |
| PRG29 | 7531 | 654 | 7 |
| PRG30 | 7102 | 1087 | 3 |
| PRG31 | 6635 | 1554 | 3 |
| CHR00 | 0 | 8192 | 0 |
| CHR01 | 0 | 8192 | 0 |
| CHR02 | 0 | 8192 | 0 |
| CHR03 | 0 | 8192 | 0 |
| CHR04 | 0 | 8192 | 0 |
| CHR05 | 0 | 8192 | 0 |
| CHR06 | 0 | 8192 | 0 |
| CHR07 | 0 | 8192 | 0 |
| CHR08 | 0 | 8192 | 0 |
| CHR09 | 0 | 8192 | 0 |
| CHR10 | 0 | 8192 | 0 |
| CHR11 | 0 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 |

## Round003 complete current-source readability

Preserved entire prior commentary at analysis/round-003/commentary before fresh preparation against pass003. Reused18432 exact physical instruction edits and539 valid prior units; added100 changed-code units for1517new instruction bytes (1515newCode +2boundaryCode). Reviewed all761newData and21correctedData bytes; all3453scaffold records/639semantic units reviewed, remaining readability0. Compound old routines retain review across their inline Data words. Finite world-action extent, normal RemoveObject return, mapper context invalidation, text/rectangle/selector contracts and PPU loop boundary are corrected/explained locally.17unknown bytes retain honest local notes and current uncertainties.

Fresh verify byte_identical=true/ok=true; reading copy refreshed. SourceSHA25631c4d9ef3324f04dbac2fe789e12448a6bacad571f1a18fab4c5a137527deabf. ROM unchanged; map/state0f20e46fcfab8fae9797b3302c47533e7162f9244049b765fa1a9067552fe424. Final editorial audit pending; classification INCOMPLETE despite rounded100.00%. No new toolkit issues found; existingNES-001 nonblocking. All writes done; see analysis/handoff-commentary-round-003.md and analysis/commentary-round-003/coverage.json.

## Redirect round003 — residual-contract review started
Checkpoint pass003 state0f20e46f,17unknown/9fragments. New attempt analysis/redirect/round003-residual-contracts/frontier.md. Retrieving primary contracts; reviewing narrower template/stack inferences independently of natural reachability. Research only.

## Redirect round003 — complete ready proposal, incompleteROM
Checkpointpass003/state0f20e46f and source31c4d9ef unchanged.17Unknown/9fragments actual;3StaticCode proposed at physical257802CPUeefa through finite companion-case template (R003-COMPANION-CASE-LOOP);14would remain ifaccepted. BA95onebyteData split independently tested but tick1/$1d setup admits base-minus-one competing interpretation; no blanket rejection. Compact primary-linked rejectionreview in analysis/redirect/round003-residual-contracts/structural-review.md.
Supported artificial terminalF137 route succeeded: terminalgraphics, PCMsentinelcompletion, inventoryPRESSSTART, realStart then cinematicrestart. Exact patches/snapshots/results in terminal-results.json; naturalvictory/fullaudio unresolved. No residualopcodehits in selected tracedsegments. Leads/scenarios updated with preservedhistory. All ownedservers stopped; allwrites finished. No newtoolkitissues; NES-001 unchangednonblocking. Next independentdisassembly of3byteproposal then fullcommentary/redirect.

### Round003 corrected boundedreturn-island inference
Coordinator challenge retrieved primary acceptedentries$a1e1/2/4/5 and endpoints$a1e0/$a1e6; combined uniformfiveRTSblock supports center238067StaticCode without finite service-domain/callerproof. Priorrejection preserved with explicitcorrection. AddedR003-RETURN-ISLAND; finalcombinedproposal-batch-v2.json4bytes,actual17unknown/9fragments unchanged,13/7ifaccepted. No repeatedruntime. Allwritesfinished/allserversstopped; independentdisassembly next.

## Disassembly round004 active
Independent combined-v2 review started; durable frontier analysis/disassembly-round-004/frontier.md. Input17Unknown/9fragments; no classification change yet. Recorded terminal route reused without replay.

## Disassembly round004 complete

ROM classification: 100.00% (393219 / 393232 bytes classified; 13 bytes unknown).

Accepted4StaticCode bytes after independent combined-v2 review: EEFA retained case loopback3 and A1E3 bounded return-island center1; no observed/natural-entry claim. Code43466, Data218507, Text174, Image131072.13Unknown/7fragments remain. Rejection history preserved; no additional actionable connected continuation. Reused artificial terminal graphics/PCM sentinel/inventory Start/cinematic restart evidence; natural victory/full audio deferred. Full current-source commentary for new4bytes and final editorial audit pending; previous source preserved. Validation/checkpointpass004 byte_identical=true/ok=true. See disassembly-round-004/structural-review.md,counts.json,verification.json; handoff-disassembly-round-004.md. No new toolkit issues found; existingNES-001 unchanged/nonblocking (toolkit-issues.md). All ownedservers stopped; no toolkit edit, replay, cleanup or publication.

| Bank | Code | Noncode | Unknown |
| --- | ---: | ---: | ---: |
| header | 0 | 16 | 0 |
| PRG00 | 0 | 8192 | 0 |
| PRG01 | 0 | 8192 | 0 |
| PRG02 | 0 | 8192 | 0 |
| PRG03 | 0 | 8192 | 0 |
| PRG04 | 0 | 8192 | 0 |
| PRG05 | 0 | 8192 | 0 |
| PRG06 | 4692 | 3500 | 0 |
| PRG07 | 4570 | 3622 | 0 |
| PRG08 | 5238 | 2951 | 3 |
| PRG09 | 5447 | 2745 | 0 |
| PRG10 | 0 | 8192 | 0 |
| PRG11 | 0 | 8192 | 0 |
| PRG12 | 310 | 7882 | 0 |
| PRG13 | 745 | 7447 | 0 |
| PRG14 | 0 | 8192 | 0 |
| PRG15 | 1192 | 6999 | 1 |
| PRG16 | 0 | 8192 | 0 |
| PRG17 | 0 | 8192 | 0 |
| PRG18 | 0 | 8192 | 0 |
| PRG19 | 0 | 8192 | 0 |
| PRG20 | 0 | 8192 | 0 |
| PRG21 | 0 | 8192 | 0 |
| PRG22 | 0 | 8192 | 0 |
| PRG23 | 0 | 8192 | 0 |
| PRG24 | 0 | 8192 | 0 |
| PRG25 | 0 | 8192 | 0 |
| PRG26 | 0 | 8192 | 0 |
| PRG27 | 0 | 8192 | 0 |
| PRG28 | 0 | 8192 | 0 |
| PRG29 | 7532 | 654 | 6 |
| PRG30 | 7102 | 1087 | 3 |
| PRG31 | 6638 | 1554 | 0 |
| CHR00 | 0 | 8192 | 0 |
| CHR01 | 0 | 8192 | 0 |
| CHR02 | 0 | 8192 | 0 |
| CHR03 | 0 | 8192 | 0 |
| CHR04 | 0 | 8192 | 0 |
| CHR05 | 0 | 8192 | 0 |
| CHR06 | 0 | 8192 | 0 |
| CHR07 | 0 | 8192 | 0 |
| CHR08 | 0 | 8192 | 0 |
| CHR09 | 0 | 8192 | 0 |
| CHR10 | 0 | 8192 | 0 |
| CHR11 | 0 | 8192 | 0 |
| CHR12 | 0 | 8192 | 0 |
| CHR13 | 0 | 8192 | 0 |
| CHR14 | 0 | 8192 | 0 |
| CHR15 | 0 | 8192 | 0 |


## Commentary round004 complete

Completed one commentary phase for pass004. All 3453 current physical scaffold regions are reviewed; 639 valid prior semantic units carried by exact physical spans/dependencies and two new units explain the two instructions totaling four newly Static Code bytes. Remaining current-source readability: **0**. Inventory/coverage: analysis/commentary-round-004/coverage.json. Entire prior commentary preserved at analysis/round-004/commentary before fresh preparation; frozen current before/baseline/phase1-state are pass004. Full unchanged reread avoided; exact kind/length/phase1 equality validated outside the two changed spans and fresh assembly verified the carried names/operands.

Examples: bank29 $a1e3 (physical238067..238068) is the center of a bounded five-RTS no-op island; no actual center caller is claimed. Bank31 $eefa (257802..257805) is a retained companion-case JMP to the supported yield/phase loop, not fallthrough from the preceding Flip tailcall; actual entry/natural use remain unknown. Descriptive labels B29_NoOperationIslandCenter and B31_CompanionCaseRetainedLoopback and local mechanical explanations added. Adjacent entries/template/inline boundaries and seven surviving raw fragments reviewed without classification edits.

Terminal provenance corrected in source, affected review summaries and uncertainties: artificially initialized terminal graphics → actual PCM sentinel/cleanup → inventory PRESS START → real Start/cinematic restart. This representative terminal milestone was visited; natural boss defeat/victory and full audio remain unverified. Exact primary evidence: analysis/redirect/round003-residual-contracts/terminal-results.json and linked captures/RPC; amended analysis/handoff-redirect-round-003.md supplies scenario context. Timing/audio shortcuts remain explicit.

Classification remains **INCOMPLETE**, rounded100.00%:393219/393232 classified,13Unknown bytes in7fragments. Unknown physical intervals [66882,66885),[123284,123285),[237909,237910),[238074,238075),[238241,238242),[244387,244390),[253576,253579) retain honest local notes. BA93 finalDF remains ambiguous under actual index1/$1d setup and a base-minus-one interpretation. No invented game semantics, structural reclassification or natural reachability claim. Residual structural investigation belongs to redirect; no new commentary structural question beyond the documented ledger.

Fresh verification byte_identical=true/ok=true; reading-after refreshed. Source game.asm SHA256 **208e296bd3894a85169f4e68ef294a55ab682bebabe4206d3e0f32c2090256f9**. Current map/state/pass004/frozen commentary map SHA256 **afcf7e2568a2772c73c6814398e7191b2f728077a820b4fa4bf2976dd39442ad**. ROM unchanged. Exact hashes: analysis/commentary-round-004/verification.json; actual rebuild result commentary/verification.json. Final editorial_audit remains pending; no audit run.

No new toolkit issues found; existing confirmed NES-001 unchanged/nonblocking (analysis/toolkit-issues.md). No toolkit modifications, disassembly/redirect execution, archive, publication, cleanup/deletion or spawning. All source/assets/evidence local. Disk28GiBfree; no exploration scratch generated. All writes finished; no owned server/process remains.

## Redirect round004 started
Research-only attempt `analysis/redirect/round004-final-role-review/`; input pass004, exact 13-byte / 7-fragment complement recorded early in residual-ledger.json; current-source readability complete. Reviewing primary evidence and localized role alternatives; no map/source edits or runtime replay.

## Redirect round004 outcome
`analysis/redirect/round004-final-role-review/`: retrieved primary windows/controls, reassessed retained epilogues and splitBA95Data. New concrete zero-writer-to-index0 inference fails because C058 alignment falls through C06A/newYield, replacing continuation; negative scope localized. No supported proposal or surviving productive method. Terminal incomplete recommended pending coordinator primary inspection: `analysis/handoff-redirect-round-004.md`, mandatory `rejection-review.md`. Input ROM/map/state/source unchanged; exact13bytes/7fragments. No runtime started; all writes finished.


## Coordinator terminal handoff — justified incomplete
ROM classification: 100.00% (393219 / 393232 bytes classified; 13 bytes unknown). Rounded percentage does not complete classification. Four sequential separate-worker rounds completed. Current-source readability and final editorial acceptance passed; final audit freshly rebuilt byte-identically and refreshed reading copy. Corrected review source prefixes and attached existing spanning-unit review to all code inventory regions; no source-byte changes. All 3453 regions/641 canonical units reviewed,3060 inventory associations. Store/map validate; map/state/pass004 identical; ROM unchanged.

Terminal rejection rationale inspected against primary windows and scheduler/motion contracts; no useful corrected inference/test or ready lead remains. This is documented terminal incomplete, not blocked work or whole-ROM success. See analysis/terminal-handoff.md, coordinator/terminal-rejection-assessment.md, commentary/editorial-audit.md, commentary/audit.json and analysis/current-audit.json. Archive-options.json accounts for all additional Markdown and preserves final/history documents. No archive, publication, cleanup/deletion or toolkit changes authorized or performed.
