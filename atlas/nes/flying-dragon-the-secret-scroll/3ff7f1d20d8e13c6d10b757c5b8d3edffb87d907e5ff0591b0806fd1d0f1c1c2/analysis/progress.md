# Disassembly progress

Round 1, phase disassembly, in progress. Baseline established and verified byte-identical: [verification](../generated/baseline/verification.json), [map](../maps/baseline.json). Baseline raw export is not classification. Configured release binary retained; input unchanged.

Startup emulator has reached 116 frames, 949 unique instruction starts across 1,091 contexts. Bounded 180-frame call stopped at 30-second timeout; state remains usable. Aggregate trace retained with zero detail capacity (detail drops intentional). Reset-vector discovery currently yields 1,524 candidates; review/annotation pending. Runtime and static records are in round-001/request-*.json and response-*.json. No existing leads.

Next: inspect title, gameplay progression, validate bank-aware discoveries, classify supported data, save verified pass checkpoint.

Batch update: frame 319 reached English Flying Dragon title. 1,418 unique candidate starts / 2,966 bytes in static/observed discovery, no conflicting starts. Startup discovery artifact round-001/discovery-startup.json. Basic controls and later-mode passwords sourced in gameplay.md; menu/gameplay experiments underway. Baseline verification report actually lives in analysis/baseline-verification.json (generated baseline contains source and mapping).

Initial structural batch saved to state/current map; verified checkpoint [round-001-initial](../generated/round-001-initial/game.asm), [verification](round-001-initial-verification.json). Full six 8KiB graphics banks show coherent 16-byte 2bpp tiles at exact bank endpoints (round-001/tiles-00.png through tiles-05.png); fixed routine $C4BA uploads indexed 1KiB blocks through $2007. Header/vectors plus startup/controller/sound/control-flow batch annotated. Input unchanged. Gameplay reached actual Beginner/Professional/Password selection (round-001/mode3.png), selected Beginner at frame1460, transition being observed. Intro/no-input advance was trace-disabled for speed and thus does not contribute execution coverage.

Correction / orchestration incident: the first persistent host was externally terminated (exit143); queued gameplay/annotations had not completed. `round-001-initial` is an empty-map fidelity checkpoint and superseded for classification. No loss of durable startup evidence/title snapshot. A replacement host restored the snapshot and applied annotations synchronously. **Actual saved initial batch: 60 regions, 52,140 classified bytes**. `round-001-classified-initial` validated and rebuilt byte-identically, map SHA256 993622e4db0b99c13ea10416aed51af228fbf03a4790fc11ae79ab655a24893a. This corrects the premature preceding statement. Continue from durable title snapshot; no toolkit defect inferred from subprocess lifetime.

Reviewed exact initial map after completed save: 52,140 bytes. Found one false static fallthrough: complementary BNE $C246 / BEQ $C211 at $C201/$C203 cannot fall through to $C205; removed those three speculative instruction bytes (now unknown). Added 14-byte bounded dispatch pointer slice at physical $C025..$C032, consumer $8000 and independently established next routine $8023. Corrected save now 52,151 classified bytes. Beginner route entered story introduction (beginner2.png); testing representative inputs and sourced password route to tournament. Durable menu snapshot at frame1392 available for branching.

Progression frontier saved in scenarios.json. Beginner selected with Start8/release40 and story intro visually confirmed, actual training not yet confirmed. Password route Select4/release4 twice then Start led to story, so diagnosing menu selector timing with exact RAM observations rather than repeating blind input loops. Snapshot restores have historical aggregate evidence; one overlapping caller capture was invalidated in scenarios. Working snapshots and all RPC ordering retained. Late journey/boss/ending still unvisited, need working password/phase contract.

Material progression gain: mode selector confirmed at RAM $18. Six-frame Select/neutral pulses advanced Beginner->Professional->Password; password-real.png shows actual entry. Up6 then four A6/neutral6 confirmations entered natural **BAAA**, accepted as THE WORLD TOURNAMENT (baaa.png). A trace-disabled 600-frame intro advance and traced right+A+B45 reached tournament bracket (tournament.png), not yet combat. Durable tournament-snapshot.json frame2169. Timer $A3/$A4=$026E (622 frames), decremented by already reviewed NMI $C1E5..$C1F6; supported zero-timer shortcut now tested from clean snapshot. Latest discovery saved 2,162 contexts, bank-aware code in banks8..13 as well as prior banks. Persistent host externally terminated again; all further work uses bounded self-contained RPC subprocess batches with explicit snapshot restoration and saved outputs.

Supported batch persisted: 59114 / 131088 bytes classified (45.09%), 71974 unknown. Checkpoint round-001-supported-batch byte-identical, map SHA256 438d48d0828ae4586082cf7e394e39df069d55d65ef5d27af781a2c828ae59ba. Actual tournament combat visually confirmed in fight.png after timer shortcut; right+A+B traced 66 frames before bounded timeout. Enemy HP $2A=0 shortcut caused visible defeat (victory.png), phase1E=$21 and graph61 changed42->43. Stage20=0 alone produced corrupted bracket, so stage-only shortcut rejected; graph60/61 initialization contract remains unresolved. Six-iteration later-match/ending best-effort batch now in progress with durable snapshots per iteration (late-progress-log.json).

Later progression: five durable bounded shortcut iterations saved late-1 through late-5 snapshots and late-progress-log.json. Combat progressed beyond first win: main stage20 13->14, graph61 43->45; distinct second opponent visible in late-4.png. Sixth iteration reached stage15/phase40 in RAM, but external termination interrupted before final snapshot/coverage export; do not count an ending visit. New graph-informed shortcut (stage20=1, graph60=1/61=16, states63/64=0, phase1E=3) reached coherent HAVI... dialogue (journey-graph-small-2.png), unlike rejected stage-only shortcut. Reviewed $BAD1 handler uses Select edge at0312=3 to set63=2, so testing explicit intro skip to journey next; this is a concrete supported continuation.

Data inspection correction: sound base A1F3 overlaps preceding executed ROR operand and RTS; first usable nonzero note index starts at A1F5 physicalE205. Narrowed annotation accordingly instead of overriding observed code. Classified supported sound table/control slices E205..E49A, bounded progression selector records17D49..17D7F, inline story dispatch wordsC062..C06E and bank-write values1C010..1C018. These latest annotations are saved/validated; final checkpoint pending.

## Round 1 final — phase disassembly finished

**Incomplete; ready for commentary then redirect.**

ROM classification: 45.88% (60138 / 131088 bytes classified; 70950 bytes unknown).

9174 Code + 50964 Data. All363 classified regions carry evidence. Execution subset 3772 ROM starts / 4390 contexts; this is separate from classification.

| Physical 8 KiB bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 1840 | 136 | 6216 |
| 7 | 372 | 661 | 7159 |
| 8 | 21 | 0 | 8171 |
| 9 | 855 | 120 | 7217 |
| 10 | 434 | 381 | 7377 |
| 11 | 661 | 178 | 7353 |
| 12 | 2046 | 0 | 6146 |
| 13 | 396 | 155 | 7641 |
| 14 | 1908 | 46 | 6238 |
| 15 | 641 | 119 | 7432 |

Final state/map saved and validated; `round-001-final` generation/rebuild byte-identical=true, map SHA256 `ee8a5104b2b5379e7d103c7b35a5f724a489d55614ec37b04d4f43724444bc1c`. Input hash unchanged. [Handoff](handoffs/round-001-disassembly.md), [verification](round-001-final-verification.json), [unknown complement](round-001/unknown-complement.json).

Lead outcomes and broad progression limits are in [review](round-001/rejection-review.md), [scenarios](scenarios.json), [investigation](investigation.md). Side-scrolling journey and ending remain unvisited despite documented supported shortcut attempts. Do not claim all gameplay exhausted; redirect has concrete contracts to resolve. No toolkit issues found (0 bugs/suspected bugs/missing features; no toolkit blocker); [report](toolkit-issues.md).

## Round 1 commentary started

Prepared local commentary baseline from verified round-001-final, byte-identical=true. Scope: all 363 classified regions (9,174 code and 50,964 data bytes), plus honest unknown-boundary notes; source readability work in progress. Frozen baseline and prior evidence preserved. Current remaining scope: entire commentary/source/game.asm. Final editorial audit remains pending.

## Round 1 commentary complete

Current-source readability complete across all 328 code fragments, 35 data regions and 278 unknown extents; 641 scaffold summaries and 344 routine/structure units reviewed. Source has descriptive entry/branch, RAM/hardware/audio/actor-field symbols and mechanical/format comments. No current-source readability ranges remain. Unknown semantics and original structural ambiguity remain explicit; whole-ROM classification and final editorial acceptance remain incomplete.

Fresh verification byte_identical=true; source SHA256 `b23980afa05c216bf8f54bab9f782160de2098fd16285a7c75e32518d5167469`; reading-after.asm refreshed. Map and internal state byte-identical to frozen phase-1 baseline; input unchanged. An intermediate CPU-versus-physical data-label substitution was caught by verification, corrected using explicit CPU aliases, and successfully reverified. No toolkit issues found. [Handoff](handoffs/round-001-commentary.md), [verification](round-001-commentary-verification.json), [remaining meanings](../commentary/uncertainties.md). Next coordinator phase: redirect.

## Round 1 redirect started
Active attempt `analysis/redirect/r1-20261211-contracts/`; input final map and commentary unchanged. Following saved graph transition and fixed trampoline contracts, then independent audio/late-game avenues. Research remains phase redirect; no phase handoff or exhaustion decision yet.

Redirect material checkpoint: supported presentation completion RAM0430=6/0434=0 + timer0 advanced graph17 through THE JOURNEY to graph19 phase21 actual temple combat; snapshots, frame and contexts in `redirect/r1-20261211-contracts/journey-title-follow/`. Fixed76-byte INC entry prefixes share established stack/bank restore path. Audio command handlers/table plus finite event/noise/packed streams investigated; expanded song graph has2643 distinct consumer-decoded bytes with no record overlaps/code conflicts, and direct fixed audio streams recovered from pointer containers. Evidence in attempt frontier and parser JSON/scripts; proposals await independent disassembly classification. Late14 HP/timer alone repeated phase0D; corrected method follows fixedF38B field75/76 contract, patch75=30/76=0 reached stage15phase23 after160frames. Continuing that saved late transition. Exact unchanged unknown complement70950 in attempt unknown-ledger.json. No toolkit issues found; ROM/map/source unchanged.

Redirect third checkpoint: late stage15phase23 timer0 transitioned through phase28 and graph45 presentation to graph46phase21 combat; saved `late-stage15-follow/` snapshots/frames/contexts. Ending still unresolved. Following audio endpoint into PPU consumer produced31 structurally consistent zero-terminated packets (4206 union bytes) after localized rejection of2 invalid standalone pointer interpretations; see ppu-supported.json and preserved ppu-packets.json. Bank5 graph-scene54-word pointers/terminated lists/directPPU packets add534 union bytes with no code conflicts. Continue bank3 low-word scene consumer and phase21/late progression contract; combined batch not handed off yet.

