# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly live frontier
Baseline verified. ROM classification: 0.00% (0 / 262160 bytes classified; 262160 bytes unknown).
Checkpoint pass-002 verifies classified header, CHR, vectors and startup/static direct-callee closure. Startup black through frame 412 despite Start/A press-release. NMI and game render loop do execute; current obstacle is no dispatch progression ($55/$56 zero). Investigating dispatch contract; phase remains active. Evidence: evidence/static-closure.json, contexts-start.json, contexts-boot.json, contexts-input.json, dispatch-decode.jsonl; boot/input snapshots retained. pass-001 is preserved pre-classification intermediate checkpoint.

Correction: pass-002 remained empty after annotation-schema errors (required id=0 for insertion); prior sentence about its contents was premature. Actual classifications now persisted, validated and rebuilt in pass-003. ROM classification: 50.82% (133222 / 262160 bytes classified; 128938 bytes unknown).
Active next action: inspect FE90/E7AB dispatch and attempt understood RAM state initialization shortcut.

Live correction: intro was running normally; frame412 shows FAST/FASTER text and frame1132 the longer racing slogan. NES input schema is `buttons:[...]`, unlike shared protocol example `button/pressed`; latter silently releases buttons. Corrected Start3/release30 and A3/release30 reached name entry naturally at frame1198 (menu.snapshot/menu-3.ppm). Current runtime process: interactive live.py, starts from menu snapshot with bounded aggregate tracing; next action name-entry completion. Data/text batch added 37,862 bytes (uniform non-code runs and literal prose), state/export saved; checkpoint due after gameplay batch. Toolkit issue NES-001 recorded. Scenarios now durable.

Natural name A completed: A3/release20, Start3/release20 (no effect), Down3/release3 three times, Right3/release3 four times, A3/release30 -> US map at1319 (normal-town.snapshot); A3/release20 -> New York; A3/release20 -> race office. Evidence in live-rpc.jsonl. Initial normal-town closure added2,071 code bytes. Uniform/text batch included no EA/NOP runs (only FF/00 generic runs). pass-004 validated byte-identical. ROM classification: 66.05% (173155 / 262160 bytes classified; 89005 bytes unknown).
Current next action office-confirm / novice race; aggregate tracing disabled during waits to reduce overhead, trace active through name/map/town/office transitions so far.

Natural novice race reached via office A/release then music menu A/release; race-initial.snapshot at frame1627, banks[12,13,14,15]. Traced acceleration/nitro/right6 frames, then untraced A360, traced acceleration/left6 -> race-driven.snapshot frame2005: road/car movement, speed26, nearby traffic confirmed. Short Select3 did not retire; longer Select30 attempt active. race-results name denotes attempted retirement capture, not proven results screen (still road). Initial race code closure added5,519 bytes, state/export saved (178,674 classified total); next verified checkpoint after representative free route. Current session18936 restoring skip.snapshot to choose Free Mode after long retirement test. All exact RPC params/state/patches in evidence/live-rpc.jsonl; no RAM edits yet. Free/later/ending remain explicit best-effort checklist obligations.

Race batch: long Select30/release60 succeeded in retiring normal novice race (retire-long.ppm, bank10); short Select3 was insufficient. Free Mode natural shortcut: restore skip.snapshot, reassert buttons:[], Start3/release30, Down3/release3, A3/release30 -> car menu; Down3/release3 three times selects Formula1, A3/release30 -> eight F1 courses (Brazil through Great Britain). free-f1-courses.snapshot and free-course-selection.snapshot retained with complete contexts/edges. Course Down3/release3 changes RAM $A6/$AA from0 to1 and displayed cursor to second row. Current bounded artificial test patches both to7 (8-row menu contract; clean snapshot preserved), then accepted A transition/music selection seeks Great Britain F1 race. Exact runtime/patches live-rpc.jsonl; session18936 active. No terminal exhaustion claim.

Later-state best effort improved: restore normal-town, reassert released controls; patch RAM$07A1=4 (source GameHacking Super A hypothesis) and $07D4=255 (driver points hypothesis), Left3/release3, Down3/release3, Left three times -> Hawaii. Hawaii town displays SUPER A license, confirming license patch. Office A then Down twice/A reaches promotion dialogue “YOU HAVE A FORMULA ONE RACING...” with effective PRG[4,5,14,15], rather than an ordinary Final Road race. Promotion transition now being exercised; concrete shortcut works beyond free-mode coverage. hawaii-final-entry.snapshot retained, exact edits in live-rpc.jsonl. Secondary source https://gamehacking.org/game/29633 provides candidate addresses (not structural proof). Ending still sought through this initialized promotion path; no arbitrary RAM brute force.