Redirect fourth checkpoint: graph-scene bank3 service99E1/980E/9860 resolves low words as PPU pointers;25 additional packets546bytes parse with valid destinations/no code overlap. Stage19phase23 source-supported shortcut reachedphase8 then graph50 terminal narrative (YOU'VE D...), partial text captured before host termination; finishing bounded text now. Corrected journey premise: inherited BAAA034Dbit0=1 forcesphase21combat; graphBD18 sets034D=2,stage4/route4/node18. Testing fullphase4initializer with that evenflag, rather than equating temple fight with side-scroller. Durable frontier links exact recipes and evidence; all classification changes deferred.

Redirect fifth checkpoint: actual side-scrolling journey confirmed after even034Dflag initialization and precise intro-counter0493=15 completion. Source8128 normally iterates16 intro entries; final entry initializes object0700 then entersC0=4. Neutral/right+A/left+B12frames each exercised visible platform player and X56->64->48 (journey-active/step-2.png), with complete bounded paginated contexts and exit0. Ending bad-ending terminal text visited; good ending/credits unclaimed. Independent actor-header bounded inspection produced26 identity pointers and repeated8-byte state headers through8994 with no code conflicts; variable-stream schema being bounded before combined proposal handoff. Pagination incident closed, scripts capped, duplicate research responses preserved; no toolkit bug.

Redirect sixth checkpoint: actor header/table and actual encountered command contracts resolved;145 stream roots yield2971-byte closed local record graph, zero conflicts/overlaps/pending edges (actor-stream-graph-closed.json). Unsupported opcode4 target not forced code; no parsed record selected4. Side-scroller9-handler main graph and late phase23/phase8/palette/route helpers inspected coherently. Combined proposal now15693 previously unknown bytes (1662Code/14031Data), awaiting disassembly acceptance; map still60138classified/70950unknown. One source-supported good-ending gate experiment planned from savedstage19phase8, then combined batch handoff; no exhaustive global schema/state coverage required.

## Round1 redirect complete — ready combined batch
Good-ending gate96=4/031B=3F from savedstage19phase8 reachedgraph51/selector1D and visible WELL DONE RYUHI / YOUR MISSION IS; bad-endinggraph50 separately captured. Both artificial terminal narrative visits, no fullcredits/natural completion claim. Those actual text pointers exposed shared story/packet container; consumer-checked50 pointers and3309 payload bytes join final batch. Unsupported high-bit tile diagnostic corrected from8bit consumer semantics; shared terminal/header aliases retained.

Final proposals19102 previously unknown bytes (1662Code,17440Data); proposed union19492 includes390alreadyclassified same-role bytes; no Code/Data overlap. **Accepted new bytes0**; map/state remain60138classified (9174Code/50964Data),70950unknown. Input/map/source hashes unchanged. Commentary remains current/readable; final editorial acceptance pending. Seven ready leads with exact intervals/contracts/recipes in leads.json; handoffround-001-redirect.md. This is a ready-batch continuation, not terminal incomplete/exhaustion. No toolkit issues found. No archive/publish/delete/cleanup/ROM/toolkit/source/map edits.

## Round 2 disassembly — in progress
Input verified checkpoint round-001-final; baseline retained, not restarted. Reviewing seven READY redirect leads as a coherent batch, including ordinary callee continuations and saved compact execution contexts. Current accepted classification remains 60,138 / 131,088; 70,950 unknown pending independent structural review. Evidence directory: analysis/round-002. Prior commentary/source and redirect history retained. No toolkit changes or cleanup.

Round2 material checkpoint: seven READY proposals independently checked and accepted as Static structural roles: +1,662 Code/+17,440 Data =19,102 new classified bytes; current79,240classified/51,848unknown (60.45%). Existing regions/provenance preserved by subtracting overlap before annotation; map.validate passed and state/export saved. Independent exact-byte/grammar checks in round-002/independent-review.json, fresh34Code span decodes and contract-review.md. All5compact context artifacts rooted together (3467roots); connected discovery5363candidates, no budget exhaustion;1797new instruction candidates3766bytes under review. Historical impossible fallthrough1C215 remains excluded. Ordinary saved-bank call continuations included explicitly; active journey and terminal continuation are being exercised in bounded180frame scenarios from saved states. Remaining frontier: finish connected candidate validation, fresh runtime evidence, final map/counts/checkpoint and lead outcomes. Prior frozen commentary unchanged; new current-source commentary pending next phase.

Round2 connected batch accepted: +3,810Code bytes (1816instructions), including47ordinary saved-bank return-continuation bytes; fresh exact redecodes, no overlap. Current83,050classified/48,038unknown. 1332instruction starts matched saved artificial fetch contexts and use Observed;484useStatic. Complementary-branch1C2153bytes rejected narrowly and remain unknown. Accepted-connected.json/decode and connected-contract-review.md preserve review. Runtime active journey72actualframes reached playerX200,phase5; terminal continuation completed final text YOUR MISSION IS ACCOMPLISHED (selected image terminal-continuation.png). Several terminal chunks timed out and actual step counters are preserved in gameplay-results.json; requested72frames is not claimed as actual72. Later-area initialized shortcuts atstage7flag4 andstage13flag8 now being tested from clean saved phase4 recipe. Remaining concrete static continuation: inspect conservative same-bank ordinary-return contracts beyond fixed wrapper whitelist; do not assume arbitrary JSR returns or cross inline barriers.

## Round 2 disassembly — complete pass, ROM incomplete

ROM classification: 63.44% (83166 / 131088 bytes classified; 47922 bytes unknown).

| Physical8KiB bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 2053 | 3736 | 2403 |
| 7 | 485 | 7544 | 163 |
| 8 | 4292 | 42 | 3858 |
| 9 | 898 | 120 | 7174 |
| 10 | 434 | 4919 | 2839 |
| 11 | 818 | 1163 | 6211 |
| 12 | 2271 | 6 | 5915 |
| 13 | 429 | 155 | 7608 |
| 14 | 2011 | 46 | 6135 |
| 15 | 1063 | 1513 | 5616 |

Header16bytes classified separately. +23,028unique classified bytes =5,580Code+17,448Data; total14,754Code+68,412Data. All2387regions have evidence. Exact current complement: [round-002/unknown-complement.json](round-002/unknown-complement.json).

Seven READY lead outcomes all verified; accepted19,102unknown proposal bytes; all overlaps preserved. Connected/saved-context batch3810Code, fresh local-return/runtime85Code, partial scroll inline8Data/23Code. Historical1C2153byte impossible fallthrough remains unknown. Evidence: independent-review.json, contract-review.md, connected-contract-review.md, local-return-discovery.json, fresh-code-decodes.json, scroll-inline-target-decode.json. Static contracts independent of natural reachability. Existing provenance preserved; only exact actual artificial fetch roots use Observed. Execution metric is instruction-start/context evidence, separate from classification; see classification-report.json and fetch artifacts.

Gameplay active continuation72actualframes, terminal final message68actualframes (requested72;timeouts accounted), distinct initialized stages7/13each84actualframes. Recipes/results/captures in scenarios and gameplay-results/later-area-results. Later routes mostly repeat inspected code; no useful gain from longer unchanged play demonstrated. No exhaustive gameplay/natural ending/full credits claim.

map.validate successful; fresh checkpoint [round-002-disassembly-verification.json](round-002-disassembly-verification.json) byte_identical=true; mapSHA256548bad24ed5965cd5dfa448c929671976dad4b957bbf8aacfd8f506e423ff673; ROMSHA2563ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2unchanged. Prior frozen commentary/source retained; full current-source commentary pending next phase. Configured binary unchanged. No live runtime or capture; disk26GiBfree, no cleanup.

Next commentary then redirect: object dispatch9CE0extent/targets and level descriptors9DB6, background/collision stream consumersDA/DE, unsupported actoropcode4, remaining bank6/7data gaps, other bank6ending handler paths. Residual exact boundaries need ordinary structural investigation; no terminal exhaustion claim. [Handoff](handoffs/round-002-disassembly.md). No toolkit issues found; [toolkit report](toolkit-issues.md).

## Round 2 commentary — in progress

Preserved complete round1 commentary at analysis/round-001/commentary. Current map changed; preparing fresh verified baseline and carrying review by physical instructions/ranges. Remaining readability: all newly classified 5,580 code and 17,448 data bytes, plus changed dependencies; prior sound explanations retained. Editorial audit remains pending.

Round2 commentary material checkpoint: inspected every new saved decode plus compact structural consumers; retained 4,457 prior instruction starts and explained 2,672 new starts. Rendered all 14,754 code bytes explicitly; all 68,412 data bytes and 47,922 unknown bytes have retained/new format or boundary notes. 2,711 reviewed scaffold entries, 627 compact reviewed units, 153 new functional specifications. First and expanded symbolic batches verified byte-identical. Remaining: final verification, refreshed reading copy and handoff records; no semantic readability ranges remain. Final editorial audit pending.

Round2 phase commentary complete: all current source readable, 2,711 reviewed entries / 627 units; final byte-identical verification and reading-copy refresh passed. No pending readability ranges. Handoff analysis/handoffs/round-002-commentary.md; scope analysis/round-002/commentary-scope.json. Whole-ROM classification remains63.44%; final editorial audit remains pending.

## Round002 redirect active — r2-20261211-structure
Input current map548bad24, 83166classified/47922unknown; current-source readability gate met. Static structural journey lookup/descriptor batch begun; precise frontier at analysis/redirect/r2-20261211-structure/frontier.md. No accepted bytes or changed map.

Round002redirect material: journey bank4graph closes112ordinary/inline-return contracts,1072new instructionstarts2441Codebytes proposed; no conflicts. Independent lookupconsumer/endpoints support3302table/sprite/palette/HUD/columnbytes,606backgroundbytes,1356spawnbytes,102timedbytes and16inlinewords (dedup/unknown gainpending). One spritezero gap localized125B4; finaltimedgraph38bytesratherthan assumed16. Exactrecords in analysis/redirect/r2-20261211-structure/{journey-flow,journey-data-contracts}.json. Map/state/source unchanged. Independent opcode4/ending/fixedbankgap reviewactive.

Independent redirect checkpoint: opcode4exactE220entry remainsambiguous (operand-overlapASL/ORA versusadjacentE21Eroutine), but22inlinewordbytes+7zeropadding supported independently. Ending/fixed accepted-entrygraph128balancedreturncontracts supplies1070newstarts2109bytes forreview, excludeshistorical1C215; largerunsafe-prefixgraphnotproposed. Nextinline80F5/9D09andcustom9AADcontracts. Evidence analysis/redirect/r2-20261211-structure/frontier.md.

Round002redirect corrected static checkpoint: immediateflag/branch-edgeconstraints remove historical1C215 and9B02falsefallthrough; 2109intermediate endingcount superseded. ExplicitDD8A/E4A5/DFAD/E614samebank returncontract from primarybody and9D09four-way dispatch now supplies1798safe newstarts3496bytes; journey1072starts2441bytes unchanged. Larger rooted coherent prefixes are separately underreview (notblanketrejectedbyreturnproof). Boundaryaudit found two operand-overlap artifacts; 9C65zero-path ambiguous interval will remainunknown unless independently resolved, and9CEBfalsefallthroughwillnotbeproposed. D056two additional5targetinlinecontainersD746..D754/D970..D97C nowrecorded; handlerfollowactive. Exactprimaryartifacts andfrontier in analysis/redirect/r2-20261211-structure.

Redirect selected-handler checkpoint: D056subsidiary5/5/2/4targettables andcoherentstate/trajectoryprefixesresolved.32instruction known-immediatebank5bursts preserve10,11temporarycontextand12,13afterC00Brestore. Diagnostic5906newstarts11579bytesnotyetproposals. New concrete servicetables: bank4base8015/45words;bank6base8016/25words, targetauditnext. No fullAF50..BF64genericdataassumption. Durablefrontier/primaryartifacts underanalysis/redirect/r2-20261211-structure.

Redirect service/lookupresult: bank4service45words+bank6service25words verified;4actiondispatchers explicit16worddomain and5modestatehandlers followed. Diagnosticnewcodebank44962/fixed-ending12345bytes, pendinglocalizedoverlapexclusions. B000..BF64data3940bytes independentlyanchored:19headers/19words/19paired16records,20inputpairs,9collision8rows,presetrefs,fullyinspectedgenericnoncodepalette/selector/pairedstreamtail. Plus4palettehighnibbles9B02. AF50..B000remainsunknownunrootedmixedcode. Finalcombinedproposalunion/conflictauditnext; evidence analysis/redirect/r2-20261211-structure/ending-data-contracts.json.

Finalredirectaudit: narrowedDE88returnprecondition usesaccepted88,06,00record14AA8andstage<7; excludessecondary/opcode4claims. Newbank4B45F->fixedE21E->B462andB5FD->DC5B->B364/B633contractsresolvefixedCodeunder8,9context. Finalproposal27982unique/27791new=18055Code+9736Data;191alreadyData. Fresh313Codegroups/9002startsredecodepassedexactboundaries,0conflicts/controltoData. Acceptednew0,currentunknown47922;ifaccepted20131. Method/lead/handoffpackagingnow; nofurtherprobeor terminalexhaustionclaim.

Round002redirect complete_ready_batch. Handoff analysis/handoffs/round-002-redirect.md and3READY IDs saved.27791newproposed=18055Code+9736Data;191oldData,27982union; accepted0,current83166classified/47922unknownunchanged. Fresh313Codegroups/9002starts audit0issues/conflicts/controltoData. AllStatic, no terminal exhaustion, no active runtime,26GiBfree,no toolkitissues. Source/readability unchanged; final editorial pending.

## Round 3 disassembly — in progress
Input checkpoint round-002-disassembly;83,166classified/47,922unknown. Three READY coherent proposals undergoing independent boundary/bank/stack review; rooted prefix claims evaluated separately from whole-function returns. Frontier analysis/round-003/frontier.md. Existing work preserved; baseline not restarted.

Round3 material batch independently accepted: +18,055Code/+9,736Data=27,791new unique classified bytes.110,957classified/20,131unknown (84.64%). Fresh313groups/9,002exact starts and bounded record grammars validated; existing provenance/overlaps preserved. DE88 narrow conditional contract does not assert universal return or every caller selecting88; structurally coherent caller continuations reviewed independently. map.validate/save/export passed. Bounded distinct initialized stage3/17 mechanics running; current-source commentary pending.

Round3 residual easy gain: +6,507Static generic Data at15626..16BB2 and16BD7..16FB6 after103bounded64-byte windows, repeated packed data/pointer patterns, known Data neighbors and reference/control-conflict checks. Exact schema/consumer ownership unresolved without making code/data ambiguous. Current117,464classified/13,624unknown (89.61%). Stage3/17 alternatives each84actualframes exercised initializer/action states with right+A then left+B; zero unknown ROM fetches. Rendering is partial and stage17 lacks visible player; these remain attempted shortcuts, not verified distinct successful stage visits. Existing stages7/13/terminal coverage retained.

## Round 3 disassembly — complete pass, ROM incomplete

ROM classification: 89.61% (117464 / 131088 bytes classified; 13624 bytes unknown).

| Physical 8 KiB bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 2053 | 3736 | 2403 |
| 7 | 485 | 7544 | 163 |
| 8 | 6702 | 948 | 542 |
| 9 | 3543 | 4152 | 497 |
| 10 | 434 | 7457 | 301 |
| 11 | 818 | 5132 | 2242 |
| 12 | 6376 | 164 | 1652 |
| 13 | 3421 | 4095 | 676 |
| 14 | 6690 | 211 | 1291 |
| 15 | 2287 | 2048 | 3857 |

Header16 bytes classified separately. Total32,809Code+84,655Data. Gain34,298=18,055Code+16,243Data. All2,772regions have evidence. Exact complement [round-003/unknown-complement.json](round-003/unknown-complement.json); counts [round-003/classification-report.json](round-003/classification-report.json).

Three READY R2 leads verified as coherent combined batch27,791new bytes after fresh313Codegroups/9,002exact instructionstarts, independently reproduced record bytes/grammars and primary contract review. +6,507generic noncode Data from103bounded64-byte windows, repeated packed patterns/pointer runs and Data neighbors; references and direct control conflicts checked. Exact schema/ownership uncertainty is separate from noncode evidence. Static only; prior classifications/provenance preserved. Evidence [contract-review](round-003/contract-review.md), independent-audit.json, data-review.json, accepted-proposals.json, residual-data-review.json. Coherent prefixes and independently coherent post-call actor-field continuations are not universal-return claims. DE88's narrow88 record calling precondition is not asserted at every caller. Bank4E21E remains distinct from ambiguous bank5E220; opcode4 stays blocked. Historical1C215/9B02 falsefallthrough and overlapping instruction components excluded.

Bounded representative alternatives stage3/flag2 and17/flag16 each84actualframes from clean supported initializer, with right+A then left+B and continuation; observed phase5/action updates and partial rendering, final visible player absent. Both recorded attempted rather than claiming successful distinct stage visits. All collected ROM fetch contexts already classified; no new execution gain. Prior broad stage7/13 and terminal visits retained, no unchanged startup replay. Current full connected ordinary/shared families already packaged; TXS/custom-stack941A/A234/A47D and transient D7B1/DA19 continuations retain localized missing stack/phase premises. Other exact residuals are ordinary redirect work, not terminal exhaustion. No new live captures/processes remain.

map.validate passed, state saved/exported; fresh checkpoint round-003-disassembly byte_identical=true. Map/stateSHA2564aaa80d082c9cbb5242706a10d8e5ba6e9f5202f90e1ac2cea92c5b605d96bf1; ROMSHA2563ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2unchanged. Prior commentary preserved; full current-source commentary required next, final editorial pending. No toolkit issues found:0confirmed/suspected bugs,0missing features,no blocker; [toolkit report](toolkit-issues.md). No toolkit/ROM edits, publishing, cleanup or deletion.

## Round 003 commentary started

Current checkpoint round-003-disassembly; map/state SHA256 4aaa80d082c9cbb5242706a10d8e5ba6e9f5202f90e1ac2cea92c5b605d96bf1. Round 2 commentary frozen in analysis/round-002/commentary before fresh baseline preparation. Carry valid physical comments/symbols and review; new scope 18,055 Code +16,243 Data bytes. All changed source and dependencies pending; final editorial audit remains reserved.

Round003 commentary first batch:2585newCode bytes through physical$0132D4 reviewed; prior7129instructionstarts carried by identity,705meaningfulunits. Source verified byte-identical fa302e77dea133d92eadabd7d895149a75123c0f3df53092c17bf8f25db08c1d. Exact pending frontier analysis/round-003/commentary-scope.json;345pending scaffold entries; all newData and remaining newCode/dependencies still active.

Round003 commentary secondbatch:5055newCode bytes(allbank4newCode) +all16243newData reviewed,865meaningfulunits; fresh byteidentical source f3af59069a277cd7bd5481fd1e5b99a207b1b50a23da16da71e9c5e9599ec36d.240pendingCode entries, exactremainingrange inventory inround-003/commentary-scope.json, bank6/fixed13000Codebytes stillactive.

Thirdcommentarybatch:12152newCodebytes reviewed (allbank4/bank6),all16243Data;1024units. Freshbyteidentical source5fba89c5966958e71599d77ba6267ad988528afc6d6060fbbf60a46dadd9664b;127pendingentries=5903fixedCodebytes. Exactfrontier round-003/commentary-scope.json.

Fourthcommentarybatch:all18055newCode and16243newData functionallyreviewed;1173units;0pending scaffolds; source191d1502dafe67a5db82acc331ab0f4559d31e4a64a19127c2fca74d3c45cf8abyteidentical. Naming/dependency andfreshhandoff gatesstillactive.

## Round003 commentary complete

Fullcurrent-source readability/naming gate complete:3055scaffolds/1173meaningfulunits,all18055newCode+16243newData,0pendingranges. Freshbyteidenticalsource d42103de3d46ebd7310fef8b7f4c5d6dc0a3f1a3f7b43704e4bb2bff9870528d; readingcopyrefreshed; map/state/ROMunchanged. Fullscope/namingassessment round-003/commentary-assessment.json; handoff handoffs/round-003-commentary.md.479functional specs/426actorfieldoperands/1289control labels. Changeddependencies andconcrete inheritedalias defect corrected; DE88conditionalpremise andbank4/bank5distinctions preserved. WholeROM89.61%remainsincomplete, finaleditorialauditreserved.

## Round003 redirect started

Active attempt redirect/r3-20261211-residual. Current-source commentary gate complete; input map/state4aaa80d082c9cbb5242706a10d8e5ba6e9f5202f90e1ac2cea92c5b605d96bf1/source d42103de3d46ebd7310fef8b7f4c5d6dc0a3f1a3f7b43704e4bb2bff9870528d.117464classified/13624unknown. Exact complement copied unchanged into attempt. Initial frontier: bank6/7/fixed residual separation; localized custom stack and mapper phases; mixed AF50..B000; trailer/signature; overlap components. Prior supported contracts reused; no inherited universal DE88 or natural-entry requirement. Research only; no map/source/ROM changes.

Round003 redirect materialbatch1: durable redirect/r3-20261211-residual/method-review.md records corrected TXS structural-vs-return distinction, A47D conditional ordinary path, and branch-aware fixed-window mapper5 method. Exact configured-binary decodes in localized-primary.json/contracts-primary.json. Current frontier is exact connected-path/restore/conflict review plus E900 bounds, then independent residual candidates. These are active research findings, not classification; map/state/source unchanged.

Round003 redirect materialbatch2: current accepted Code indexed at16131starts with0boundaryoverruns; independent generic-data candidates1C5FB..1C75B,1E90F..1E950,1FC4C..1FD30, and split mixed1EA43..1F350 inspected against current references/neighbors. Rooted F320 helper found via accepted JSR17C15; exact AND0F lookup extent16bytes. Primary rawwindows/decodes and localized split rationale in active attempt method-review.md. Continuing connected contract/conflict validation and independent patterns; no classification changes.

Round003 redirect materialbatch3: branch-aware D7CA/DA2C fixed-window bursts close through explicit C00B restores; Y5/saved-A contract from E985 independently opens CFBC pointer suffix. flow-primary.json records825instruction/context records covering581unknownbytes before final overlap audit, with actual DE88 barriers retained. Currentunknownreferences indexed once; independent regular tile/selector/pointer slivers inspected, mixed intervals split locally. Decisive primary artifacts and currentfrontier in method-review.md. Continuing exact grouping/conflict review and remaining connected header/dispatcher contracts.

Round003 redirect materialbatch4: exact identity38/selector1B header855C->stream90B0 opcode1->88,06,00 plus bank3ordinal0 soundreturn resolves D013 conditional return for A53A and opens rooted1A54F RTS. actor-return-contract.json records actual pointer/header/body bytes and preconditions; universal DE88 explicitly unclaimed. Prior9D09 finitefourhandler contract reused under bank6. Final connectedgraph/conflict packaging and exactindependent Data splits underway.

Round003 redirect materialbatch5: exact proposalunion5326unknownbytes=872Code/4454Data across31Code+36Data intervals;0Code/Data conflicts/0overlaprejections. AF50 andfixedsprite helpers gained independently supported static RAM/control/table contracts, natural entry unclaimed; mixedseams excluded. Trailer exactfivebyte indexedlookup isolated. Proposals/summary + boundedbytewindows currentrefs saved; actualaccepted0/mapunknown13624unchanged. Independentdecodeaudit and lead/handoff recording next; no terminalexhaustion.

Round003 redirect complete with combinedreadybatch: R3-STRUCTURAL-SUFFIXES/R3-RESIDUAL-DATA,872Code+4454Data=5326proposedunknownbytes,0accepted. Final36Codegroups split at exactcontextchanges+36Datagroups;438freshinstruction/context decodes0issues/conflicts. ROM/map/stateunchanged; actualunknown13624. Exactunknownledger/currentrefs/methodreview/selectedheadercontract retained in redirect/r3-20261211-residual. No activeprobes/captures, no toolkitissues, no terminalexhaustion. Next independentdisassemblyreview ofbothleads together, then current-sourcecommentary/redirect.

## Round004 disassembly started

Input checkpoint round-003-disassembly; map/state 4aaa80d082c9cbb5242706a10d8e5ba6e9f5202f90e1ac2cea92c5b605d96bf1. Independent review active for R3-STRUCTURAL-SUFFIXES and R3-RESIDUAL-DATA, proposed872Code+4454Data. Current frontier: primary exact control/stack/mapper and unrooted RAM/copy contracts, bounded data windows and conflicts; accepted0. Current-source commentary preserved, final editorial pending.

Round004 independentreview materialbatch:438freshinstruction/contextdecodes and4454fullData bytes match. RootedTXS,conditionalA47D,explicitC00B phases,selectedidentity38 header andfinitePPU/OAM contracts reviewed. Acceptable5325bytes=871Code+4454Data;localized1AF69RTS withheld because C0CCordinal2 graphreturn unproven (walker universalwrapper assumption corrected). FixedF853 pointerindex0 andninevalidpointers distinguished; no full16entrydomainclaim. Evidence round-004/independent-review.md. Annotation/validation checkpoint next; no runtime replay or Observed claims.

Round004 orchestration correction: initial map.annotate rejected missing required id before any mutation. Shell then made byte-identical input-only checkpoint round-004-disassembly with prior map hash; preserved as premature historical artifact, not pass result. Adding explicit id0 and fresh final checkpoint round-004-disassembly-verified; toolkit behaved as documented, no issue.

## Round004 disassembly complete — incomplete ROM

ROM classification: 93.67% (122789 / 131088 bytes classified; 8299 bytes unknown).

| Physical8KiBbank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 2114 | 3978 | 2100 |
| 7 | 485 | 7638 | 69 |
| 8 | 6805 | 1007 | 380 |
| 9 | 3543 | 4320 | 329 |
| 10 | 475 | 7619 | 98 |
| 11 | 818 | 5132 | 2242 |
| 12 | 6502 | 216 | 1474 |
| 13 | 3517 | 4117 | 558 |
| 14 | 6905 | 664 | 623 |
| 15 | 2516 | 5250 | 426 |

Header16Data counted separately.33680Code+89109Data;5325gain=871Code+4454Data;73new annotations, all2845regions have evidence. Static only; execution coverage unchanged/no new fetches. R3 both leads verified with localized1AF69RTS exception: C0CCordinal2 bank5 graphreturn remains unresolved. F853 index0 and separate sprite/PPU pointer domains corrected, not blanket16entry sprite table. Independent evidence round-004/independent-review.md; counts/complement classification-report.json/unknown-complement.json.

map.validate passed; state saved/exported; fresh checkpoint round-004-disassembly-verified byte_identical=true. Map/stateSHA256866bca3303add36a1ef5ff5abd192a04496fb03d14f0ad95f76d6ad8a830feb8; inputSHA2563ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2 unchanged. Earlier round-004-disassembly checkpoint is preserved premature input-only artifact, not current result. Full current-source commentary required next; prior readable source preserved, finaleditorialpending.

No unchanged gameplay replay: existing successful stages7/13/terminal and failed3/17 routes retained. No newly discriminating method arose; remaining mixed/code overlaps, stack941A, bank5opcode4, selectedDE88 and isolatedsignature/trailerbytes require redirect, no terminalexhaustionclaim. No toolkit issues found;0confirmed/suspected bugs/grounded missing features, no blocker; [toolkit report](toolkit-issues.md). No ROM/toolkit edits, livecaptures, publishing, deletion or cleanup.

## Round004 commentary started
Current verified map/state866bca3303add36a1ef5ff5abd192a04496fb03d14f0ad95f76d6ad8a830feb8; checkpoint round-004-disassembly-verified. Preserved prior complete source/review under round-004/commentary-prior. Scope871newCode+4454newData and affected CF/AF92/F853/AF59/mapper-return dependencies. Current frontier: fresh baseline and physical carry; no readability completion claimed.

Round004 commentary material batch: integrated all871newCode and4454newData into independent source; carried prior physical comments/symbols/units,3096scaffold records/1246units reviewed. Added65functional specs and36data boundary/role notes. Corrected story tile vs sound names, pickup inline dispatch and local OAM roles against adjacent consumers; CF net4/5, AF92 caller-A slot17, AF59 withheld byte and split F853/PPU domains documented. Material rebuild byte_identical=true; final dependency/prose and fresh fullscope gate active.

## Round004 commentary complete
Allcurrent33680Code/89109Data/8299explainedUnknown covered;3096scaffold entries/1246units reviewed,1173priorunits carried+65functional+8Dataunits. Reviewed all871newCode/4454newData and affecteddependencies;0readability/namingbacklog. Freshbyteidentitytrue; source1d7595c4b062da99c9c6c44c1b00124e785ab3ddb74f6ae7ab1e77c90f891eab; readcopy refreshed; immutable round-004-commentary-verification.json/fullscope round-004/commentary-assessment.json. Handoff round-004-commentary.md. CF4/5,AF92slot17,F853splitdomains,AF59unknown,conditionalA47D,TXSdestination and exactmappercontexts corrected;D013mechanicalinitializer with local downstreamheadercontract. No map/ROM/toolkitedits, captures, publishing,cleanup orfinalaudit. No toolkitissuesfound. Redirect next; ROM93.67%,finaleditorialpending.

## Round004 redirect active: r4-20261211-contract-review
Input verified checkpoint round-004-disassembly-verified, map/state866bca3303add36a1ef5ff5abd192a04496fb03d14f0ad95f76d6ad8a830feb8;8299unknown. Current-source commentary gate complete. Exact complement copied unchanged; frontier AF59 role/return premise, residual independent constraint and localized rejection review. No map/source/ROM/toolkit mutation or runtime replay.

Round004 redirect material batch1: actual17999words B98F/B511/B9EB correct erroneous B983/B911/B1EB rejection. GraphState0 finite B98F initialization + balanced C48B/shared mapper restore supports localized AF59 RTS; fresh primary af59-primary.json, reasoning method-review.md. Current16568instruction index0overruns and exact residual references expose independent1199B40byte setup-choice table and patterned residual windows for next batch.

Round004 redirect material batch2: pattern-primary.json full33candidate windows supports independently bounded1199B setup-choice Data, repeated text/PPU/lookup fragments and homogeneous FF splits; mixed intervals kept split. New code inspection identifies connected bank3 scene/PPU/palette helpers and8D30/F790 graph plus closed192CC/19469 record/clock routines. Exact graph/table/context audit active; no map/source changes.

Round004 redirect batch3: accepted inline StoryStateDispatchWords explicitly points808E/80CD/823B; seven-way presentation table exposes84B9/84EE; branch/known PPU/OAM/finite helper contracts support broad connected Code candidates.8D30 graph tables5/19/10 now decoded correctly; mixedCE5E/CEC5/CF4F excluded, BCB5 anomalous pointer loop insufficient. Exact primary scene-targets-primary.json, durable method-review.md. Frontier proposal/conflict audit plus independent bank6AF clock/reset contracts.

Round004 redirect batch4: bank6 phase/reset graph8532/8543/85AF/AEA6 resolves actualinline entriesAFDD/AFEB, finite8576/AFC0/AFCE, narrowAF90 LDA0 beforeAF92, exactAF61 five3byte rows, and E107 sixpointer PPU contract/exact3newpackets. Closed0360 clock/record pair192CC/19469 supported independently. Exactaf-graph-primary.json and method-review.md preserve contracts/barriers. Proposal audit active; no runtime or map mutations.

Round004 redirect batch5 combined audit:30Code intervals1954bytes/895starts +72Data intervals1284bytes=3238proposedUnknownbytes,0overlaps/overruns/existingconflicts/directunresolved or operandtargets. Actualaccepted0; current8299unknown unchanged. Sourcegraph/finitecontracts recorded method-review.md; BC40 target9076/8A03 actuallyexistingoperandentries, BCB5 pointeranomaly,94C1 selectedservice/overlap and9B0E operandbase retainactualbarriers. Ordinaryreadybatch packaging; no terminalclaim.

Round004 redirect phase complete: analysis/handoffs/round-004-redirect.md; three readyIDs R4-AF59-RETURN/R4-SCENE-PHASE-CODE/R4-PATTERNED-RESIDUAL-DATA combined3238proposedbytes(1954Code1284Data),actualaccepted0/current8299unknownunchanged.895decodeaudit0issues; exact278pieceledger coversall8299bytes,5061unproposed. HashesROM/map/state/current-sourceunchanged. No terminalexhaustion or finaleditorialclaim. Independentdisassemblynext. No toolkitissuesfound,0confirmed/suspected/missingfeatures,no blocker; no activeownedruns.

## Round005 disassembly started
Input round-004-disassembly-verified; map/state866bca3303add36a1ef5ff5abd192a04496fb03d14f0ad95f76d6ad8a830feb8. Scope three R4 ready leads,3238proposedbytes=1954Code+1284Data; accepted0. Exact frontier corrected AF59 primary inline targets/finite return, rooted scene/phase inline graph and closed0360 helpers, full bounded Data windows plus existing/proposed conflict audit. Phase checkpoint round-005/phase-checkpoint.json. Prior complete commentary preserved; new full commentary follows accepted changes.

Round005 independent material review:895freshnew/16568existing instruction starts,1284fullData bytes and72neighbor windows,0overlap/direct-control/operand/endpoint conflicts. CorrectedAF59 actualB98F/B511/B9EB and finite selected stack/mapper return independently confirmed; story/phase inline graphs,PPU/OAM/palette and0360record contracts reviewed. Found redirect13FD7B4misdescribed asFF: narrow suffix13FD8+19,withhold1byte. Supported3237=1954Code+1283Data; accepted0pendingannotation. Evidence round-005/independent-review.md.

## Round005 disassembly complete — incomplete ROM

ROM classification: 96.14% (126026 / 131088 bytes classified; 5062 bytes unknown).

| Physical8KiBbank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 3544 | 4617 | 31 |
| 7 | 526 | 7650 | 16 |
| 8 | 6805 | 1047 | 340 |
| 9 | 3543 | 4363 | 286 |
| 10 | 475 | 7715 | 2 |
| 11 | 818 | 5173 | 2201 |
| 12 | 6803 | 263 | 1126 |
| 13 | 3635 | 4262 | 295 |
| 14 | 6905 | 760 | 527 |
| 15 | 2580 | 5374 | 238 |

Header16Data counted separately.35634Code+90392Data;3237gain=1954Code+1283Data;102newannotations,all2947regionshaveevidence,andallpriorregionsunchanged. Staticonly,no newfetches. ThreeR4leadsverifiedwithlocalized13FD7B4exception: actual19FFsuffix13FD8..13FEBexclusiveaccepted. CorrectedAF59B98F/B511/B9EB conditionalfinite/stack/mapperreturnaccepted; story/phasegraphinline5/19/10tables,PPU/OAM/palette helpers,closed0360routines reviewed. Clocksecondfielddoesnotincrement. Evidence round-005/independent-review.md,instruction-audit.json,classification-report.json,unknown-complement.json.

Synchronous102annotations/map.validate/save/export succeededbeforefreshcheckpoint round-005-disassembly. Freshbyteidentical=true;map/stateSHA256bea9f662d7ab62090f968386bef1eafe203c27e7c274c5f3c63e8534f9d20a03;inputSHA2563ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2unchanged. Fullcurrent-sourcecommentaryrequirednext;priorreadablesourceunchanged/preserved,finaleditorialpending. No terminalexhaustionclaim.

No unchangedgameplayreplay;artificial7/13andbothterminalvisitsretained;3/17partial/no-visible-playerattemptspreserved. Newpresentation/phasefieldsdonotsupplyadistinctsupportedplayerinitializer. ResidualBC40operandoverlaps,BCB5pointeranomaly,94C1selectedservice/overlap,9B0Eoperandbase,941Acustomstack,bank5opcode4andDE88selectedheadersremainlocalizedredirectquestions. No toolkitissuesfound;0confirmed/suspectedbugs/groundedmissingfeatures,noblocker;[toolkitreport](toolkit-issues.md). No toolkit/ROM/sourceedits,publishing,deletion,archiveorcleanup.

## Round005 commentary started
Checkpoint round-005-disassembly. Full current readability active: 1954 new Code +1283 new Data and affected dependencies; carry valid prior physical comments/review. Exact frontier analysis/round-005/commentary-frontier.md.

## Round005 commentary completed

Full current-source readability is complete: 35634 Code, 90392 Data and 5062 explained Unknown bytes. All 1954 new Code /1283 new Data bytes reviewed, with valid prior physical comments, names and all1246 prior meaningful units carried. Current scaffold3123 reviewed records,1333 meaningful reviewed units;73 functional specs and161 new control labels. No pending readability or naming ranges. Prior complete commentary retained under analysis/round-005/commentary-prior and commentary-prior-active.

Fresh byte-identical verification passed; reading-after.asm refreshed. Map/state SHA256 bea9f662d7ab62090f968386bef1eafe203c27e7c274c5f3c63e8534f9d20a03. Source SHA25645425eb630d355d168fbc04667b5d847d0c5c5068ffbddcdef28f6b6c86ac56b. Immutable analysis/round-005-commentary-verification.json; full current inventory and physical carry assessment analysis/round-005/commentary-assessment.json. Final editorial audit remains pending; ROM classification96.14% remains incomplete.

Named/explained story substate transitions, fades, palette subtraction, packed OAM, text/scroll suffixes, tile-bit helpers, five/nineteen/ten-way selection graphs, finite bit-row PPU helpers, fixed F790 selection checks, bank-six reset/parameter/message dispatch and 0360 record helpers. Scene and selection fields, CPU lookup bases and record offsets use mechanical symbols. Actual second0360 field is compared/stored without increment. Record pointer offsets do not use actor-field aliases.

Affected prior AF59 explanation corrected: under GraphNode=GraphState=BE=0, BF=6 and valid stack, actual B98F/B511/B9EB inline words select the finite B98F helpers and restore bank six. No universal wrapper return or natural caller claim. B9C9 clears63..6A then B98F writes GraphState. E107 has six pointer words in two three-word groups; subsequent encoded data remains locally unresolved. Only13FD8..13FEB exclusive is19FF; preceding13FD7 B4 remains Unknown. CE5E/CEC5/CF4F/AF8F mixed seams preserved.

Unknown game meanings, natural callers, complete selector domains, generic data partitions and original ownership remain explicitly limited near source. No new semantic investigation was necessary; the existing residual redirect questions remain in the disassembly handoff. No readability backlog or newly invented codec/domain. No toolkit issues found; no blocker, ROM/map/state/toolkit edits, runtime runs, publication, final audit, deletion or cleanup. Disk free26GiB. Source/assets/state/traces remain local.

## Round005 redirect active
Attempt `analysis/redirect/r5-20261211-residual-contracts`; source/readability gate complete, map bea9f662. Exact residual 5062 bytes. Investigating narrowed residual contracts and primary rejection scope; no map/source/runtime changes.

### Round005 redirect material batch1
Fresh configured-binary residual-primary and candidate-audit at r5-20261211-residual-contracts. Current accepted index17463starts,0overruns. BCB5 is near-duplicate of accepted BC6E's two-object RAM updater; its actual differing ADC(E8),Y changes second pointer but does not leave bounded RAM or invalidate finite two-pass/control/stack structure. This corrects an algorithm expectation rather than tolerating arbitrary syntax. Independent tile/attribute PPU queue8AE1/8E71/8FAB and bank6 closed record/state/display helpers have precise local branch starts; first candidate audit14/15close direct targets, only AD41 opens six-byte EA3A helper. Further service/boundary/overlap review ongoing, no proposals finalized or map/source/runtime edits. Frontier: discriminate94C1 selected-service vs inert C060 seam, follow EA3A and connected bank5 interpreter/table opportunities; no terminal claim.

### Round005 redirect material batch2
New bank5 root correction: immutable14025dispatchwords actually8196/B000/B980/B3EA, providing encoded B000/B3EA service entries. Traversal graph-primary746starts/1526bytes not yetproposal; malformed B2E5/B313tabletargets intoacceptedData and C0EF/B4FCoperandtargets localized. Other handlers remain independently testable. EA3A exact6byte latch setter opensAD41 state transition; mechanical PPU8E71, coordinate9DC0, countedA659services support independent helpers. Currentfrontier encoded-handler wrapper/header contracts, exact partial seams and pointedData splits. Primary/methodreview saved; no map/source/runtime changes or terminalclaim.

### Round005 redirect material batch3
Wrapper/header primary and outcomes durable in method-review: C062/C064scratchsave/restore,C066controller,C056finite16copy,C0F6finite2actorscan;C09CconditionalBBA2return,C0EC/C0E8/C0EAlocalreturnpreconditions. Identity38selected5/7/1B/1Cheaders resolve88/06/00;selector1duration12 is datafield variant within same highbitrecord directcommit, notnewstackoperation.94C1split aroundC060/FF. Draft2361Code/34spans retains3unresolvedbranches nearC0EFcall for narrowing; notfinalproposal. Frontier branchlocalization+noncodecontainers+exactaudit. No runtime/map/source changes.

### Round005 redirect material batch4
Draft2423Code37spans/0overlap-boundary-directtargetissues. ActualC0EFcallbarrier retained;177E1..17834excluded, independent17834suffixsupported byfiniteC0F6;B4FCcallunknownbut176AF99byteclosed28bytecopy/actorinitializer independentlysupported. Additionalfinite17152/17964/17985/17AEDgraphstatehelpers. Datafrontier split17481..17501fromPLPseam;B46FbaseoverlapsoperandbutDC3selectsrealFF224Apacket, no universalpointerdomain.1725Drealpairs selectedY>=2 likewise separateoperandbase. Currentfrontier boundedData/conflictinspection thenotheridentifiedavenuesdisposition. No runtime/map/sourceedits.

### Round005 redirect material batch5
Sound9B0Ecorrected usingactualboundedA0A..0D/identity38index38..3B readingacceptedDB66..69Data21/21/08/08; baseoperanddoesnotrejectactualindexedcells.17additionalCodebytes, DB10customstackprefixretained. Draft2440Code38spans +584Data9spans=3024proposed, actual5062unknownunchanged. Datawindows/neighbors/current+proposedrefs audited0control/overlapconflicts; excludesPLP/mixedseams. Frontierfinalexactincomingoperand/conflictaudit+rolecontracts+deferredavenue dispositions thencombinedhandoff, notterminalassessment. No map/source/runtimechanges.

### Round005 redirect material batch6
Overbroadoperand-veto corrected with primarycontracts: C0EF=LDXBEE6,Y then13INCBE selectsbank6ordinal13/882AimmediateRTS; callerY24/28readsacceptedbank5PPUDataandA/Y/stackpreserved. B4FC=TSX/STA A3/STA A4/RTS, callerreloadsX. BothalreadyclassifiedCodebytes have supportedsecondaryentries; caller3024draft expands pendingrefreshaudit. Method/primarydurable. Frontier boundedBC40alternateentrycheck, thensecondarytarget-awarefinalaudit. No runtime/map/sourcechanges.

### Round005 redirect material batch7
Exactsecondary-entryproof opens115callerbytes: C0EF LDXBEE6,Y rejoinC0F2/13INCBE/882ARTS and B4FC TSX/STAA3/STAA4/RTS. ActualC0EFY28/23readsaccepted17F1E/17F19Data; noSPmutation. Final3139proposed=2555Code37spans+584Data9spans,1266newstarts/17463existing,0issues;2explicitsecondarytargetexceptionsalreadyCodebytes. Actualunknown5062unchanged,conditionalresidual1923. BoundedBC40review stillfails independentBRK/indirectread/DCPRAMrolecontract, notmereoverlap. Frontierleadupdates/deferredreasons/handoff, notterminalexhaustion. No runtime/map/sourcechanges.

## Round005 redirect ready handoff
Three ready leads persist: R5-ENCODED-ACTOR-GRAPH1517Code, R5-CLOSED-HELPERS1038Code, R5-BOUNDED-DATA584Data. Final3139proposed/0accepted; actual5062Unknown, hypothetical1923residual. 1266newstarts vs17463current,0auditissues with exactly2primary-supported secondary target entries. Handoff analysis/handoffs/round-005-redirect.md; checkpoint ready_handoff. No terminal assessment, no toolkit issues, no map/state/source/ROM/runtime edits.

## Round006 disassembly complete — incomplete ROM

ROM classification: 98.53% (129165 / 131088 bytes classified; 1923 bytes unknown).

| Physical8KiBbank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 3561 | 4617 | 14 |
| 7 | 526 | 7650 | 16 |
| 8 | 7133 | 1047 | 12 |
| 9 | 3609 | 4370 | 213 |
| 10 | 475 | 7715 | 2 |
| 11 | 2335 | 5750 | 107 |
| 12 | 7081 | 263 | 848 |
| 13 | 3814 | 4262 | 116 |
| 14 | 7000 | 760 | 432 |
| 15 | 2655 | 5374 | 163 |

Header16Data separately. 38189Code+90976Data;3139gain=2555Code+584Data;46newannotations;all2993regions have evidence and all prior regions unchanged. Three R5 leads verified. Fresh1266new/17463existing instruction starts and584Data immutable bytes independently reviewed: zero issues, exactly two supported existing-Code secondary entries. Static only; no new fetches or natural reachability. See [independent review](round-006/independent-review.md), [audit](round-006/instruction-audit.json), [counts](round-006/classification-report.json), [unknown complement](round-006/unknown-complement.json).

Synchronous46annotations/map.validate/save/export succeeded before fresh checkpoint round-006-disassembly, byte_identical=true. Map/stateSHA256 e6f421a15957a0eb5570d2025783fc02604b198b9b02369dbd1f53076f268592; unchanged inputSHA256 3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2. [Verification](round-006-disassembly-verification.json). Full current-source commentary required next; prior source preserved/unchanged, final editorial pending. C0EF secondary LDX/13INCBE/882ARTS and B4FC TSX/latch/RTS must be explained without rewriting primary layout. B821 Y23 is a health-clamp witness, not universal incoming Y. BCB5 actually clears for middle08..F7 band and uses indirect pointer advance; preserve exact semantics.

No unchanged gameplay replay: artificial7/13 and both terminal narratives visited;3/17 unsuccessful routes preserved. Actor script graph offers no distinct player initializer. Residual1923bytes need localized redirect after commentary: BC40 uncorroborated BRK/DCP role, B2E5/B313 conflicting Data targets, custom-stack/PLP seams, unselected headers, bank5opcode4/E220 and mixed boundaries. One substantial easy-gain pass, not terminal exhaustion. No toolkit issues found:0confirmed/suspected bugs/grounded missing features;no blocker;[toolkit report](toolkit-issues.md). No toolkit/ROM/source edits, publishing, archive, deletion or cleanup. Disk free26GiB; evidence local.

## Round006 commentary material batch1
Prior complete commentary frozen under round-006/commentary-prior and commentary-prior-active. Fresh3165 scaffold records;2555Code/584Data reviewed with1333 carried units and65 additions (1398 units total),59 functional scopes and172 new control labels. First coherent source97404683bd702988612b52073464998e646ae22fdddbf6a05bb6f6bed6ab13a1 rebuilt byte-identically. Current-source naming/prose and secondary target-location refinements still active; no handoff yet. BCB5 inherited middle-band-only statement corrected from immutable CMP08/BCC-to-clear and CMPF8/BCS-skip: all results belowF8 clear field0, including below08. Indirect pointer advance confirmed. Maps/state/ROM unchanged; final editorial pending.

## Round006 commentary complete
Full current-source readability complete, separately from98.53% classification:38189Code/90976Data/1923explainedUnknown. All2555newCode/584newData reviewed, all1333 prior meaningful units carried by physical identity;3165 reviewed scaffold records/1400 meaningful reviewed units.59 functional scopes,172 control labels,68 actor-field substitutions; no pending naming/readability. Explicit secondary CPU constants/comments preserve C0EF/B4FC primary bytes/layout and local return contracts. BCB5 corrected predicate belowF8 clears, including below08; indirectADC pointer advance and Y23 witness limits explicit. Final fresh source23f8a195dca206ae3d6fd1fdc12f00b029fa85a4a83de885899fddd9724da320 byte-identical; reading copy refreshed. Immutable analysis/round-006-commentary-verification.json and full analysis/round-006/commentary-assessment.json. Final editorial audit remains pending. No toolkit issues found, no blockers or runtime/map/state/ROM/toolkit changes; no publication/archive/deletion/cleanup. Disk26GiB free. Handoff analysis/handoffs/round-006-commentary.md.

## Round006 redirect in progress
Unique attempt analysis/redirect/r6-20261211-localized-review. Input map/state e6f421a15957a0eb5570d2025783fc02604b198b9b02369dbd1f53076f268592; current-source commentary complete at source23f8a195dca206ae3d6fd1fdc12f00b029fa85a4a83de885899fddd9724da320. Exact1923-byte complement copied unchanged. Frontier: localized BC40/control-target/stack contracts and split mixed-data boundaries; retrieve decisive primary artifacts before inheriting prior judgments. No classification change.

Round006 redirect material batch1: fresh local-primary decodes split closed19D73..19DD0 actor record helpers from inherited stack/header barriers; independent13FEB nibble comparison and18A04 contact-slot transform identified. Exact roles/preconditions/limits in r6-20261211-localized-review/method-review.md; candidate only, boundaries/incoming-index audit in progress. Actualmap1923unknown unchanged.
Round006 redirect material batch2: refreshed18729acceptedstarts,0overruns; exactboundary/refartifact saved. ImportantC056effect resolved: copies0420..042Fto00..0F, so helpers deliberately restoreactorpointer fromsaved0426/7; inactive-loop branch skips updates. Correctedpreconditions/semantics durable in method-review. UniformFF/mixedlookup checks pending; no mapchanges.
Round006 redirect material batch3: immutableheader4identity38matchesacceptedordinaryheader5contract exceptanimation/duration; connected19822/1982D/19838/198B1 and1A80B1B/Csuffixes reopened. Closed19727responseand19C46accepted94C1continuationlocalized; primaryandpreconditionsdurable. Actualmapstill1923unknown.
Round006 redirect material batch4: exactcombinedcandidateaudit844Code+40Data=884,0issues;27Codespans/6Dataspans,current18729acceptedstarts,0overlaps/overruns/unresolveddirecttargets/incomingoperandissues. Original9B06edgeclosedby3byteknownsoundbridge19B16. Actual1923unknownunchanged;conditionalresidual1039. Contracts/finaltriagepending.
Round006 redirect material batch5/finaltriage:924proposed=884Code+40Data,448freshstarts,33Code+6Dataspans,0auditissues. Exactlocalvblank/queue/fieldhelpers split from unsupported neighboringC3FE/operand/Data targets; DB26wordDD62+field12bit0clear suppliesconditionalreturn. Current1923unknownunchanged,999ifaccepted. RemainingBC40/controlword/customstack/mixedbarriers localizedagainstprimary;ordinaryreadybatch,notterminalexhaustion. Packagingpersistentleads/handoffnext.
Round006 redirect complete as ordinarycombinedreadybatch: threepersistentready leads,924proposed(884Code/40Data),0accepted,actual1923unknown/999ifaccepted;448newstarts/18729current,0auditissues. Inputmap/state/source/ROMhashes unchanged. Handoff analysis/handoffs/round-006-redirect.md; exactledger/proposals/finalaudit/primary/deferredreasons durable. No toolkit issues found; no runtime/toolkit/map/source changes or publication/cleanup. Await independentdisassembly/fullcommentary/redirect, notterminalassessment.

## Round007 disassembly in progress
Input map/state e6f421a15957a0eb5570d2025783fc02604b198b9b02369dbd1f53076f268592;1923 Unknown. Independent combined924-byte role/bounds/bank/stack review underway. Frontier and phase persisted in analysis/round-007/checkpoint.json. No classification accepted yet.

Round007 disassembly material review: independently reviewed924bytes (884Code/40Data),448new/18729existingstarts,0auditissues. Calleeclobbers and exact conditionalreturns checked. Corrections: A234state0returnsA0afterScratch00=40;19838CLC/SBCsubtractsfield23+1andwritesunindexed2A;1E617incrementsincomingA;13777gateis!=3. See analysis/round-007/independent-review.md. Frontier synchronousannotations/validate/save/export thenfreshcheckpoint; actual1923unknown unchangeduntilaccepted.

## Round007 disassembly complete — incomplete ROM

ROM classification: 99.24% (130089 / 131088 bytes classified; 999 bytes unknown).

| Physical8KiBbank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 3561 | 4617 | 14 |
| 7 | 526 | 7650 | 16 |
| 8 | 7133 | 1053 | 6 |
| 9 | 3692 | 4382 | 118 |
| 10 | 475 | 7715 | 2 |
| 11 | 2335 | 5750 | 107 |
| 12 | 7702 | 281 | 209 |
| 13 | 3898 | 4262 | 32 |
| 14 | 7018 | 764 | 410 |
| 15 | 2733 | 5374 | 85 |

Header16Data separately.39073Code+91016Data;924gain=884Code+40Data;39newannotations,all3032regions have evidence and allpriorregions unchanged. ThreeR6leads verified. Fresh448new/18729existing instructionstarts and40Data bytes independently reviewed;0conflicts. Static only; no new fetches/naturalreachability. [Independent review](round-007/independent-review.md), [audit](round-007/instruction-audit.json), [actual counts](round-007/classification-report.json), [exact unknown complement](round-007/unknown-complement.json).

39synchronousannotations/map.validate/save/export succeeded BEFORE freshcheckpoint round-007-disassembly, byte_identical=true. Map/stateSHA256 5a4d2f43af489330166353b5be21a54c3d8a190bd9738b6e35efa509645ade12; unchangedROM SHA256 3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2. [Verification](round-007-disassembly-verification.json). Full current-source commentary required next; prior readable source23f8a195dca206ae3d6fd1fdc12f00b029fa85a4a83de885899fddd9724da320 preserved, finaleditorialpending.

Important corrected semantics for commentary: A234with1B0/state0 stores40inScratch00 but returnsA0;196FDthenCMP40takes9713RTS onthatwitness, whileheader4suffix has independentidentity38 headercontract.19838CLC/SBC subtractsfield23plusone andstoresunindexed2A;1E617incrementsincomingAthenstoresfieldY, nofieldload;13777incrementscounterunlessalready3, not universalbelow3clamp.19D73/19D85require saved0426/7 validactorpointer becauseC056copies0420..042Fto00..0F. Inactive records skip subtraction; restoreworkspacebeforeactorY/flags. DB26selected3/field12bit0clear localreturn only.

No unchangedgameplay replay: artificial7/13andbothterminalsvisited;3/17negative routes preserved, no new justified playerinitializer method. Residual999need localizedredirect aftercommentary; exact deferred barriers preserved in [R6 frontier](redirect/r6-20261211-localized-review/deferred-avenues.md). One substantialpass, notterminalexhaustion. Executioncoverage unchanged/separate; source readability newlyadded924bytes requires commentary. No toolkit issues found:0confirmedbugs,0suspectedbugs,0groundedmissingfeatures,no blocker;[toolkit report](toolkit-issues.md). No toolkit/ROM/source edits, publishing, archive, deletion orcleanup; all evidence/state/assets local.

# Round007 commentary in progress
Phase: commentary; checkpoint: preserve and prepare.
Scope: all current classified source; preserve 1400 prior meaningful units by physical identity. New 884 Code and 40 Data bytes, 33 code spans and six generic data spans. Affected semantics: saved0426/7 actor pointer after scratch restore, A234 return A0 on zero-state witness, independent identity38 header4 suffix, CLC/SBC extra one and unindexed2A, incoming-A increment, counter!=3, conditional DB26 return. No pending source will be handed off.
Frontier: freeze prior commentary; prepare current baseline; carry valid names/comments/review; review changed ranges/dependencies; full current inventory/naming assessment; fresh verify/read and immutable verification/handoff. Final editorial pending. No map/state/ROM/toolkit edits.

Material batch1: all884 new Code and40 new Data bytes rendered with39 functional scopes,76 control labels and20 symbolic actor-field uses. Fresh coherent verification byte_identical=true, source650765969a5e26ff20754dab332807c7b20ec4cfabb8ddc5cf272b009b5290eb. Full carry and naming assessment in progress; secondary overlapping units need explicit physical carry, and scratch aliases are being normalized. This is not handoff verification.

## Round007 current-source readability complete
All39073 Code/91016 Data bytes reviewed;999 Unknown bytes explained. All884 new Code/40 Data bytes covered;1400 prior units retained including overlapping secondary entries.3179 reviewed scaffold records,1439 meaningful units;39 functional scopes,76 control labels and21 symbolic actor-field operands. No naming/readability backlog. Source 035b63b08bc841b11599bf4b70e6ab3d591a75b31fc1496abb4f7d5831431871 freshly verified byte-identically; reading copy refreshed. Immutable verification analysis/round-007-commentary-verification.json; full assessment analysis/round-007/commentary-assessment.json. Final editorial remains pending. Corrected A234 returned-A/scratch distinction, independent header4 contract, subtract-plus-one/unindexed2A, incoming-A store, counter equality reset and saved actor-pointer scratch restore; prior C0EF/B4FC and BCB5 corrections retained. Full selector domains, natural callers and generic data meanings remain local uncertainties. Next phase localized redirect; classification99.24% incomplete.

## Round007 redirect active
Input map/state 5a4d2f43af489330166353b5be21a54c3d8a190bd9738b6e35efa509645ade12; source 035b63b08bc841b11599bf4b70e6ab3d591a75b31fc1496abb4f7d5831431871. 999 unknown bytes. Durable frontier/checkpoint: analysis/redirect/r7-20261211-residual-review/. Primary rejection scope review underway; no proposal/classification change.

Round007 redirect material batch1: fresh exact large residual decodes and source contexts saved under r7-20261211-residual-review. Independently closed1D96Eactor-stepincrement and1DD2Cdoubled-displacement/motionAD29setup reopen narrowed subclaims; see research.md for preconditions/bankrestore and excluded seams. Incoming/reference audit and independent conditional-suffix investigation remain active. No classification/runtime changes.

Round007 redirect material batch2: fresh19177instructionindex has0overruns; draft259byteaudit isolates2missing directtargets at1D216 targetedEAjoin, no incomingoperandconflicts. research.md records narrowed conditional/saved-response/two-frameescape contracts, acceptedfallthrough at193A6, exactexcludedprefixes, and freshshort-primary productivefrontier. Candidatebytes remain unaccepted; redirect continues.

Round007 redirect material batch3: combineddraft456Codebytes/0boundary/directtarget/incomingoperandissues saved(code-draft.json/audit-draft.json). Fresh short/tinyprimary and exactremainingdirectcontrol lookup durable. Narrowed pairaddition,coordinateborrow,upperclamp,sound/resource,headercopy and savedstatehelpers have explicitroles/preconditions in research.md. Strongest residualdispatch/stackalternatives and finalknowncalleewitness review stillactive; no acceptedgainyet.

Round007 redirect material batch4: final497Codebyte/0issue draft. C104ordinal4→AA27pointercopy validates13693 and13DD7→133F1secondaryentry.1DE31contextcorrectedbank5. Full941AgridlooplocallymatchesPHA/PLAandhalvescounter;directsecondaryentryconditional. ResidualBC40/B2E5/bank5opcode4/PLPscopecheckedinresearch.md. Ordinaryreadybatchpackagingactive,actual999unknownunchanged.

Round007 redirect complete_ready_batch:497Code/0Data/35spans/246freshstartsproposed,0accepted;999actualUnknown,502conditionalremaining. LeadR7-LOCAL-CONDITIONAL-AND-POINTER-HELPERSready;handoffanalysis/handoffs/round-007-redirect.md. Map/state/source/ROMhashesunchanged;currentcommentarycomplete,finaleditorialpending. No newruntimefetches/toolkitissues. Strongestresidualreasonsdurable; next independentdisassembly/fullcommentary/redirect,notterminalexhaustion.

## Round008 disassembly active
Input map/state5a4d2f43af489330166353b5be21a54c3d8a190bd9738b6e35efa509645ade12;999Unknown. Independent497byte combined role/bounds/bank/stack review active. Frontier analysis/round-008/checkpoint.json; no accepted changes.

Round008 material review:497Codebytes/246fresh/19177existingstarts,0auditissues;35 local role/bank/control/stack contracts independently reviewed. Corrections C00B usesBFshadow notBC; DE31 needs incomingA=old04 for increment witness; DDB8 adds incomingcarry. See analysis/round-008/independent-review.md. Frontier synchronous annotations/validate/save/export, then fresh checkpoint;999actualUnknown unchanged until acceptance.

## Round008 disassembly complete — incomplete ROM

ROM classification: 99.62% (130586 / 131088 bytes classified; 502 bytes unknown).

| Physical8KiBbank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 |
| 6 | 3561 | 4617 | 14 |
| 7 | 526 | 7650 | 16 |
| 8 | 7133 | 1053 | 6 |
| 9 | 3712 | 4382 | 98 |
| 10 | 475 | 7715 | 2 |
| 11 | 2380 | 5750 | 62 |
| 12 | 7826 | 281 | 85 |
| 13 | 3898 | 4262 | 32 |
| 14 | 7284 | 764 | 144 |
| 15 | 2775 | 5374 | 43 |

Header16Data separately.39570Code+91016Data;497newStaticCode across35spans;0newData. All3067regions have evidence, allpriorregions unchanged. R7-LOCAL-CONDITIONAL-AND-POINTER-HELPERS verified. Independent246fresh/19177existinginstructionstartaudit has0conflicts. No new executionfetches; executioncoverage unchanged/separate. [Independentreview](round-008/independent-review.md),[audit](round-008/instruction-audit.json),[counts](round-008/classification-report.json),[exactunknown](round-008/unknown-complement.json).

35synchronousannotations,validation,save/export succeeded BEFORE freshcheckpoint round-008-disassembly; byte_identical=true. Map/stateSHA256 362ae6f3228daf33fdba90bcccbda05ca3f498ef1b155db04b28637ec74a5faa; unchangedROMSHA256 3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2. [Verification](round-008-disassembly-verification.json). Fullcurrent-sourcecommentary requirednext; priorfullreadablesource035b63b08bc841b11599bf4b70e6ab3d591a75b31fc1496abb4f7d5831431871 preserved; finaleditorialpending.

Materialcorrections: C00B restoresmapperfromBF,notBC; DD2C/DE31witnessBF6. DE31storesincomingA+1+carryto04andcarryintoold05; pointerincrementrequiresincomingA=old04. DDB8adds4+incomingcarry. 19C1Descapepathrequirestwoframes; CCE4requiresYselectingpartnerstate,onesavedresponseAabovevalidreturn. C104ordinal4AA27writesOtherPtrfields20/21,wrapperrestoresBF4beforeB38E. Full941AgridloopmatchedPHA/PLAwithfinitehalving; directsecondaryentrystillconditional. Existingprimary/secondarylayoutandC0EF/B4FCexplanationspreserved.

No unchangedgameplayreplay;7/13andbothterminalsvisited,3/17negativeplayerinitialization preserved,nonewjustifiedinitializercontract. Residual502retainmixedcode/data/stack/signaturebarriersin[R7frontier](redirect/r7-20261211-residual-review/deferred-avenues.md). One substantialpass;notterminalexhaustion. Next fullcurrent-sourcecommentary then localizedredirect. No toolkit issues found:0confirmedbugs,0suspectedbugs,0groundedmissingfeatures,noblocker;[report](toolkit-issues.md). No toolkit/ROM/commentarysourceedits,publishing,archive,deletionorcleanup. State/traces/source/assetsremainlocal.

## Round008 commentary active
Frozen prior full commentary in round-008/commentary-prior and commentary-prior-active. Current map changed by497 Code bytes/35 spans; all prior1439 units remain valid subject to affected dependency review. Scope/checkpoint/frontier persisted in round-008; full readability and fresh verification pending.

Round008 commentary material batch1: all497 new Code bytes/35 mechanical scopes rendered;1439 prior units preserved including C0EF/B4FC overlaps. First coherent byte-identical verify passed; final aliases/interior-entry notes and full inventory assessment pending fresh handoff verification. No classification changes.

## Round008 current-source readability complete
All39570 Code/91016 Data bytes reviewed;502 Unknown bytes have honest boundary notes. All497 new Code bytes in35 scopes reviewed, with49 control labels and local RAM/actor-field aliases. All1439 prior meaningful units preserved by physical identity, including both overlapping secondary contracts;3195 reviewed scaffold records and1474 units. Unchanged Data prose and binary references carried verbatim. No pending readability or naming ranges.
Fresh byte-identical verification passed; source SHA256 ec78da676d669129c69a66b5d51eef498e6d5441a6a6cd0a4d3a75fb640d6d00; reading-after.asm refreshed. Full assessment analysis/round-008/commentary-assessment.json; final immutable verification analysis/round-008-commentary-verification.json. Final editorial remains pending. Material corrections cover BF restoration, incomingA/carry, matched grid-loop stack, conditional escape/response stack, AA78 as a selected-word read address and explicit action0. Natural callers/full selector and header domains/generic data schema remain locally unresolved. Next localized redirect on exact502 Unknown bytes; classification99.62% remains incomplete. No toolkit issues found. No map/state/ROM/runtime/toolkit edits, final audit, publication, archive, deletion or cleanup.
Checkpoint: round-008/commentary-checkpoint.json; input round-008-disassembly, output round-008-commentary; consumed R7-LOCAL-CONDITIONAL-AND-POINTER-HELPERS, produced R8-LOCAL-RESIDUAL-REVIEW. Prior source frozen in round-008/commentary-prior and commentary-prior-active.

## Round008 redirect active
Input round-008-disassembly/current commentary complete; map362ae6f3228daf33fdba90bcccbda05ca3f498ef1b155db04b28637ec74a5faa,502 Unknown. Durable frontier analysis/redirect/r8-20261211-scoped-review/checkpoint.json. Research only, no map/source changes.

## Round008 redirect material combined batch
Research-only phase proposes109StaticCode+35StaticData=144bytes,0accepted; actual39570Code+91016Data+502Unknown/99.62% unchanged, conditional358Unknown.16Code/3Data spans,60freshstarts,19423currentstarts checked,0auditissues. Narrowed reset/store-loop and matched-call returns, savedpalette/status stack contracts, flag-gated helpers, finite sideflags pointergroup and exactheader6/stream witness. Primary corrections:14=ScrollY has fixedNMI2005consumer and exact acceptedPHP/set/PLP/RTStwin17179;1DDD5 D4flags finite3shifts=>group1A/header4;1D938 identity38/frame0/step0 readsphysical1D97C06=>header6 0A00A78F00000000/stream0100880600. GenericData separately proposes repeatedB2E5pattern30bytes (encodedordinal10target retained as competing interpretation),2audiozeros and3zeroprefix;0214suffix excluded. EarlierDDBD24byteprefix andD5F7scratch computations remainUnknown after overwritten-consumer check.
Evidence:analysis/redirect/r8-20261211-scoped-review/research.md,code-proposals.json,data-proposals.json,contract-evidence.json,strongest-primary.json,final-audit.json. LeadsR8-NARROW-LOOP-STACK-HEADER-CONTRACTS andR8-LOCAL-PATTERNED-NONCODE ready. Hashesmap/state362ae6f3228daf33fdba90bcccbda05ca3f498ef1b155db04b28637ec74a5faa/sourceec78da676d669129c69a66b5d51eef498e6d5441a6a6cd0a4d3a75fb640d6d00/ROM3ff7f1d20d8e13c6d10b757c5b8d3edffb87d907e5ff0591b0806fd1d0f1c1c2unchanged. No runtime/fetchcoveragechange. Currentreadability1474units/3195records complete,finaleditorialpending. No toolkit issues found;26GiBavailable,no cleanup/archive/publication. Ordinarycombinedreadybatch,notterminalexhaustion; next independentdisassembly/fullcommentary/localredirect.

## Round009 disassembly complete, ROM incomplete

ROM classification: 99.73% (130730 / 131088 bytes classified; 358 bytes unknown).

|Physical 8KiB bank|Code|Data|Unknown|
|---:|---:|---:|---:|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|0|8192|0|
|5|0|8192|0|
|6|3563|4617|12|
|7|526|7650|16|
|8|7136|1053|3|
|9|3720|4382|90|
|10|475|7715|2|
|11|2386|5780|26|
|12|7830|281|81|
|13|3906|4262|24|
|14|7361|764|67|
|15|2776|5379|37|

Header16 Data separate.39679 Code+91051 Data;109 new Static Code/16 spans+35 new Static Data/3 spans. R8-NARROW-LOOP-STACK-HEADER-CONTRACTS and R8-LOCAL-PATTERNED-NONCODE verified. All3086 regions have evidence; all prior regions unchanged. Independent60 fresh/19423 existing instruction-start audit found0 conflicts. No runtime changes; execution coverage unchanged/separate. [Review](round-009/independent-review.md),[audit](round-009/instruction-audit.json),[counts](round-009/classification-report.json),[exact unknown](round-009/unknown-complement.json).

19 synchronous annotations, validate, save/export completed before fresh round-009-disassembly checkpoint; byte_identical=true. Map/state SHA256 3d865f1330c0b382805e06692710044a3b11dd058c8c43712fab2ebb6bc68855; ROM unchanged. [Verification](round-009-disassembly-verification.json). Full current-source commentary next, final editorial pending; prior1474-unit readable source ec78da676d669129c69a66b5d51eef498e6d5441a6a6cd0a4d3a75fb640d6d00 untouched.

Review preserves palette incomingA+7 as both index/cursor with savedmode above validreturn; savedP ScrollY setter exact twin/PPU consumer; finite D4 three-shift group1A/header4; identity38 reads code operand06 ->header6/stream8FA7, directDE88 bypassing outer field17 wrapper. Encoded ordinal10 B2E5 is an explicit competing interpretation against repeated generic noncode; ordinal11 already Data.0214 suffix, unconsumed TSX, overwritten scratch prefixes and unsupported fragments remain unknown. Generic Data claims no schema/owner/generator. Structural static classification does not assert natural callers or universal return/full selector domains.

Broad gameplay evidence reused: active7/13 and both terminal narratives visited,3/17 failed player initialization after84 frames. No new initializer route or justified material state change; no unchanged replay/arbitrary sweep. Next full commentary then localized redirect on358 unknown bytes and prior actual-prerequisite frontier. Ordinary pass, not terminal exhaustion. No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker;[report](toolkit-issues.md). Local collector Data prose-key and code-only-view validation mistakes corrected before saved output; no toolkit defect. No ROM/toolkit/source edits, publication, archive, deletion or cleanup.

## Round009 commentary active checkpoint
Prior full commentary frozen at analysis/round-009/commentary-prior before preparation; prior source ec78da676d669129c69a66b5d51eef498e6d5441a6a6cd0a4d3a75fb640d6d00 preserved. Current map/state 3d865f1330c0b382805e06692710044a3b11dd058c8c43712fab2ebb6bc68855 unchanged. All109 new Code bytes/16 spans and35 Data bytes/3 spans now have source explanations. Two overlapping secondary units explicitly carried in addition to all ordinary prior units; all1474 retained. Fresh source rebuild byte-identical, source f9a98b1749049d6bc811101131fb07e50bddcba5aa541df35f038c98aa43d56a; reading copy refreshed. Full inventory/naming assessment running before successful handoff. Frontier: exact358 Unknown bytes, existing R8 deferred avenues; no new runtime required. Final editorial acceptance pending. No map/state/ROM/toolkit edits.

## Round009 commentary complete
Full current-source readability/naming complete:39679 Code,91051 Data,358 explained Unknown bytes. All109 new Code/16 spans and35 Data/3 spans reviewed.3198 scaffold records/1490 meaningful units reviewed; all1474 prior unit identities and19423 prior primary instructions retained, all unchanged Data prose/binary references retained verbatim. No pending classified-source ranges. Full inventory/naming assessment analysis/round-009/commentary-assessment.json and checkpoint analysis/round-009/commentary-checkpoint.json. Prior full commentary preserved at analysis/round-009/commentary-prior.
Fresh byte-identical rebuild and refreshed reading copy; source SHA256 f9a98b1749049d6bc811101131fb07e50bddcba5aa541df35f038c98aa43d56a. Immutable verification analysis/round-009-commentary-verification.json. Final editorial acceptance pending; classification99.73% remains incomplete. Next localized redirect on exact358 Unknown bytes and prior R8 actual-prerequisite frontier. No toolkit issues found. No ROM/map/state/runtime/toolkit edits, final audit, publication, archive, deletion or cleanup. All source/assets/internal state remain local.

## Round009 redirect active
Durable checkpoint analysis/redirect/r9-20261211-local-contract-review/checkpoint.json. Current358Unknown and map/source unchanged. Reviewing localized scratch high-byte survival and independent tail-transfer contracts against primary evidence; no runtime replay.

## Round009 redirect combined ready batch
Proposed11 Static Code+5 Static Data=16 bytes,0accepted; actual39679Code/91051Data/358Unknown unchanged, conditional342Unknown. Localized1DDC2+8 SideIndex/flags gate survives earlier overwrittenscratch rejection; flagsD0=>accepted suffix OR4=D4/group1A/header4.18398+3 exactaccepted18395 tail twin reaches finiteAD0E substate/random helper. E545+2 andE74F+3 uniform audio-neighborhood zeros genericData; mixedprefixes excluded. Five fresh/19483 accepted-start audit0issues. Evidence/checkpoint analysis/redirect/r9-20261211-local-contract-review; handoff analysis/handoffs/round-009-redirect.md. Both ready leads appended, prior history preserved. Connected and independent avenues reviewed; ordinaryreadybatch, notterminalexhaustion. Map/state/source/ROM unchanged, no runtime/replay. No toolkit issues found. Next independentdisassembly/fullcommentary/localredirect; finaleditorial pending.26GiBavailable; no publication/archive/deletion/cleanup.

# Round010 disassembly complete

ROM classification: 99.74% (130746 / 131088 bytes classified; 342 bytes unknown).

Accepted 11 Static Code + 5 Static generic Data bytes, four synchronous annotations. Counts39690 Code/91056 Data. Independent review analysis/round-010/independent-review.md; fresh five-start/19483-existing-start audit zero issues, immutable bytes checked, all prior regions unchanged. R9-LOCAL-SIDEFLAG-AND-TAIL-TWIN verified:1DDC2+8 conditional SideIndex/flags gate joins accepted1DDD5 using D0=>D4/group1A/header4 witness, X survives;18398+3 exact adjacent accepted tail twin with ordinary return. Effective8KiB banks[12,13,14,15]; AD0E target physical1AD1E is bank13, also16KiB bank6. R9-AUDIO-ZERO-LOCALIZATION verified:E545+2/E74F+3 generic uniform zeros bounded by independent audioData. No schema/owner/fill purpose claim. Surrounding scratch5+11, mixedE745 prefix and0214suffix remainUnknown. Static only; no new actual fetch or natural reachability.

Validation/save/export synchronously completed before fresh checkpoint round-010-disassembly. Immutable verification analysis/round-010-disassembly-verification.json confirms byte_identical=true. Map/state SHA25612580b5ee0319b691f471f4a1e2f30d573675ba26ed5f1a3b2d2609c5c4903e6; ROM unchanged. Report analysis/round-010/classification-report.json; exact residual analysis/round-010/unknown-complement.json; annotations/audit/primary retained alongside. Current commentary remains prior1490units/3198records on prior source f9a98b1749049d6bc811101131fb07e50bddcba5aa541df35f038c98aa43d56a; full current-map commentary required next, final editorial pending.

No unchanged gameplay replay:7/13 milestones and both terminals visited; stage3/17 failed initialization84frames preserved. Connected continuations and independent alternatives already investigated in analysis/redirect/r9-20261211-local-contract-review/research.md and deferred-avenues.md; no new RAM-upload/inline-stack/player-initializer contract. No arbitrary sweep. This ordinary localized pass is incomplete, not terminal exhaustion. Next full current-source commentary, then localized redirect on342 residual; revisit isolated transfers/mixed fragments only with corrected localized structural inference or concrete missing contract.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker; analysis/toolkit-issues.md. No toolkit/ROM/current-commentary source edits, publication, archive, deletion or cleanup.26GiB available. Internal state/traces/source/assets remain local.

Per-bank physical8KiB classified/unknown: 0:8192/0, 1:8192/0, 2:8192/0, 3:8192/0, 4:8192/0, 5:8192/0, 6:8180/12, 7:8181/11, 8:8189/3, 9:8102/90, 10:8190/2, 11:8166/26, 12:8114/78, 13:8168/24, 14:8133/59, 15:8155/37; header16Data.

## Round010 commentary active
Prior full commentary frozen at analysis/round-010/commentary-prior. Current map requires 11 new Code and 5 generic Data bytes; preserve all1490 prior units and secondary entries. Full carry assessment and fresh byte identity/read pending. Final editorial acceptance reserved.

# Round010 commentary complete

Full current-source readability/naming complete:39690 Code,91056 Data and342 explained Unknown bytes. All11 new Code bytes/two scopes/five starts and5 generic Data bytes/two blocks reviewed.3201 scaffold records/1492 meaningful units reviewed; all1490 prior identities including C0EF/B4FC/133F1 secondary contracts retained. All19483 prior primary instructions and unchanged Data prose/binary references retained verbatim. No pending readability or naming ranges. Full assessment and checkpoint: analysis/round-010/commentary-assessment.json and commentary-checkpoint.json. Prior full commentary preserved at analysis/round-010/commentary-prior; original working tree also preserved at commentary-working-original.

Source explains SideIndex/CombatFlags bit4 predicate, surviving X and conditional join to group1A/header4 with pointer0020/identity38/valid reader; surrounding5+11 scratch bytes remainUnknown. Adjacent18398 tail twin targets effective physical8KiB bank13 (16KiB bank6), increments MainSubstate and stores max(RandomState&7F,10) in state byte25 before ordinary return. Static contracts establish structure, not natural entry/reachability. E545+2/E74F+3 zeros have bounded generic noncode notes; no owner/schema/fill purpose claim. MixedE745 and0214suffix remainUnknown. Prior BF/BC, incomingA/carry, palette index/cursor and savedmode, PLP savedP, header6 directDE88, BCB5belowF8clear and A234 return/scratch/two-frame/savedresponse distinctions retained.

Fresh independent byte-identical verify passed and reading-after.asm refreshed. Source SHA256 eae177f51af0008788b87be65b6a769b0b7740eaf73743f39147027693c7a022. Immutable verification analysis/round-010-commentary-verification.json. Map/state12580b5ee0319b691f471f4a1e2f30d573675ba26ed5f1a3b2d2609c5c4903e6 and ROM unchanged. Final editorial acceptance pending; classification99.74% incomplete. Next localized redirect on exact342 Unknown bytes in analysis/round-010/unknown-complement.json; prior actual-prerequisite frontier in analysis/redirect/r9-20261211-local-contract-review/deferred-avenues.md. No terminal exhaustion claim.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker. No ROM/map/state/runtime/toolkit edits, final audit, publication, archive, deletion or cleanup.26GiB available; all source/assets/internal state local.

## Round010 redirect active
Checkpoint analysis/redirect/r10-20261211-primary-local-review/checkpoint.json. Current342Unknown, map/state/source unchanged. Reviewing actual transfer twins and localized primary contracts, then independent mixed-data constraints.26GiB free; no runtime replay or bulk captures.

## Round010 redirect material checkpoint
Fresh research/primary artifacts in analysis/redirect/r10-20261211-primary-local-review. Provisional47 Code/11localizedspans: accepted exact transfer twins and finite banked setter/HUD/scan contracts; audit pending. Strong independent Data finding19BEC+5 is exactly read by accepted CMP9BDB,X with X5..1. Four separately reviewed B3/B4/B5/B6 scalars have bank-correlated tag-pattern genericData hypothesis, separable from consumer table. Palette wrapper correction durable:0162=PpuQueueLength; BC32 restores original mode into A as palette index, cursor=queueLength+7; A0/queueLength0 gives palette0/cursor7. Scratch DDCA02/03 overwritten primary confirms exclusion. Frontier:03C9 increment suffix and queue-commit continuation exposed by newly resolved setters/HUD contracts, then combined exact audit. No map/source/state/ROM/runtime/toolkit edits or terminal exhaustion claim.

## Round010 redirect material checkpoint2
Fresh semantic-copy twin17016 plus accepted skip11 and D4 header4 continuation reopen DDCA11Code despite overwritten scratch (old surviving-argument claim stays rejected). Added conditional03C9increment6, saved-high exactsetter5, progression-latch exactgate4 and independent PPUCTRL/raster suffix9; firstRAM13A5 call remainsUnknown. Provisional82Code/16spans+5 finite state-table Data+4 separable generic tagData; fresh audit pending. Queue13D32 HUD-return hypothesis locally contradicted by actual B121 entry KIL. Primary/research/checkpoint durable; map/state/source/ROM unchanged.

## Round010 redirect combined ready batch
Proposed82StaticCode+9StaticData=91bytes,0accepted; actual39690Code/91056Data/342Unknown unchanged, conditional251.16localCode intervals/37freshstarts audited against19488acceptedstarts:0issues. DDCA11 exactsemanticcopy+acceptedskip11/header4 corrects scope of old dead-store-purpose rejection; DDBD5/D5F7 stayUnknown. Specific19BEC5Data has finite X5..1 consumer; separable4genericbank-correlated scalars retain explicit native competitors. New03C9/palette/HUD/PPU/reset/threshold/response continuations followed;13D32 ordinaryHUDreturn locally fails B121KIL. Research/frontier/dispositions/finalaudit/leads durable in analysis/redirect/r10-20261211-primary-local-review; handoff analysis/handoffs/round-010-redirect.md. Three ready leads appended; historical outcomes preserved. Next independentdisassembly/fullcommentary/localredirect; notterminalexhaustion. Mask04=bit2 wording correction reserved for nextcommentary/finaleditorial (sourceunchanged). No toolkitissues;26GiBfree,1.4MiBresearch. No ROM/map/state/source/runtime/toolkit edits,archive/publication/deletion/cleanup.

## Round011 independent review durable
All16Code intervals/37starts and5Data intervals independently reviewed;82Code+9Data supported. Fresh37/19488-start audit zero issues. Details analysis/round-011/independent-review.md; no annotations yet. Consumer table5 separate from four generic bank-correlated scalar bytes. Actual342Unknown unchanged until save. No new gameplay initializer fact; no unchanged replay. Source untouched; final editorial pending.26GiB available.

# Round011 disassembly complete

ROM classification: 99.81% (130837 / 131088 bytes classified; 251 bytes unknown).

Accepted82 Static Code bytes/16 intervals/37 starts and9 Static Data bytes/5 intervals (consumer-bounded actor-state table5; separable generic bank-correlated scalars4). Three R10 ready leads verified; prior historical records preserved. All prior regions unchanged; all3111 regions have evidence. Fresh37/19488-start audit zero conflicts. Review/primary/annotations/report/exact unknown in analysis/round-011. 39772Code/91065Data. No actual execution or natural selection added; execution coverage unchanged/separate.

21 synchronous annotations, map.validate, save and export completed before fresh round-011-disassembly checkpoint. Byte-identical immutable verification analysis/round-011-disassembly-verification.json. Map/state SHA256 766ee3f10290d0443586a5b0d2d4bac5b6b8e43d9fe1ff992d06bbd2814c9ff3; ROM unchanged. All source remains prior commentary SHA256 eae177f51af0008788b87be65b6a769b0b7740eaf73743f39147027693c7a022 (1492 meaningful units/3201 records); full current-source commentary is next, final editorial acceptance pending.

DDCA exact actor20/21 copy twin plus accepted BEQ skip11/suffix support Code despite overwritten scratch; no surviving-argument purpose claimed. DDBD5/D5F7 remain Unknown. Palette wrapper restores original mode as Aindex while cursor=0162+7 (A0/queue0 gives palette0/cursor7). PPUCTRL suffix preserves existing interrupt stack; zero path requires X18; initial JSR RAM13A5 unknown. Generic B3/B4/B5/B6 accepted from combined bank-correlated seam/separator pattern, no schema/generator/consumer claim. CPU BFFF advances fixed C000, not next physical switchable bank. State table exactX5..1 excludes baseRTS19BEB/followingRTS19BF1. Commentary must retain these distinctions and correct ambiguous mask04 wording to bit2.

Connected continuations and independent alternatives followed in R10 research;13D32 HUD-return fails actual B121 KIL. Remaining251 require localized review using actual deferred avenues, not blanket missing-caller/selector conditions. No terminal exhaustion claim. Gameplay7/13 and both terminal narratives visited; failed3/17 initialization84-frame evidence preserved. No new initializer contract and no unchanged replay/arbitrary RAM sweep.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker; analysis/toolkit-issues.md. Configured binary unchanged. No ROM/toolkit/current-commentary source edits, publication, archive, deletion or cleanup.26GiB available; internal state/traces/source/assets local.

Per-bank physical8KiB Code/Data/Unknown (header16Data separate):

|Bank|Code|Data|Unknown|
|---|---:|---:|---:|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|0|8192|0|
|5|0|8192|0|
|6|3568|4617|7|
|7|526|7656|10|
|8|7136|1053|3|
|9|3733|4383|76|
|10|475|7715|2|
|11|2395|5781|16|
|12|7857|286|49|
|13|3911|4263|18|
|14|7392|764|36|
|15|2779|5379|34|

## Round011 commentary started
Prior full commentary frozen in analysis/round-011/commentary-prior; original working tree retained. Current map changed by82Code/9Data. Carry valid physical review and all secondary entries; inspect new scopes and dependencies, then full inventory/naming gate and fresh rebuild. Historical Round010 bit4 wording correction: AND $04 tests bit2 (zero based), not bit4. Final editorial pending.

# Round011 commentary complete

Full current-source readability/naming complete:39772 Code,91065 Data,251 explained Unknown bytes. All82 new Code bytes/16 scopes/37 starts plus9 Data bytes/five intervals reviewed.3211 scaffold records/1509 meaningful units reviewed; all1492 prior identities including secondary C0EF/B4FC/133F1 retained.19487 unaffected prior primary instructions and all unchanged Data prose/assets retained verbatim; the remaining indexed compare now uses the exact-value ActorStateMatchIndexedBaseCpu alias. No pending readability/naming ranges. Full assessment/checkpoint analysis/round-011/commentary-assessment.json and commentary-checkpoint.json. Full prior commentary preserved at commentary-prior and original working tree at commentary-working-original.

Source explains actor20/21 copy DDCA and exact branch bracketing, but explicitly says Scratch02/03 are overwritten before resolver use. Palette wrapper restores original mode as Aindex, while cursor=PpuQueueLength0162+7; mode0/queue0=>palette0/cursor7, distinct from direct helper incomingF9. PPUCTRL suffix preserves interrupt saved-register/status stack; zero path requires X18; earlier RAM13A5 call remainsUnknown. Progression threshold/saved-high exact twins and reset Iset/Dclear contracts explicit.19BEC five-state set uses finite X5..1 excluding neighboring RTS. Four generic bank-correlated scalars carry no owner/generator/schema claim; CPU BFFF continues fixedC000. Routine/call twins establish local roles, not natural entry/universal return. Prior BF/BC, incomingA/carry, savedP, header6 directDE88, BCB5belowF8clear, A234return/scratch and two-frame/savedresponse distinctions retained. Historical correction appended: AND04 is mask04=bit2 zero based; Round010 handoff/progress bit4 wording was imprecise, historical records preserved.

Fresh byte-identical verify passed; reading-after.asm refreshed. Source SHA2569abadba09dbfd25abee110a19d44cb2a3a062cb5c8f0272bc6246a6f7d83534f. Immutable verification analysis/round-011-commentary-verification.json. Map/state766ee3f10290d0443586a5b0d2d4bac5b6b8e43d9fe1ff992d06bbd2814c9ff3 and ROM unchanged. Final editorial acceptance pending. Classification99.81% incomplete. Next localized redirect on exact251 Unknown in analysis/round-011/unknown-complement.json, actual prerequisites/frontier analysis/redirect/r10-20261211-primary-local-review/deferred-avenues.md. No terminal exhaustion claim.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker. No ROM/map/state/runtime/toolkit edits, final audit, publication, archive, deletion or cleanup.25GiB available; all source/assets/internal state local. Local renderer restored two omitted secondary inventory identities before full assessment; local assessment namespace correction is not a toolkit defect.

## Round011 redirect material checkpoint
Fresh unique research analysis/redirect/r11-20261211-residual-contract-review. Changed anchored-twin method extends short unknown prefixes through known continuations. Material19C79DEC21/19C7BLDA0: accepted nonzero CountState fallthrough plus exact independently accepted health-clear twin1AA2A corroborate decrement/clearPlayerHealth/return0F. Prior19C7A operand-target AND/BRK counterexample applies zero branch, not nonzero fallthrough; explicit secondary-entry caveat retained. Provisional4Code separable2+2;0accepted. Connected header2B,1869B actor-threshold and19D4A queue alternatives independently decoded; footer metadata/native alternatives checked against title/stage/vector bounds. Research/primary/frontier durable, continuing combined review; no terminal claim. Map/state/source/ROM/runtime/toolkit unchanged;25GiB free.

## Round011 redirect combined ready batch
Proposed5StaticCode/3spans/3starts: CountState nonzero DEC21/LDA0 health-clear continuation4 (separable2+2, explicit accepted19C77->19C7A secondary operand-entry caveat), and ordinary bank-restored script-condition/delay return1CE51RTS1. Fresh3/19525-start audit0unexpectedissues; known secondary caveat explicitly recorded, not hidden. Actual39772Code/91065Data/251Unknown unchanged; conditional246Unknown. Two ready leads appended with history preserved. Connected header2B/threshold/partial-health/complex initializer-return alternatives and independent footer formats assessed in durable research. Exact251ledger refreshed. Not terminal exhaustion; next independent disassembly/fullcommentary/localredirect. No toolkitissues,25GiBfree. No ROM/map/state/source/runtime/toolkit edits, publication/archive/deletion/cleanup.

## Round012 independent review durable
Five Static Code bytes/three starts independently supported; actual map unchanged pending synchronous annotations. Fresh19525-existing-start audit zero unexpected conflicts, explicitly retained accepted19C77->19C7A operand-entry caveat. DEC2 and stronger LDA0 2 evaluated separately; script-return witness includes distinct writable actor0200/script0300, balanced stack and bank5->6 restoration. Review/frontier/primary in analysis/round-012. No new gameplay initializer contract; no unchanged replay.25GiB free; no ROM/toolkit/source edits.

# Round012 disassembly complete

ROM classification: 99.81% (130842 / 131088 bytes classified; 246 bytes unknown).

Accepted five Static Code bytes, three separately bounded starts/annotations; 39777 Code/91065 Data. Both R11 ready leads verified with historical outcomes preserved. All3111 prior regions unchanged; all3114 current regions have evidence. Fresh3/19525-start audit zero unexpected conflicts, one explicitly enumerated secondary operand-entry caveat. Independent review/primary/audit/annotations/report and exact unknown complement in analysis/round-012.

19C79 DEC21 two bytes independently supported by accepted nonzero LDA21/BEQ fallthrough and meaningful decrement of same tested field. Taken zero branch19C77->19C7A enters operand, decodes AND(A9,X)/BRK; neither an ordinary primary start nor proven return. This counterexample is localized, not suppressed or propagated to reject the supported nonzero path. Stronger separable19C7B LDA0 two bytes has accepted1AA2A health-clear twin and accepted STA29/LDA0F/RTS continuation, excluding KIL19C82. 1CE51 RTS one byte follows finite ordinary JSR D035 return: BF6, writable actor0200, script0300 byte0, actorstate1/flags12=0/delay2, balanced nested stack; bank5->6 restoration preserves A, SBC1 negative bypasses dispatch, delay2->1 yields BNE return viaD054. No universal return, actual fetch or natural caller assertion.

Three synchronous annotations, map.validate/save/export preceded fresh checkpoint round-012-disassembly. Immutable analysis/round-012-disassembly-verification.json confirms byte_identical=true. Map/stateSHA25683a2a92b2cce57682c337003eac167a08dcedbdd0efd545e6d3735589c37e2b9; input ROM unchanged. Commentary source remains SHA2569abadba09dbfd25abee110a19d44cb2a3a062cb5c8f0272bc6246a6f7d83534f (1509 meaningful units/3211 scaffold records); full current-map commentary next, final editorial acceptance pending.

Supported connected continuations contain no further unknown. R11 research/deferred-avenues retains actual constraints on header2B,1869B alignment,19D4B alternate branch,139B7 joint initializer-return witness and mixed footer/native interpretations. Do not turn local negative results into blanket caller/selector requirements. Active gameplay stages7/13 and both terminal narratives visited; failed3/17 initialization84-frame evidence preserved. No new player initializer fact, no unchanged replay/arbitrary RAM sweep. Ordinary incomplete pass, not terminal exhaustion. Next full current-source commentary, then localized redirect on246 residual bytes.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker; analysis/toolkit-issues.md. Configured binary unchanged. No ROM/toolkit/current-commentary source edits, publication, archive, deletion or cleanup.25GiB available; internal state/traces/source/assets local.

Per-bank physical8KiB Code/Data/Unknown (header16Data separate):

|Bank|Code|Data|Unknown|
|---|---:|---:|---:|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|0|8192|0|
|5|0|8192|0|
|6|3568|4617|7|
|7|526|7656|10|
|8|7136|1053|3|
|9|3733|4383|76|
|10|475|7715|2|
|11|2395|5781|16|
|12|7861|286|45|
|13|3911|4263|18|
|14|7393|764|35|
|15|2779|5379|34|

## Round012 commentary started
Full prior commentary frozen at analysis/round-012/commentary-prior and working-original. Five new Code bytes/three starts; carry all 1509 prior physical units including secondary entries. Current-source gate and affected dependency review underway; no pending work is being handed off. Final editorial pending.

# Round012 commentary complete

Full current-source readability/naming complete:39777 Code,91065 Data,246 explained Unknown bytes. All5 new Code bytes/three starts reviewed, no new Data. All3212 scaffold records/1512 meaningful units reviewed; all1509 prior physical identities including secondary C0EF/B4FC/133F1 retained. All19525 prior primary instructions and unchanged Data prose/assets carried verbatim. No pending readability/naming ranges. Full assessment/checkpoint analysis/round-012/commentary-assessment.json and commentary-checkpoint.json. Full prior commentary frozen at commentary-prior and commentary-working-original.

CountState nonzero fallthrough decrements tested field, clears PlayerHealth and returns0F; zero19C77->19C7A enters operand AND(indirect,X)/BRK, without supported ordinary return or ordinary primary start. Predicate/caller/health-store prose now preserves that distinction. Independent1AA2A twin supports separable LDA0, excludes neighboringKIL19C82. ReturnAfterActorScriptUpdate names1CE51; MapActorScriptBank prose gives finite static bank-six/writable0200/script0300zero/state1/flags12zero/delay2 witness, balanced nested stack, bank5->6 restoration and delay2->1 return. No natural entry/universal return claims. Prior mask04=bit2, BF/BC, incoming A/carry, palette index/cursor/wrapper mode, savedP, header6directDE88, BCB5/A234, two-frame/saved-response and overwritten-scratch distinctions retained.

Fresh byte-identical verification passed; reading-after.asm refreshed. SourceSHA25614a1658f864f1b80e50e4ce8c9d785cbc09581203b4c3d0ad9afad323d49f606. Immutable verification analysis/round-012-commentary-verification.json. Map/state83a2a92b2cce57682c337003eac167a08dcedbdd0efd545e6d3735589c37e2b9 and ROM unchanged. Final editorial acceptance pending. Classification99.81% incomplete. Next localized redirect on exact246Unknown in analysis/round-012/unknown-complement.json using prior actual constraints/deferred avenues, no terminal exhaustion claim.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker. No ROM/map/state/runtime/toolkit edits, final audit, publication/archive/deletion/cleanup.25GiB available; source/assets/internal state local.

## Round012 redirect started
Unique attempt analysis/redirect/r12-20261211-primary-rejection-review; exact246Unknown/current commentary gate complete. Primary rejection review and joint139B7 return contract underway; no proposals or classification changes. Durable checkpoint/frontier saved.

## Round012 redirect combined ready batch
Primary review corrected two local premises:139B7 now has joint rewrittenidentity/header7/ordinary88stream plus stage0palette40->0 finite return witness;13A44six-word pointerlike cells have explicit stored-pointer reader and boundaries, so operand destinations do not refute genericData. Proposed1Code+12Data, accepted0; actual246Unknown unchanged, conditional233. Fresh19528-start/current-map audit0issues; map/state/source/ROM hashes unchanged. Connected initializer/reader/palette and independent1869B/19D4B/footer checked before packaging; actual competitors/deferred facts in analysis/redirect/r12-20261211-primary-rejection-review/research.md. No terminal exhaustion. Two ready leads appended with prior histories preserved. Handoff analysis/handoffs/round-012-redirect.md; full current-source readability complete, finaleditorial pending. Gameplay7/13/bothterminals and failed3/17initializer evidence retained; no new playerinitializer/no replay. No toolkitissues, no runtime/toolkit/ROM/map/state/source edits;25GiBfree.

## Round013 disassembly started
Independent joint initializer/reader/palette return and pointerlike Data review underway. Baseline39777Code/91065Data/246Unknown unchanged. Durable frontier analysis/round-013/frontier.md; no terminal exhaustion.

# Round013 disassembly complete — incomplete ROM classification

ROM classification: 99.82% (130855 / 131088 bytes classified; 233 bytes unknown).

Accepted1 Static Code139B7 RTS and12 Static generic Data13A44..13A50;39778 Code/91077 Data/233 Unknown. Independent finite joint initializer/CHR preservation/identity57/group28/header7/ordinary88 stream/actor swap/stack/bank/palette40->00 contract supports return; no natural or universal return asserted. Explicit stored-pointer reader plus six-cell representation, known endpoint reads and next-code boundary support Data independently; no complete selector domain/schema claimed. Fresh native competitor and19528 accepted instruction starts audited:0 conflicts. Exact-byte correction: excluded13A43 is60 RTS, not EA;13A44 isEA.13A43 remains Unknown.

Two synchronous annotations with required IDs, validation/save/export completed before fresh round-013-disassembly checkpoint. Immutable analysis/round-013-disassembly-verification.json: byte_identical=true. Map/stateSHA25682962a0410d4944139837e41818904e7a000ecfe50aa498821d995d457cc0d20. All3114 prior regions unchanged;3116 current regions evidence-backed. Report, exact unknown complement, primary review, annotations, audit and lead outcomes in analysis/round-013/. ROM unchanged. Current commentary source remains14a1658f864f1b80e50e4ce8c9d785cbc09581203b4c3d0ad9afad323d49f606 (1512 units/3212 records), now requiring full current-source commentary; final editorial pending.

Connected initializer/reader/palette paths already classified; no additional justified unknowns. Local1869B alignment,19D4B entry and mixed-footer competitors retain actual ambiguities documented by R12 primary review. No repeated gameplay: active7/13 and both terminal narratives visited; failed3/17 initializer84frames retained. Local actor witness gives no new journey-player initializer. Ordinary incomplete handoff, not terminal exhaustion. Next full commentary then localized redirect on233 Unknown.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker; analysis/toolkit-issues.md. Configured binary unchanged. No ROM/toolkit/commentary-source edits, publication/archive/deletion/cleanup;25GiB available, internal state/source/assets local.

Per-bank physical8KiB Code/Data/Unknown (header16 Data separate):

|Bank|Code|Data|Unknown|
|---|---:|---:|---:|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|0|8192|0|
|5|0|8192|0|
|6|3568|4617|7|
|7|526|7656|10|
|8|7136|1053|3|
|9|3734|4395|63|
|10|475|7715|2|
|11|2395|5781|16|
|12|7861|286|45|
|13|3911|4263|18|
|14|7393|764|35|
|15|2779|5379|34|

## Round013 commentary started
Full prior commentary preserved at analysis/round-013/commentary-prior and commentary-working-original. Fresh baseline and full physical carry assessment underway; new1 Code/12 Data plus affected dependencies pending. No handoff until current-source scope complete.

# Round013 commentary complete

Full current-source readability/naming complete:39778 Code,91077 Data,233 explained Unknown bytes. All1 new Code byte/one start and12 new generic Data bytes reviewed, with affected initializer/reader/palette dependencies. Full3213 scaffold records/1514 meaningful units reviewed; all1512 prior physical identities including secondary C0EF/B4FC/133F1 retained. All19528 prior primary starts carried; only two established actor pointer field immediates changed to existing symbols. All unchanged Data prose/assets retained verbatim. No pending readability/naming ranges. Full assessment/checkpoint: analysis/round-013/commentary-assessment.json and commentary-checkpoint.json. Complete prior commentary frozen at commentary-prior and commentary-working-original.

ActorEventReturnAfterTransition names139B7 RTS. ActorEventInitializeTransition now documents the joint finite writable0200/WorkEA15/CHR-preservation/identity57/group28/pointer81F4/header7at822C/ordinary88stream8B0D contract, ordinary balanced stack, bank restoration, actor swap and stage0mode40 two8bitASLs->palette0. No natural caller, observed execution or universal return claimed. ActorTransitionStoredPointers names13A44..13A50: explicit BA34+2*(selector-15) low/high reader into actor20/21, first/fourth/last anchors, six words and BA40 next-code boundary. Five operand destinations rule out ordinary code-entry interpretation only; no command grammar, generator or complete natural selector domain inferred.

Appended correction preserves historical records: excluded13A43 is60 RTS, not EA; firstData13A44 isEA. Current source explains why13A43 remains Unknown after the unconditional tail jump, and treats139B7 as Code and13A44..13A50 as Data. Prior CountState nonzero/unsupported19C7A distinction, mask04bit2, BF/BC, incomingA/carry, palette wrapper mode/index/cursor, savedP, header6directDE88, BCB5/A234, two-frame/saved-response and DDCA overwritten-argument conditions retained.

Fresh configured-binary verification byte_identical=true; reading-after.asm refreshed. SourceSHA2567ffdea24fd3c3a25a272ab040949d147bb1dd7fd903a0ce64c13150245d22912. Immutable verification analysis/round-013-commentary-verification.json. Map/stateSHA25682962a0410d4944139837e41818904e7a000ecfe50aa498821d995d457cc0d20 and ROM unchanged. Final editorial acceptance pending. Classification99.82% incomplete. Next localized redirect on exact233Unknown in analysis/round-013/unknown-complement.json, preserving actual R12 primary constraints for1869B alignment,19D4B entry and mixed footers; no terminal exhaustion claim.

No toolkit issues found:0 confirmed/suspected bugs,0 grounded missing features,no blocker; analysis/toolkit-issues.md. No ROM/map/state/runtime/toolkit edits, final audit, publication/archive/deletion/cleanup. All source/assets/internal state remain local.

## Round013 redirect started
Unique attempt analysis/redirect/r13-20261211-local-contract-frontier. Current readability complete and exact233Unknown. Connected13A43 and independent alignment/inline-stack/footer review underway; checkpoint/frontier durable. No classification/source/ROM/runtime/toolkit edits.25GiBfree.

## Round013 redirect — terminal incomplete recommendation pending coordinator review
Localized connected13A43/13D13/13D25 and independent alignment/inline-stack/header2B trap/scratch/generic audio-EA-footer alternatives investigated with fresh configured-binary primary and current19529-start reference/target audit. No proposals;39778Code/91077Data/233Unknown in97intervals unchanged,99.82%. No supported proposal or useful revised actionable method remains identified. Compact primary rejection review, exact ledger/neighbors/contexts, lead outcomes and frontier in analysis/redirect/r13-20261211-local-contract-frontier/. Rejection scopes localized; no natural-caller/ordinary-return/schema/generator universal requirement. Coordinator must inspect primary artifacts before terminal acceptance. No empty disassembly/commentary cycle; ROM completion and finaleditorial still pending. Full current-source readability complete; immutable byte-identical commentary verification and ROM/map/state/source hashes retained. Gameplay7/13/bothterminals/failed3/17initializer84frames preserved; no new playerinitializer/no replay. No toolkitissues/no blocker;25GiBfree. Handoff analysis/handoffs/round-013-redirect.md. No ROM/map/state/source/runtime/toolkit edits or publication/archive/deletion/cleanup.

Round013 coordinator primary review accepted terminal incomplete: inspected actual primary/follow decodes, target contracts,233/97ledger and current-source guard/tail; scoped distinctions sound, no concrete revised inference/test exposed. Final editorial remains pending; separate coordinator review record forthcoming.

## Final editorial acceptance
Editorial READY FOR ARCHIVE; classification INCOMPLETE233Unknown/97intervals. Supported audit and fresh byte-identical verify/read passed; configured current internal-store/portable-map validation ok. Metadata-only location/unit-link repairs preserve all original1514 units and3213 scaffold records;3290 final unit records/1530 unique records. Source unchanged; no pending readability/naming. Details analysis/handoffs/final-editorial.md and analysis/final-editorial/validation.json. No toolkit issues found; no archive/publication/deletion/cleanup.

## Coordinator terminal handoff complete
Workflow reached justified terminal incomplete after Round013 redirect and coordinator inspection of decisive primary rejection artifacts. ROM classification: 99.82% (130855 / 131088 bytes classified; 233 bytes unknown in97 intervals).39778Code/91077Data. Final checkpoint round-013-disassembly; classification is NOT complete. Final editorial acceptance, supported audit, fresh byte identity/read and configured internal-store/portable-map validations passed. Metadata-only inventory repairs preserved all original1514 units;3213 reviewed scaffold records,3290 links/1530 unique records. No pending readability/naming work. Archive contract inspected; archive-options.json explicitly accounts for every scanner-visible Markdown document; archive-document-accounting.json records zero unaccounted paths. Only frozen instruction duplicates omitted; findings/history/handoffs preserved. See analysis/handoffs/coordinator-final.md and analysis/final-status.json. No archive execution, publication, deletion, cleanup, ROM or toolkit changes. No toolkit issues found. Terminal outcome is resumable from preserved evidence if new information justifies reopening, not an external blocker or whole-ROM success.