Promotion continued through text pages and arrived initialized normal F1 power-up shop (insufficient $2,000 for upgrade), then B3/release30 reached Brazil Grand Prix menu with Power Up / Practice / Qualify / Save. Thus F1 progression and upgrade system visited on artificial license/points branch. Next bounded later/ending attempt uses source-supported $07F9 mode bit$40 (promotion code A91F sets it), hypothesis lower bits select GP, patch$07F9=$4F for sixteenth GP and $57=0 to rerun current menu initialization. Snapshot f1-normal-menu preserved. If this does not yield concrete final-GP/ending state, transfer exact remaining championship contract to redirect rather than brute-force RAM.

## Round 1 disassembly completed — incomplete ROM

ROM classification: 69.45% (182077 / 262160 bytes classified; 80083 bytes unknown).

Internal store counts: {'Data': 31179, 'Code': 13055, 'Text': 6771, 'Image': 131072}. Classified regions 5775; unknown ranges 517. Counts cover entire physical file including header/CHR, with gaps excluded. Exact per-bank detail and residual intervals: classification-round-001.json / unknown-round-001.json.

| Space/bank | Code | Data/image/text | Unknown |
|---|---:|---:|---:|
| header 0 | 0 | 16 | 0 |
| prg 0 | 1082 | 0 | 7110 |
| prg 1 | 22 | 7172 | 998 |
| prg 2 | 0 | 1573 | 6619 |
| prg 3 | 123 | 579 | 7490 |
| prg 4 | 0 | 5288 | 2904 |
| prg 5 | 77 | 5859 | 2256 |
| prg 6 | 0 | 33 | 8159 |
| prg 7 | 0 | 6069 | 2123 |
| prg 8 | 0 | 0 | 8192 |
| prg 9 | 0 | 5077 | 3115 |
| prg 10 | 0 | 1908 | 6284 |
| prg 11 | 1352 | 975 | 5865 |
| prg 12 | 0 | 959 | 7233 |
| prg 13 | 984 | 1424 | 5784 |
| prg 14 | 4511 | 78 | 3603 |
| prg 15 | 4904 | 940 | 2348 |
| chr 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 8192 | 0 |
| chr 2 | 0 | 8192 | 0 |
| chr 3 | 0 | 8192 | 0 |
| chr 4 | 0 | 8192 | 0 |
| chr 5 | 0 | 8192 | 0 |
| chr 6 | 0 | 8192 | 0 |
| chr 7 | 0 | 8192 | 0 |
| chr 8 | 0 | 8192 | 0 |
| chr 9 | 0 | 8192 | 0 |
| chr 10 | 0 | 8192 | 0 |
| chr 11 | 0 | 8192 | 0 |
| chr 12 | 0 | 8192 | 0 |
| chr 13 | 0 | 8192 | 0 |
| chr 14 | 0 | 8192 | 0 |
| chr 15 | 0 | 8192 | 0 |

Final checkpoint pass-005: map.validate successful, source generated and byte-identical reconstruction verified by analysis/pass-005-verification.json. ROM SHA256 unchanged dc30f357ac5eec91774a620f2578f58d8ebbc9e6a19a1bc8ecea04fe69ee23a7. maps/current.json and analysis/state.json saved; maps/pass-005.json frozen. pass-001/pass-002 are preserved empty intermediate checkpoints, pass-003 first classified checkpoint, pass-004 mid-pass classified checkpoint.

Evidence-backed gains: validated header/CHR/vector structure; startup and natural menu/name/New York/Novice race fetches; static official direct-control/direct-callee closure with unresolved mapper/call barriers; artificial free F1/Hawaii/Super A/F1-promotion/shop/menu fetches. Two consumer-anchored inline dispatch tables (physical16615+32,1663A+34). Exact uniform FF/00 runs and literal prose fragments classified after conflict/boundary/reference inspection; four uppercase pattern fragments corrected from Text to generic Data during review. Unknown meaning did not block non-code classification. No raw baseline bytes counted.

Broad progression best effort: natural normal early driving/retirement; free Formula1 car, eight-track selection and artificial later-row cursor shortcut, distinct F1 driving; artificial license04/pointsFF advanced to Hawaii and initialized normal F1 promotion, power-up shop and Brazil GP menu. Normal Qualify menu option reached music/race startup. Last-GP hypothesis07F9=4F plus substate57=0 failed (still Brazil), restored clean snapshot. Ending/credits unvisited: actual championship-stage/results/award contract remains unknown. Do not repeat that failed stage hypothesis without new consumer evidence. No arbitrary RAM brute force. Exact routes/patches and checklist in scenarios.json; gameplay.md contains sourced hypotheses and confirmation status.

Static closure exhausted immediate vector/observed/direct-call roots in bounded batches. Productive next work is consumer/dispatch/bank/progression research in redirect, not repetitive early play. This is an ordinary incomplete phase handoff, not terminal workflow exhaustion. Readability/commentary audit has not run.

Toolkit summary: one confirmed documentation/API validation bug NES-001 (NES input silently ignores shared button/pressed schema); no suspected bugs, zero missing-feature findings, no blockers. Workaround buttons:[...] succeeded. See toolkit-issues.md. Configured binary unchanged, toolkit commit244155fbf146aa62ddb58f23b7b5c16893aa7ca7; no toolkit edits.

Retention/bounds: initial startup frame180 hit10s deadline atframe48, resumed recorded state; later bounded stepping completed. Zero detail capacity intentionally dropped detail, aggregate_dropped=0 in saved summaries. Aggregates across snapshot restores are unions rather than forward timelines; scenario log preserves exact order and artificial boundaries. Physical fetch identity/effective banks retained. Disk27GiB free; scratch128KiB at prior inspection, no storage blocker. No cleanup/archive/publication. Live server closed.

## Round 1 commentary active
current_phase=commentary; input checkpoint pass-005. Consumed redirect leads: none. Disassembly produced R1-D01..R1-D05 (see handoffs/round-001-disassembly.md). Prepared independent commentary/source and frozen baseline; preparation byte-identical. All 6,292 scaffold records pending at startup. Reviewing 13,055 code bytes plus all classified data/text/CHR; structural map unchanged.

## Round 1 commentary completed — incomplete ROM
Full current-source readability complete on pass-005: all 182,077 classified bytes
and 517 unknown boundaries reviewed, 327 meaningful grouped source units. No
remaining readability ranges; final editorial/archive audit pending. Fresh source
rebuild byte-identical; reading copy refreshed after final source edits. Map/state
baseline identities unchanged; input ROM unchanged. Detailed scope/examples and
semantic uncertainties: commentary/progress.md, commentary/uncertainties.md and
analysis/commentary-round-001-scope.json. Handoff: handoffs/round-001-commentary.md.
No leads consumed; new R1-C01 inline object-field candidates, R1-D01..D05 preserved.
current_phase=commentary-complete; next_phase=redirect (separate worker). No toolkit
changes, server, archive, deletion or publication. ROM classification remains69.45%
(182077/262160;80083unknown).

## Round 1 redirect active
current_phase=redirect; attempt=r001-a001; checkpoint=pass-005; source readability complete. Classified182077/262160, unknown80083. Research-only plan and immutable input identities: redirect/r001-a001/. Leads R1-D01..05,R1-C01 under investigation; next bounded action validate inline contracts and enumerate classified dispatch call sites before connected handler analysis.

Redirect r001-a001 checkpoint: C01 six inline count4 payloads validated (24 proposed bytes, no accepted change). E400 recipe07 maps[12,13,14,15],08 maps[8,9,14,15],0A maps[6,7,14,15],10 maps[2,3,14,15]; exact flag/field records saved. Actual championship index07F8 identified from title/course producers and modulo16 results advance, replacing failed07F9 premise. New bounded patch07F8=0F,57=0 from clean f1-normal-menu displayed AUSTRALIA GRAND PRIX/ADELAIDE CIRCUIT; final-gp-menu snapshot/frame/accepted context and traces under redirect/r001-a001. Ending transition artificial supported-results experiment active in progression.py; next static frontier course stream16-way opcode dispatcher (mask0F) and its handlers/grammar, then other independent consumer-backed gaps. Research only, current counts unchanged.

Redirect r001-a001 checkpoint2: artificial championship ending observed (ending-transition.ppm/snapshot/contexts), state56=24hex, F8wrap0, rank1; natural championship reachability unresolved. Progression2 continues representative ending input, per-call25frames after90-frame call timeout (first attempt preserved). Track parser now covers all46 supported course pointer roots and11171 contiguous script bytesphysical1006C..12C0F, no overlapping command boundaries/out-of-bank edges/code conflicts. Bank8/9 recipe context and sixteen-way opcode consumers saved; exact grammar/call/jump semantics inspected. Palette/mapper catalogs now separated at independently referenced physical1F547:29recipe pointers/87recordbytes and19palette pointers/475recordbytes to1F79F. Independent audio investigation exposed invalid eighth presumed dispatch word; localize to seven supported wordsE2..F0 and coherent command handlers, retain invalidFF-selector uncertainty. Next frontier: complete audio consumer-anchored period/envelope data and effect catalog bounds; package inline/menu/track/ending candidates, exact unknown dispositions, then assess remaining promising display/text gaps. No map/state/source mutation; counts unchanged.

Redirect r001-a001 checkpoint3: audio consumer-backed coherent effect/catalog/period/envelope/music data proposals acrossphysical4E7..23CA; audio7-entry dispatch caveat retained. Display E58C CMP#FF corrected initial parser error; preservedv1 then v2 parsed all73/22/52/34 header-bounded directory roots in PRG pairs2/4/6/10 with zero errors. Summary display-summary.json. Seven curve containers18D90..19C51 bounded by64strides and nextpointer/FF; two rows read nextrow, so no exclusive per-row payload claim. Phase active, maps/source/state immutable. Ending followup accepted A input but process ended143 before finalcapture; decisive ending-transition preserved. Next frontier text directory/dictionary grammar and proposal/unknown-ledger assembly.

## Round 1 redirect completed — ready combined batch
current_phase=redirect-complete; next_phase=disassembly; checkpoint=pass-005; attempt=r001-a001. Research-only completed connected course/curve/mapper/finish/ending and independent display/text/audio investigations. Unique novel proposed49553 (Data48516/Code1037), accepted0, no proposal code/data conflicts; current classification182077/262160 (69.45%),unknown80083/517 exact unchanged intervals. Source readability complete/current hashes unchanged. Actual artificial Australia menu/championship ending/GOAL/ranking observed; natural completion unresolved. Ready/new IDs and attempt histories in leads.json. Handoff handoffs/round-001-redirect.md; evidence redirect/r001-a001/results.md,proposals.json,unknown-ledger.json,final-identities.json. Ordinary batch handoff, not terminal exhaustion; no toolkit changes/archive/deletion/publication/live server. Existing NES-001 only,no new findings/blockers.

## Round 2 disassembly active
current_phase=disassembly; input_checkpoint=pass-005; redirect_attempt=r001-a001.
Preserve prior commentary/current source and all classification. Independent structural review of exact 49,553-byte proposal union in progress; primary contracts/extent/context reviewed, with code freshly decoded through configured server. Frontier: accept supported novel slices via map.annotate, inspect bounded observed/direct static continuations, save pass-006 and exact residuals. Artificial ending/finish evidence reused, no unchanged gameplay replay. Review artifact: disassembly/round-002/review.json.

Round2 frontier checkpoint: exact redirect union49,553 accepted via map.annotate in406 novel regions, independently checked code decode/physical conflicts/curve extents/course boundaries. Current231630/262160,30530 unknown before continuation. Additional bounded closure from3621 saved observed/handler roots accepted1217 code bytes, preserving static provenance and Data barriers. Current232847/262160,29313 unknown. Review: disassembly/round-002/review.json; accepted.json; closure.json; closure-accepted.json. Next bounded batch:73 supported inline-menu dispatch targets, inspect coherent state/input handlers; candidate1253bytes currently unaccepted. No gameplay replay, no source/commentary edits.

## Round 2 disassembly completed — incomplete ROM
current_phase=disassembly-complete; next_phase=commentary; input_checkpoint=pass-005; output_checkpoint=pass-006; redirect_attempt=r001-a001.

ROM classification: 90.94% (238404 / 262160 bytes classified; 23756 bytes unknown).

Gain56,327 unique bytes:49,553 independently reviewed redirect proposal bytes (48,516Data/1,037Code),3,037 connected Code and3,737 generic Data. Kinds: {'Data': 83432, 'Image': 131072, 'Code': 17129, 'Text': 6771}. Exact residuals 232 intervals in unknown-round-002.json; per-bank and region metrics classification-round-002.json. No unknown/raw fallback counted.

| Space/bank | Classified | Unknown |
|---|---:|---:|
| header 0 | 16 | 0 |
| prg 0 | 8178 | 14 |
| prg 1 | 8148 | 44 |
| prg 2 | 7660 | 532 |
| prg 3 | 2364 | 5828 |
| prg 4 | 7285 | 907 |
| prg 5 | 6004 | 2188 |
| prg 6 | 7446 | 746 |
| prg 7 | 8148 | 44 |
| prg 8 | 8192 | 0 |
| prg 9 | 8148 | 44 |
| prg 10 | 6351 | 1841 |
| prg 11 | 5464 | 2728 |
| prg 12 | 4736 | 3456 |
| prg 13 | 7025 | 1167 |
| prg 14 | 5165 | 3027 |
| prg 15 | 7002 | 1190 |
| chr 0 | 8192 | 0 |
| chr 1 | 8192 | 0 |
| chr 2 | 8192 | 0 |
| chr 3 | 8192 | 0 |
| chr 4 | 8192 | 0 |
| chr 5 | 8192 | 0 |
| chr 6 | 8192 | 0 |
| chr 7 | 8192 | 0 |
| chr 8 | 8192 | 0 |
| chr 9 | 8192 | 0 |
| chr 10 | 8192 | 0 |
| chr 11 | 8192 | 0 |
| chr 12 | 8192 | 0 |
| chr 13 | 8192 | 0 |
| chr 14 | 8192 | 0 |
| chr 15 | 8192 | 0 |

Fresh pass-006 map validation and byte-identical rebuild successful: pass-006-verification.json; frozen maps/pass-006.json and generated/pass-006. ROM identity unchanged; prior commentary/source/game.asm hash80c19f663ca0871e129fbe5a3a92f648f1d74df49c2f42f824a80f84000ca28f unchanged. Existing commentary remains valid for prior accepted physical ranges; new source commentary has not run. No baseline reinitialization.

Evidence: disassembly/round-002/review.json and accepted.json; closure/menu/callee/return[-final]-closure files and accepted region ledgers; pattern-data-review.json. Fresh decoding recovered missing5bytes at1C9CB..1C9D0 from a truncated prior capture: LDY#3;JMP C606, supported preceding fallthrough and shared pointer advancement. Fixed-bank views remain physical identity even where lower-slot bank context changes.

Lead outcomes: R1-C01,D01,D02,D04,D05,R01..R07 verified; D03 prior research/actual artificial terminal screen remains verified. Exact48,516Data/1,037Code union accepted. Broad natural Novice/F1/menus plus artificial Hawaii/GP/promotion/shop/Australia title/GOAL/results/championship congratulations evidence reused; no unchanged gameplay repeated. FinalGPdriving and natural championship completion unclaimed. Music eighth-slot counterexample, curve row over/underreads, dictionary dynamic controls/high tiles remain localized and explicit. Existing literal Text preserved. R2-D01 generic data verified; R2-D02 concrete shared-helper return/context research remains for redirect.

Bounded easy closure: saved handler/fetch roots3621 ->1217code bytes;73 supported menu entry contracts ->1253;33 direct JSR targets ->321; safe QueueTextValue/CourseMask/arithmetic RTS continuations122+80+16+28. No blanket dispatch-target proof or fallthrough past unproved bank/stack effects. Frontier now remaining shared menu/display/dialogue return contracts and mixed residual objects, ordinary incomplete phase handoff, not terminal exhaustion. No universal live-fetch prerequisite.

Toolkit summary: existing NES-001 confirmed input-schema/documentation bug only; no new issues, suspected bugs, missing features or blockers. See toolkit-issues.md. Configured release binary only, no toolkit edits. Disk~26GiB free/scratch396KiB; no cleanup/archive/delete/publication. All servers closed. Compact handoff: handoffs/round-002-disassembly.md.


## Round 2 commentary completed — current source readable

All 238404 classified bytes reviewed (90.94%);23756 unknown bytes/232 intervals
retain exact boundary notes. Full prior commentary preserved before fresh pass-006
preparation. Physical carry5898 regions; all56327 new classified bytes including
4074Code reviewed. Source byte-identical; reading refreshed. No readability gaps.
Scaffold7844 and meaningful units1072 reviewed; terminal editorial audit pending.
See handoffs/round-002-commentary.md and commentary-round-002-scope.json.
Next separate redirect frontier R2-D02; no structural/toolkit/input edits.

## Round 2 redirect active — r002-a001
Input pass-006/readability complete;238404 classified,23756 unknown/232 intervals. R2-D02 helper stack/bank contracts and supported caller continuations under investigation. Checkpoint analysis/redirect/r002-a001/checkpoint.md. No ROM/map/state/source/toolkit edits.

r002-a001 expanded: primary five shared contracts and connected queue/save/formatter graph resolved statically under explicit mode3/shadow preconditions; connected-closure-v2 gives830unique provisional code bytes,4inline payloads16bytes. Exact unknown complement refreshed232/23756.23independent data blocks under practical role/reference/boundary inspection; checkpoint.md records decisive artifacts and current local helper frontier. Research only; no annotation/state/source edits. No new toolkit issue.

r002-a001 connected menu expansion: corrected bank3/5 master/subdispatch tables now supported with effective[2,3,14,15]/[4,5,14,15] contexts.6104unique provisional Code bytes and23inline fields92bytes from coherent call/return/inline barriers; independent sprite catalog3456Data candidate with one localized4byte record overlap (generic Data unaffected);74CA split first64numeric bytes from following code. Auditing newly rooted local callee CFGs for conventional return before final combined packaging. No annotations or toolkit changes.

r002-a001 packaging checkpoint: incremental proposal17771physical bytes (7934Code incl266reset copies,9837Data),0accepted. Followup final-closure grows CFG code7668->8023 through grounded bank3local return continuations. Current last targeted proof v4 triages newly exposed six-digit queue helper. Concrete remaining barriers: RoadInitialize remaps through recipes8/7 plus dynamic curve/course callbacks; AE12 inline-aware object helper; audio temporary-bank/restoration shadow. They are not blanket conventional returns, missing natural caller is never a prerequisite. Checkpoint/proposals carry exact contexts and revised E896 merge counterexample. No source/state/map edits; hashes unchanged and disk26GiB free.

r002-a001 combined closure/direct contract outcome:18468proposed union,8452Code/10016Data(includes1Text),0accepted. AE12inline-aware return resolved; DDB6/DCEC exact returned[12,13] resolved with valid-course traffic-bound precondition, not assumed bank-preserving. Audio temporary-map/Update/restore stack frames audited directly in audio-return-review.md; C325/C328/C32B triple returns shadow-matched pair12/13, intermediatelower0/1carried separately. combined-closure.json and refreshed proposals contain latest candidates.27inline4payloads108bytes;7resetcopies266Code/42vectors included; pointer/catalog slices and rank2literal added after consumer/boundary review. No Code/Data proposed overlap, all within exact current unknown complement. Active packaging: final lead histories/dispositions/handoff and immutable identity audit. Possible final narrow continuation after FE90 must retain unknown lower banks until forced recipe7; do not assume whole major-phase dispatch preserves lower map.

## Round2 redirect completed-ready — r002-a001

Final18597unique proposed bytes:8504Code,10093noncode(includes1Text);0accepted. Current pass-006 remains238404classified/23756unknown232intervals. If all independently accepted:5159unknown142intervals. Narrow fixed upper-bank strand and77last consumer/pattern data bytes explain refresh from18468. R2-D02ready; newR2-R01/R02/R03ready, all histories preserved. Exact current complement/dispositions and hypothetical residual separated. Handoff handoffs/round-002-redirect.md; results/contracts/data/audio reviews and integrity-review.json in redirect/r002-a001. Code/noncode conflict0,outsideunknown0,context mismatch0; input/map/state/source/workspace hashes unchanged. Current-source readability complete; next classification/commentary independent, BC44addition/clamp correction required. No terminal exhaustion/ROM completion claim. ExistingNES-001only,0newissue/blocker; no live server/archive/delete/publish/toolkit mutation.

## Round3 disassembly active
Input pass-006 238404classified/23756unknown232intervals; canonical r002-a001 proposal18597bytes under independent primary-contract/context/bound review. Phase frontier: analysis/round-003/checkpoint.md. No annotations yet; prior commentary preserved. BC44 addition/clamp rename deferred to commentary.

## Round3 disassembly complete — incomplete ROM
ROM classification: 98.03% (257004 / 262160 bytes classified; 5156 bytes unknown).

Accepted18597Static structural bytes(8504Code/10093noncode incl1Text), plus3Code C539return continuation; input pass-006238404 ->257004,5156unknown/141intervals. Independently decoded4044candidate views; physical union/context and decisive consumer/stack/catalog bounds reviewed in round-003/review.md. Duplicate proposal views caused initial client overlap rejection before save; unchanged pass-007 retained and verified. Deduplication fixed packaging; final pass-008 fresh whole-ROM byte-identical verification. No new Observed/natural selector claims.

Per8KiB PRG bank classified/unknown: 0:8178/14, 1:8192/0, 2:8192/0, 3:7325/867, 4:8192/0, 5:7843/349, 6:8192/0, 7:8192/0, 8:8192/0, 9:8192/0, 10:8192/0, 11:7399/793, 12:8192/0, 13:7933/259, 14:5454/2738, 15:8056/136. Header16/CHR131072 fully classified. Exact complement unknown-round-003.json and round-003/final-accounting.json.

R2-D02/R2-R01/R2-R02/R2-R03 verified; histories preserved. C539helper mechanically preserves bank/stack; postcallJMP C0003bytes accepted, no unknown successor. Broad gameplay/ending/artificial evidence reviewed in scenarios.json; unchanged replay offers no concrete question. Actor/raster/panel/object fragments need local register/stack/bank/role discrimination in redirect; no dead-code/terminal exhaustion claim. Commentary unchanged; next commentary must fix BC44addition/clamp name (17C54..17CA4), review new source fully. Existing NES-001only; no new toolkit issues found; toolkit-issues.md retained. No toolkit edits.

## Round3 commentary complete / redirect active — r003-a001
Current-source readability complete per handoffs/round-003-commentary.md; sourceSHA346f1ea480f9ad4d6dcd1f61b7cf5654ac8238e964148431bd14ade4f1f50ec8, fresh byte-identical rebuild. Final editorial audit pending. Redirect input pass-008257004classified/5156unknown141intervals. Unique research attempt redirect/r003-a001/checkpoint.md; inspecting local stack/bank/register contracts and residual noncode bounds under evidence-policy. No map/state/source/toolkit mutation, no replay/server.

r003-a001 direct-fallthrough premise correction: primary neighbors show89accepted ordinary predecessors with safe successor inspection,2500provisional Code bytes. Explicit balanced-stack/bank-preserving helper proof40roots expands4117unique provisional Code bytes; expanded-closure.json,return-proof.json retain exact CFG/context and barriers. Continuing connected calls/inline fields/recipe returns and independent noncode candidates. Research only,0accepted; no toolkit issue.

## Round3 redirect completed-ready — r003-a001
Final5156proposed unique physical bytes4707Code/449Data(inline8),0accepted; pass-008 remains257004classified/5156unknown141intervals. R3-R01/R02/R03ready; histories preserved. Canonical proposals2129nonoverlapping physical instructions/2133views,17Data spans; exact current ledger/integrity all0conflicts/outsideunknown/viewmismatches. contracts.md/data-review.md retain revised directfallthrough, bucketdomain, inline-aware, mapper-return/rendering and static-routine claims with actualcaller/natural reachability separate. All identified connected/independent current residual opportunities bundled; no terminal exhaustionclaim. If independently accepted full structural unknown0, commentary and finalaudit/verification still required. Handoff handoffs/round-003-redirect.md. Source currentreadabilitycompleteSHA346f1ea480f9ad4d6dcd1f61b7cf5654ac8238e964148431bd14ade4f1f50ec8 unchanged, input/map/state unchanged. No server/archive/delete/publish/toolkitedit; existingNES-001only, no new toolkit issues found/0blockers.

## Round4 disassembly complete — structural classification complete; editorial workflow pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Input pass-008257004 classified/5156unknown141intervals -> pass-009262160classified/0unknown. Accepted5156Static structural bytes4707Code/449Data(8inline); no replacement of prior classification and no new Observed/natural-reachability claim. Configured-binary independent redecoding2129physical instructions/2133views; exact unknown union, views and bounds audited with0overlaps/context mismatches. Primary claim review in round-004/review.md, instruction-review.json and integrity-review.json; accepted-regions.json preserves applied annotations. Actor21byte staticABI explicitly has no caller/fallthrough claim; price80byte clone, bounded bucket, inline4 stack and mode3CHR/recipe7 contexts independently reviewed.

Per8KiB PRGbank classified/unknown: 0:8192/0,1:8192/0,2:8192/0,3:8192/0,4:8192/0,5:8192/0,6:8192/0,7:8192/0,8:8192/0,9:8192/0,10:8192/0,11:8192/0,12:8192/0,13:8192/0,14:8192/0,15:8192/0. Header16/0;CHR131072/0. Exact accounting round-004/final-accounting.json; unknown-round-004.json empty. Internal map validated/saved and maps/current.json exported; fresh pass-009 generation/reassembly verification confirms whole-ROM byte identity, analysis/pass-009-verification.json.

R3-R01/R02/R03 verified with append-only attempt histories. Existing broad progression/ending artificial evidence reviewed in scenarios.json (S07/S08); no unchanged replay or new runtime needed for the static questions. No unknown continuation remains. Structural completion is separate from full commentary and final annotation/editorial audit, both pending. Existing commentary source unchanged SHA346f1ea480f9ad4d6dcd1f61b7cf5654ac8238e964148431bd14ade4f1f50ec8; next commentary must incorporate4707newCode/449Data and re-review complete current source. ExistingNES-001only; no new toolkit issues found; analysis/toolkit-issues.md retained. No toolkit/source/input edits, archive, deletion or publication.

Round4 commentary active: prior entire commentary preserved uniquely before fresh pass009 baseline. Physical carry11490 unchanged blocks;135new functional continuation explanations and17 data/inline structures cover5156newbytes. Draft fresh byte-identical verified; affected older unknown-continuation prose and review inventory refreshing next. Same commentary phase, not handoff-ready; final editorial audit reserved.

## Round4 current-source readability complete
Pass009:262160classified/0unknown(100.00%). Entire previous commentary preserved at analysis/round-004/commentary-pass-008-preserved before fresh prep. Valid physical carry11490blocks;2146changed blocks5156bytes(4707Code/449Data),135new functional groups/17structures,45affected prior prose corrections. All13636regions/1475units reviewed with updated source locations; no pending readability ranges. New routine/branch/data/CPU-view symbols retain static actor ABI/no actualcaller, bank3priceclone, validbucket, mode3CHR/raster, inlinecall+7 and recipe7 caveats. Final sourceSHA6e09e1e032ca067f63765103c8626006d7503fcb02480903ea7ff6fce8790c93 freshly byte-identical; reading refreshed. Scope/examples/semantic gaps in analysis/handoffs/round-004-commentary.md and round-004/readability-scope.json. Final annotation/editorial audit pending separately; no finalaudit/archive/delete/publish. No new toolkit issues found; existingNES-001only/0blockers. No map/state/input/toolkit changes or live server.

## Round4 final redirect active — r004-a001
Input pass-009262160classified/0unknown; current-source readability complete. Bounded structural inconsistency/lead triage recorded at redirect/r004-a001/checkpoint.md; final acceptance remains pending. No map/state/source/toolkit changes.

## Round4 final redirect complete — final acceptance pending
pass-009262160classified/0unknown; exact complement empty,0overlaps/dispositions. All21leads verified; empty pass history appended,0proposed/accepted bytes. No structural-ready correction. Stale gap prose at game.asm5315/20276/27497/57245/74012/74023 handed to final editorial acceptance; no source edits. Readability credit preserved; protected identities unchanged. Final audit/fresh verification pending. Handoff handoffs/round-004-redirect.md; redirect/r004-a001/results.md. No new toolkit issues found; NES-001only/0blockers. No server/finalaudit/archive/delete/publish.

## Round4 final acceptance complete — coordinator finalization pending
pass-009100.00%(262160/262160classified;0unknown). Independent final physical/annotation/context gate passed:13636regions,12776Codeviews,0gaps/overlaps,all16PRGbanks complete; internal+portablevalid. Structural/editorial/fidelity separately passed. Valid13636region/1475meaningful-unit readability credit reused; thirteen stale scope statements corrected without line changes, matching summaries/currentuncertainties updated. Inherited inventory source paths/nested-unit schema repaired using existing units;15449clipped slices cover all code. Actual commentary.py audit exit0/editorialtrue, freshbyteidentical and readingrefresh; sourceSHA00b03c04c3ad27321688b605957667bd3aa8f31ffc55441e55fee977da4f45ca. Current artifacts current-audit.json,annotations.json,final-acceptance/,commentary/editorial-audit.md,audit.json; compact handoff handoffs/round-004-final-acceptance.md. All21leadsverified; explicit semantic/reachability/input-domain limitations retained. No new toolkitissues;NES-001only/0blockers. Input/map/state/toolkit unchanged; no archive/delete/publish or orchestration goal completion.


## Coordinator terminal handoff — workflow complete
Four sequential phase rounds and final acceptance completed. ROM classification100.00% (262160/262160;0unknown), separate structural/editorial/fidelity gates passed. Actual final audit byte-identical/current reading; all21leads verified. Final checkpointpass009; terminal-handoff.md and coordinator-completion-audit.json provide evidence/limits. archive-options.json and archive-document-selection.md explicitly account for additional final/historical documents versus duplicated instruction omissions. No archive/cleanup/delete/publish/toolkit edits. Current phase=terminal-handoff; no interrupted productive frontier or required work remains.
