# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 001 / disassembly in progress
Baseline established and verified byte-identical: analysis/baseline-verification.json. Initial reset PC $F436, effective banks [0,1,14,15]. Bounded 180-frame startup hit a 10-second wall budget; retrying with a larger bounded wall allowance. No classification claims yet. Current experiment: startup capture, observed roots and reset discovery. Next: inspect title, gameplay and static candidates; save verified pass checkpoint.

Interim verified checkpoint: maps/round-001-interim.json, generated/round-001-interim, analysis/round-001-interim-verification.json. ROM classification: 50.72% (132956 / 262160 bytes classified; 129204 bytes unknown). Includes 16-byte header, complete 131072-byte CHR backing, vectors and 1862 bytes of inspected startup/control-flow code. No conflicting candidate boundaries. Natural startup observed 1595 distinct opcode addresses (not byte coverage), with zero aggregate drops; detail capacity zero deliberately discarded events. Observed aggregate evidence supported static discovery, not blanket Observed provenance.

Game identified on actual title: Flying Warriors, TM/copyright 1990 Culture Brain USA; ROM tail USA HIRYUUNOKEN2. Replay reached title frame 2186 via stored play001/play002 routes; early Start presses occurred during credits and did not start gameplay. Next experiment: title Start press/release to enter menu then ordinary fighting mechanics, short traced captures, inspect RAM state dispatch contract for later-game shortcut. No terminal gameplay/exhaustion conclusion.

Correction (round 001): blanket CHR Data inference in interim checkpoint superseded. RAM inspection found an exact 768-byte physical CHR upload source at file $39D10-$3A00F mapped to RAM $0500-$07FF, including password program and tables. Not all CHR is graphics/data. Removed old ChrPatternBacking region; retained only first 24 visibly graphical 4-KiB pages ($20010-$3800F) as Image, supported by tile-sheet inspection and next-page pointer records. Final eight mixed pages remain unknown pending exact code/data segmentation and uploaded-code mapping support. Old verified checkpoint preserved as historical superseded interpretation, not current structural truth.

Successful broad progression shortcuts: from analysis/password-ready.snapshot, restore then reassert buttons []; write RAM $0190 bytes [62,5B,5B] (hex: 811), [62,5C,5B] (821), [62,5D,5B] (831), [62,5E,5D] (843), or [45,4E,44] (END). Write RAM $0008 [05,00,03] selecting END keyboard row, column0, length3; A12frames then []180frames. Exact parser contract in analysis/password-upload-decode.json and password-stage-decode.json, RAM before/after in password-buffer-diff.json. All five patches succeeded: different stage backgrounds and stats, ending warrior portraits/mission-fulfilled dialogue. These are artificial scenario visits, not natural progression evidence. Deterministic analysis/shortcut001.py and shortcut-{stage1,stage2,stage3,stage4,ending}.snapshot/.ppm(.png). Representative movement/attack/jump and four-frame traces running next in exercise001.py.

Supported checkpoint maps/round-001-supported.json / generated/round-001-supported verifies byte-identical and includes corrected CHR split. Later observed encounter and callee batches appended after that checkpoint; final verified checkpoint pending. Natural tournament route now reaches player registration (analysis/tournament-registration.snapshot). Current remaining bounded experiment: register one player, attempt battle selection, then finish classification/validation/scenarios and handoff. No gameplay exhaustion or terminal incomplete decision yet; redirect has actionable upload/dispatch questions.


## Round 001 / disassembly completed — ROM incomplete
ROM classification: 46.62% (122229 / 262160 bytes classified; 139931 bytes unknown).

Final internal store: analysis/state.json; exported map: maps/current.json. Verified checkpoint: maps/round-001-disassembly.json, generated/round-001-disassembly, analysis/round-001-disassembly-verification.json. map.validate ok; generated source rebuilt byte-identically to unchanged input SHA-256 0e65e078ad6d27adc602243b34e92777bdb0204f07ca5049d92bfc5c16d4e4a6. Exact metrics: analysis/metrics-round001.json; unknown complement: analysis/unknown-round001.json.

Classified roles: 10246 Code, 13679 Data, 98304 Image bytes; all572 regions have structural evidence. Execution separately: retained contexts corpus3545 distinct ROM opcode addresses /7300 instruction bytes,1468 natural and2978 artificial addresses (sets overlap);52 RAM opcode addresses. Startup additionally recorded1595 opcodes, but full startup roots were not retained, so durable corpus union is a lower bound for historical execution. Traces show zero aggregate drops; zero-capacity detail buffers intentionally dropped detail. Full semantic commentary/readability is pending next phase; byte identity does not imply structural or editorial completion.

Natural tournament route successfully reached ALEX vs BOB ring and exercised B/right; analysis/tournament-fight.snapshot and contexts-tournament.json. Four stage states and finale were reached with documented artificial password patches and visibly exercised; city-to-cliffs progression observed. Boss/command battle and full credits remain deferred with concrete recipes/questions, not declared exhausted. Scenarios checklist: analysis/scenarios.json.

Stop reason: substantive startup, connected static call paths, broad stage/ending shortcuts and independent tournament easy gains completed. Further useful work is redirect research on exact CHR upload origins/representation, BRK inline dispatch contracts, mixed-page segmentation and boss transitions. Four actionable leads in analysis/leads.json. This is not a terminal exhaustion assessment, so no terminal rejection review claimed.

Toolkit: zero confirmed bugs, zero suspected bugs, one documented missing feature NES-001 (uploaded code views), no blocker to this pass; may prevent full code representation after origin proof. See analysis/toolkit-issues.md. No toolkit edits, cleanup, archive or publication performed. Historical interim CHR blanket inference remains preserved but explicitly superseded; corrected supported/final checkpoints are authoritative.

Per-bank counts use physical8-KiB PRG banks and4-KiB CHR pages; header is separate.

| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 1664 | 0 | 0 | 6528 |
| prg 1 | 0 | 48 | 0 | 8144 |
| prg 2 | 315 | 0 | 0 | 7877 |
| prg 3 | 172 | 0 | 0 | 8020 |
| prg 4 | 0 | 0 | 0 | 8192 |
| prg 5 | 693 | 0 | 0 | 7499 |
| prg 6 | 1934 | 0 | 0 | 6258 |
| prg 7 | 543 | 129 | 0 | 7520 |
| prg 8 | 753 | 0 | 0 | 7439 |
| prg 9 | 0 | 0 | 0 | 8192 |
| prg 10 | 232 | 0 | 0 | 7960 |
| prg 11 | 67 | 0 | 0 | 8125 |
| prg 12 | 474 | 0 | 0 | 7718 |
| prg 13 | 238 | 0 | 0 | 7954 |
| prg 14 | 990 | 1023 | 0 | 6179 |
| prg 15 | 2171 | 175 | 0 | 5846 |
| chr 24 | 0 | 0 | 0 | 4096 |
| chr 25 | 0 | 0 | 0 | 4096 |
| chr 26 | 0 | 0 | 0 | 4096 |
| chr 27 | 0 | 0 | 0 | 4096 |
| chr 28 | 0 | 0 | 0 | 4096 |
| chr 29 | 0 | 4096 | 0 | 0 |
| chr 30 | 0 | 4096 | 0 | 0 |
| chr 31 | 0 | 4096 | 0 | 0 |
| CHR 0–23 (each) | 0 | 0 | 4096 | 0 |

## Round 001 / commentary started
Prepared commentary/ from the verified round-001 map without changing classification or input. Frozen before/, baseline.json and phase1-state.json retain the exact starting source/map/state. Initial prepare rebuilt byte-identically. Current-source readability review covers 8,086 source lines and 857 full-ROM scaffold intervals; no semantic review credit was present. Full listing inspected for functional boundaries; semantic catalog is being persisted in analysis/commentary-round-001/units.tsv before source transformation. Source/readability remains pending until every classified interval has local explanation, coherent symbols, a fresh verification and refreshed reading copy. Final editorial audit remains pending for final acceptance; no redirect/disassembly work authorized in this phase.

## Round 001 / commentary completed — current-source readability only

All currently classified source is now named/commented and mechanically explained, including uncertain game meanings; no classified readability backlog remains. commentary/source/game.asm and symbols.inc retain all original byte/width/context identities. Reviewed559 Code regions/10246 bytes,12 Data regions/13679 bytes,1 Image region/98304 bytes and explained285 Unknown intervals/139931 bytes. Preserved full857-entry review scaffold;254 functional units,892 control-flow symbols,270 operand symbols. Exact scope/examples and unresolved mechanics are in commentary/progress.md and uncertainties.md; analysis/commentary-round-001/scope-check.json confirms full partition, source locations and unchanged map/state. The ROM remains46.62% classified, not complete.

Fresh commentary/verification.json passed ok=true,byte_identical=true for unchanged input SHA-2560e65e078ad6d27adc602243b34e92777bdb0204f07ca5049d92bfc5c16d4e4a6. Reading copy refreshed at commentary/reading-after.asm. Frozen baseline and prior disassembly/evidence/checkpoints preserved. Final editorial/archive acceptance remains pending; final audit deliberately not invoked. Current-source readability handoff: analysis/handoff-commentary-round-001.md.

Four existing redirect leads remain. Naming review additionally isolated the unknown audio queue tail physical263–273, CPU$80F7–$8101 under[0,1,14,15], for bounded producer/consumer contract inspection; no classification proposed. See analysis/commentary-round-001/redirect-questions.md. No structural map edits, runtime/redirect work or terminal exhaustion claim. Toolkit: zero confirmed/suspected bugs, one existing documented missing feature NES-001, no commentary blocker and no new toolkit issues found; analysis/toolkit-issues.md. No toolkit edits, cleanup/deletion, archive or publication.

## Round001 redirect — r001-contracts active
Input checkpoint unchanged SHA79a51fd9883eac5eced71ead887cbea63e2e9fbeec7c219f4c814cdd5575df2a. Gate from handoff-commentary-round-001 accepted. Unique research analysis/redirect/r001-contracts/; disk27GiB free. Fresh queue producer/consumer contract yields proposed Static11-byte tail, not yet classified. BRK stack derivation narrows macro to opcode+two operands (RTI origin+3); selected C519 service needs downstream inspection. Frontier.md persists pending connected/independent avenues; no source/map mutation or terminal claim.
Round001 redirect checkpoint2: analysis/redirect/r001-contracts/reviewed-graph.json follows connected BRK handlers/callees with exact inline skips and constant-branch pruning,3201 contextual records for review only. Naive graphs diagnosed unreachable data fallthrough and preserved as diagnostics. reviewed-barriers.json isolates bank/dispatch prerequisites and one unsupported AD3E root requiring check. Upload presence identifies actual transfer window passwordkeyboard->password-ready; correcting runtime recipe now. Maps/classification/source unchanged. Independent mixedCHR/progression avenues still pending, same phase continues.
Round001 redirect checkpoint3: exact768 natural upload writes captured; deterministic pretransfer snapshot saved, narrow physical-source/loader tests replace saturated16MB broad trace. MixedCHR has additional apparent programs at3A610 and3A94?, so blanket data remains invalid; narrower uniform/data records identified.833 forest encounter and842 cave exercised with saved snapshots; ending advanced to antagonist, continuation still productive. All records in analysis/redirect/r001-contracts/, map/source unchanged.
Round001 redirect checkpoint4: upload origin proven exact768/768 buffered physical-read/RAM-write pairs in transfer-pairs.json, loader/parameter evidence transfer-filter.json. Fresh payload segmentation identifies20-byte stage table and171-byte data suffix, code proposal blocked by documented NES-001 representation. Ending progressed through gateway/sunset/fade to epilogue; terminal continuation active. MixedCHR additional programs prevent blanketData; boundedFDrecords/uniform spans proposed after direct inspection. Current map/source untouched; connected graph review and progression selector domain remain active.
Round001 redirect checkpoint5: credits visually reached after END finale epilogue; ending-terminal-15.ppm.png. Artificial negativePendingTransition=$9D derived from local producer table reached JAR spell dialogue, command-test.json/png. Follow concrete JAR/credits continuations in same phase; no arbitrary selector sweep. All map/source unchanged,6145-ish proposed bytes still under packaging/review; accepted122229/262160 remains46.62%.
Round001 redirect checkpoint6: draft21967 unique proposed bytes, not accepted. Fresh JAR/credits traces exposed286/137 unknown opcode roots; graph expansion active. All mixedCHR inspected, three executable candidates excluded; genericData claims avoid semantic-layout prerequisites. Inline-mask16-table claim rejected at firstRTS boundary;11 coherent targets inspected with0..0A precondition. Credits visited; JAR wrong-spell continuation active. Map/source unchanged.
Round001 redirect checkpoint7: proposed25625 unique bytes (6144Code/19481Data), actual classified unchanged122229/26216046.62%, unknown139931. Five connected table extents/handlers followed; decisions.md reviews bounds/selector preconditions, remaining dynamic/bank barriers and excludedAD4E. JAR alternativeBIBILA selected after repeatedPALALA; final consequence active. Fresh configured-binary source verify ok=true/byte_identical=true. Disk27GiB free, active evidence126MiB. Leads/scenarios/handoff packaging pending; no map/source mutation.

## Round001 redirect completed — combined ready batch
Input/output checkpoint identical SHA79a51fd9883eac5eced71ead887cbea63e2e9fbeec7c219f4c814cdd5575df2a; no map/classification edits. Actual122229/262160=46.62%,139931unknown. Proposed25625unique bytes:6144Code/19481Data; accepted new0. Originalfour questions investigated; upload/BRK/mixed materially improved, progression verified; addedR001-QUEUE-TAIL,R001-CONNECTED-CLOSURE. Five ready leads, no unchanged empty cycle. Exact285-range unknown complement and packet verification in analysis/redirect/r001-contracts/; compact handoff analysis/handoff-redirect-round-001.md. Connected services/five dispatch tables/423unknown closing roots and independent upload/mixed/progression investigated; actual deferred prerequisites decisions.md. BIBILA restoredwarriors/summonedMARADORA; credits visited; no boss/naturalvictory/return-to-title claim. Fresh source byte identity/map validation passed; identities unchanged. ExistingNES-001 only, no new toolkit issues. Next eligible phase independent disassembly round002; not terminal exhaustion/completion.

## Round002 / disassembly active
Restored round001 internal store, current map SHA79a51fd9883eac5eced71ead887cbea63e2e9fbeec7c219f4c814cdd5575df2a. Independent review of combined redirect r001-contracts packet underway in analysis/disassembly-round-002/. Frontier: re-decode every contextual instruction with configured binary; verify physical bounds/conflicts, exact inline barriers and bounded table/return contracts, inspect mixedCHR record/uniform evidence before genericData acceptance. Preserve577+562+76 excluded executable candidates and AD4E. Broad stages/credits/JAR scenarios already supply retained evidence; no unchanged replay planned. Existing full-current-source commentary preserved for later reconciliation. No toolkit edits or terminal exhaustion claim.

## Round002 / disassembly completed — bounded supported batch
Independent review accepted redirect r001-contracts3379contextual instruction records/2982starts6144Code bytes and48Data intervals19481bytes. Fresh exact decode, physical context/boundary checks and disjointness checks passed; all five table groups independently resolve supported starts. Selected/local preconditions remain separate from global/natural selector domains. review.md records queue/BRK/inline-return and mixedCHR positive layout evidence. GenericData uses bounded pattern/consumer inspection, without claiming unknown schemas.

Fresh successor-frontier audit additionally resolved114bytes atphysical1F7B1..1F822: MMC1 mapping[4,5,14,15] constrains mode3; PRG-onlyFC99 serial writes preserve fixed upper14/15 while lower banks are forgotten. Supported[null,null,14,15] views avoid guessed mappings. Downstream ordinary returns/stream marker/output/control paths reach the accepted decoder. Five immediate-known nonzeroBNE false edges are infeasible; no unknown direct successor remains in this batch. Other dynamic bank/vector/script/OAM invariants remain as documented, not terminally exhausted.

New25739unique bytes=6258Code+19481Data. Exact internal-map union and independent complement below. Existing accepted region records preserved unchanged; no ROM/source/commentary baseline/history edits. Full-current-source commentary now needs reconciliation with this larger map in a separate phase. Broad stages1–4,forest/cave,tournament,credits,JAR/BIBILA scenarios reused from retained evidence; no unchanged gameplay replay or arbitrary selector/RAM sweep. NES-001 still excludes577origin-proven executable bytes plus562/76secondary candidates fromData; map remains incomplete.

Fresh unique maps/round-002-disassembly.json and generated/round-002-disassembly verified ok=true,byte_identical=true; analysis/round-002-disassembly-verification.json. MapSHAe8e02bb2f66d6ce4b7a163d517a2a93414f9ef26ad9568f88dc17c7fcbfdda83. Metrics/unknown complement/identities and exact accepted contexts in analysis/disassembly-round-002/. Leads outcomes appended; progression checklist remains valid. Data proposal role text retained as internal comment (NES schema has no role field); documented API adaptation, no defect.

Toolkit:0confirmed/suspected bugs,1existing documented missing featureNES-001; no new toolkit issues found. analysis/toolkit-issues.md. It blocks uploaded-code representation, not this batch. Disk27GiB free at review; no toolkit changes, cleanup/deletion, publication or archive. Next: separate full-current-source commentary, then redirect on unresolved physical/bank/producer contracts. This is an easy-gain handoff, not terminal exhaustion or completion.

ROM classification: 56.44% (147968 / 262160 bytes classified; 114192 bytes unknown).

| Space/bank | Classified | Unknown |
|---|---:|---:|
| header 0 | 16 | 0 |
| prg 0 | 2543 | 5649 |
| prg 1 | 48 | 8144 |
| prg 2 | 909 | 7283 |
| prg 3 | 172 | 8020 |
| prg 4 | 4 | 8188 |
| prg 5 | 2087 | 6105 |
| prg 6 | 1938 | 6254 |
| prg 7 | 672 | 7520 |
| prg 8 | 1223 | 6969 |
| prg 9 | 0 | 8192 |
| prg 10 | 873 | 7319 |
| prg 11 | 87 | 8105 |
| prg 12 | 553 | 7639 |
| prg 13 | 1177 | 7015 |
| prg 14 | 2233 | 5959 |
| prg 15 | 3576 | 4616 |
| chr 0 | 4096 | 0 |
| chr 1 | 4096 | 0 |
| chr 2 | 4096 | 0 |
| chr 3 | 4096 | 0 |
| chr 4 | 4096 | 0 |
| chr 5 | 4096 | 0 |
| chr 6 | 4096 | 0 |
| chr 7 | 4096 | 0 |
| chr 8 | 4096 | 0 |
| chr 9 | 4096 | 0 |
| chr 10 | 4096 | 0 |
| chr 11 | 4096 | 0 |
| chr 12 | 4096 | 0 |
| chr 13 | 4096 | 0 |
| chr 14 | 4096 | 0 |
| chr 15 | 4096 | 0 |
| chr 16 | 4096 | 0 |
| chr 17 | 4096 | 0 |
| chr 18 | 4096 | 0 |
| chr 19 | 4096 | 0 |
| chr 20 | 4096 | 0 |
| chr 21 | 4096 | 0 |
| chr 22 | 4096 | 0 |
| chr 23 | 4096 | 0 |
| chr 24 | 4096 | 0 |
| chr 25 | 3519 | 577 |
| chr 26 | 3458 | 638 |
| chr 27 | 4096 | 0 |
| chr 28 | 4096 | 0 |
| chr 29 | 4096 | 0 |
| chr 30 | 4096 | 0 |
| chr 31 | 4096 | 0 |


## Round 002 commentary

Started from verified map e8e02bb2f66d6ce4b7a163d517a2a93414f9ef26ad9568f88dc17c7fcbfdda83. Entire prior commentary preserved in analysis/round-002/commentary-round-001; frozen before/baseline/phase1-state remain unchanged. Reconciled 572 carried classified blocks and 187 new blocks, with complete current 147968-byte classified readability scope. Functional catalog/findings and exact phase state live in analysis/commentary-round-002. Coherent source batch verified byte-identical; final handoff verification/reading refresh follows. No structural edits, audit, cleanup, archive or publication.

Round002 commentary completed: fresh byte-identical verification and reading refresh pass; all 1017 scaffold entries/542 units reviewed, no classified readability ranges deferred. Handoff: analysis/handoff-commentary-round-002.md. Scope/identities: analysis/commentary-round-002/scope-check.json. Classification remains56.44%; final editorial acceptance pending.

## Round002 redirect — r002-residual-contracts (in progress)
Input/output map e8e02bb2f66d6ce4b7a163d517a2a93414f9ef26ad9568f88dc17c7fcbfdda83 unchanged. Frontier analysis/redirect/r002-residual-contracts/frontier.md. Investigating clamped32-entry renderer command table, independent NMI/audio/OAM residual avenues; no classification changes.
Round002 redirect checkpoint: eleven consumer-anchored tables now researched, all targets followed; six inline tables extend first renderer/actor graphs. tables-graph.json10721context records pending review. Independent audio consumer/pattern evidence supports bounded residualData (no annotation yet). Details/current frontier in r002-residual-contracts/frontier.md. ROM/map/source unchanged.
Round002 redirect continued: extendedgraph11959contextrecords; decisions.md persists mapper/OAM/upload/boss constraints and candidateData rationale. Before final packaging, acceptedCode inline-dispatch inventory now checks independent bank4/5/6 opportunities; concrete new tables will stay in same redirect. No classification edits or workflowcycle yet.
Round002 redirect source-wide dispatcher triage found3additional independently bounded tables (C6C2/8,bank6 85C7/4,86F1/3); alltargets now following in same batch. Prior two accepted inline groups excluded. Frontier/decisions remain active; no phase completion.
Round002 redirect corrected newvideo tablebase toC8C2 (primaryCPU51391=C8BF;C6C2istarget). Correctedgraph16449records; no unofficialbarriers. Independentfightgraph exposed5furtherboundedtables, alltargets following. Actualerror/correction durable video-root-correction.json. No badroots proposed/classified.
Round002 redirect interim coherentpacket59705unique bytes29870Code/29835Data; noacceptance. Corrected19750contextgraph zerooverlap/acceptedData conflict. Twelve newlyexposed nestedfightdispatchtables are nowfollowed in samephase; package remainsinterim. Frontier hasexactscopes/corrections. No ROM/map/source changes.
Round002redirect22185records,interim64074proposedbytes33987Code/30087Data,noacceptance. Twelvepreviouslyexposedtablesfollowed;nextnestedtables active. MixedB537command/recordpointers localized; no84entryCodeclaim. Decisions/frontier durable.
Round002redirectgraphclosure24311records;B591independentconsumerconfirmsmixedboundary;allnewdispatchesfollowed. Added1280metatileData. Packet70102proposed38038Code/32064Data,noneaccepted,zerooverlap/conflict/viewMismatch. Finalledger/verify/handoffpending.
Round002redirect:17constantA/Ybank-service pairs resolved; graph29597records; bank2BE58/8table targets active. Existingcredits/AD4E scopes localized. bank-call-contracts.json primary evidence. Prior70102count interim; noROM/map/sourceedits.
Round002redirect activecontinuation:8975fightData inspected,interim83967proposedunique. Produceraudit newcode24pairs,5newtargetentriesactive. Freshsourceverify/mapvalidatepass. Oldclosuretextsupersededbythisfrontier; noannotation/ROM/sourcechanges.
Round002redirect fixedveneerfamily72rootsfollowed32176contexts. ThreeCAF4descriptorsprove secondary/thirdstaticorigins3A610/3A910,length768,dest0500; main39D10agreesnaturalproof. NES-001remains. Newpairs/FECBcontinuationpending,samephase.
Round002redirect35669contextgraph,31constantbankpairs;4additionalexacttablesactive,includingAA07nullindices3/4excludedCode. JourneyData8600bytespositivelyinspectedwithB000codeboundary/253byteprefixexclusion. Samephase,finalcounts/ledgerpending.
Round002redirect36916contextgraphsettled,32constantbankpairsalltargets; newdispatchinventoryonlyacceptedcredits. Packet109023proposed51372Code/57651Data,projection5169unknown; actualaccepted114192unknownunchanged. PositiveData/excludedmixedcodeboundariesdurable. Lastaccepted-source directfrontierauditthenledger/leads/handoff.
Round002redirectsourcefrontier4edges:2supportedstartupcontinuationsactive;OAMbarrierexcluded;audiofalseedgeinfeasiblebut3independentskipprefixentriesactive(sharedcontract). C058normalreturnproofdurable. Nomap/acceptancechange.
Round002redirect38284contexts,sourcefrontiercontinuationssettled;C1CD16startupmenuhandlersactive. Interim109205proposed,projection4987unknown,actual114192unknown. contracts-index validates64groups/564words,3nullentriesexcludedCode beforemenuaddition. Samephase,noclassificationedits.

## Round002 redirect completed — coherent ready packet
Attempt analysis/redirect/r002-residual-contracts; input/output checkpoint e8e02bb2f66d6ce4b7a163d517a2a93414f9ef26ad9568f88dc17c7fcbfdda83 unchanged. Graph38896contexts,68tables/597words/3nulls,32constantbank-servicepairs allsupportedtargets followed; sourcefrontier onlyAD4EOAM. New/mixedtable corrections and uploadorigin contracts durable.
Produced R002-DISPATCH-CALL-CONTRACTS,R002-PRG-RESOURCE-DATA,R002-TRANSFER-DESCRIPTORS; updated R001-UPLOAD-ORIGIN history. Proposed109574unique NEW bytes51857Code/57717Data,zeroacceptedbytes. Actual147968/262160classified56.44%,114192Unknown; projected4618Unknownifallaccepted. Exactledger258currentranges; positiveData inspection/exclusions preserved. Configuredsourceverifyok/byte_identical,mapvalidateok; ROM/map/state/source/reading unchanged withfreshidentities. Fullcurrent-source readability remainsvalidinputmap; nextacceptance needs independentdisassembly thenfullcommentary.
Handoff analysis/handoff-redirect-round-002.md; coordinator primary-contract review then independentdisassembly round003. Thisisnotterminalexhaustion/whole-ROMcompletion. Toolkit0bugs/1existingNES-001 missingfeature,no newtoolkitissuesfound. Noarchive/cleanup/publication/toolkitedits.

## Round003 disassembly — independent review in progress
Input checkpoint e8e02bb2f66d6ce4b7a163d517a2a93414f9ef26ad9568f88dc17c7fcbfdda83; actual147968classified/114192Unknown unchanged. Bounded review method and frontier:analysis/disassembly-round-003/frontier.md. Reviewing exact proposal files only; full current-source commentary remains preserved and will need separate reconciliation after acceptance.

Round003 acceptance persisted:579Code/311Data regions added through map.annotate after review.md. map.validate passed; analysis/state.json and maps/current.json saved. Preliminary unique union257542classified/4618Unknown, fresh checkpoint/byte-identical verification running; final metrics will recompute independently.

## Round003 disassembly completed — independent combined acceptance
Input map e8e02bb2f66d6ce4b7a163d517a2a93414f9ef26ad9568f88dc17c7fcbfdda83; output map 69b1b618068fdb8428fbc9696b53b84b65a54514624ac34cccc704facdd7d980. Accepted109574unique new bytes=51857Code+57717Data,27120instruction contexts/24604physical starts,579Code regions/311Data intervals. Fresh configured-binary decode/physical operand identity/nonoverlap checks passed;68bounded tables/597words/3nulls and32constant bank-service producer paths independently checked. Data positive consumer/pattern/neighbor inspection and exact generic-role limits recorded in analysis/disassembly-round-003/review.md and data-review.json. All prior region records/source/names/commentary prose/symbols/reading remain unchanged, preservation-checks.json.

Independent old+new35509context direct-successor audit resolved apparent branch fallthroughs using immediate/successive-branch/PHP-PLP/CPX carry facts; remaining AD4E03 OAM residue has genuinely unresolved interleaved wrap/start/end constraint. No obvious supported direct continuation or researched dispatch target left deferred. B53745commandwords and39recordpointers remain correctly split; invalidzero-command KIL excluded, nulltableentries not Code. Three static768byteCHR upload origins independently confirmed, but all1215executablebytes remain Unknown underNES-001. No blanket natural reachability or complete global selector domain asserted.

Actual residual4618bytes/210exact physical intervals:analysis/unknown-round003.json, annotated disposition ledger analysis/disassembly-round-003/unknown-ledger.json; per-bank counts analysis/metrics-round003.json. MixedBF8A..C00F134bytes, highentropy1097B..10A77253bytes, isolatedOAM03 and short unselected/mixed local fragments remain structurally ambiguous. Short residues are not rejected just for missing callers; unsupported role/bounds remain. Dynamic bank/vector/script selectors and precise genericData schemas are semantic/context questions. Retained broad stage1–4,forest/cave,tournament,finale/credits,JAR/BIBILA scenarios remain applicable; no new concrete boss initializer/route, no unchanged replay/arbitrary RAM sweep. This is a substantial easy-gain handoff, not terminal exhaustion.

Fresh unique checkpoint maps/round-003-disassembly.json and generated/round-003-disassembly verified ok=true,byte_identical=true; analysis/round-003-disassembly-verification.json. ROM identity unchanged. Full-current-source readability remains valid for prior map only; separate commentary reconciliation now required across enlarged current source while preserving frozen originals/prior review credit/history. No editorial/archive audit performed.

Toolkit:0confirmed/suspected bugs,1existing documented missing featureNES-001; no new toolkit issues found. See analysis/toolkit-issues.md. No toolkit changes, archive, deletion/cleanup or publication. Disk26GiB free. All internal state/source/assets local. Leads R002-DISPATCH-CALL-CONTRACTS,R002-PRG-RESOURCE-DATA,R002-TRANSFER-DESCRIPTORS verified with scope limits; outcomes appended without erasing history.

ROM classification: 98.24% (257542 / 262160 bytes classified; 4618 bytes unknown).

| Space/bank | Classified | Unknown |
|---|---:|---:|
| header 0 | 16 | 0 |
| prg 0 | 8183 | 9 |
| prg 1 | 8192 | 0 |
| prg 2 | 7763 | 429 |
| prg 3 | 7787 | 405 |
| prg 4 | 8186 | 6 |
| prg 5 | 7814 | 378 |
| prg 6 | 8169 | 23 |
| prg 7 | 8086 | 106 |
| prg 8 | 7931 | 261 |
| prg 9 | 7866 | 326 |
| prg 10 | 7896 | 296 |
| prg 11 | 8121 | 71 |
| prg 12 | 7823 | 369 |
| prg 13 | 7939 | 253 |
| prg 14 | 8060 | 132 |
| prg 15 | 7853 | 339 |
| chr 0 | 4096 | 0 |
| chr 1 | 4096 | 0 |
| chr 2 | 4096 | 0 |
| chr 3 | 4096 | 0 |
| chr 4 | 4096 | 0 |
| chr 5 | 4096 | 0 |
| chr 6 | 4096 | 0 |
| chr 7 | 4096 | 0 |
| chr 8 | 4096 | 0 |
| chr 9 | 4096 | 0 |
| chr 10 | 4096 | 0 |
| chr 11 | 4096 | 0 |
| chr 12 | 4096 | 0 |
| chr 13 | 4096 | 0 |
| chr 14 | 4096 | 0 |
| chr 15 | 4096 | 0 |
| chr 16 | 4096 | 0 |
| chr 17 | 4096 | 0 |
| chr 18 | 4096 | 0 |
| chr 19 | 4096 | 0 |
| chr 20 | 4096 | 0 |
| chr 21 | 4096 | 0 |
| chr 22 | 4096 | 0 |
| chr 23 | 4096 | 0 |
| chr 24 | 4096 | 0 |
| chr 25 | 3519 | 577 |
| chr 26 | 3458 | 638 |
| chr 27 | 4096 | 0 |
| chr 28 | 4096 | 0 |
| chr 29 | 4096 | 0 |
| chr 30 | 4096 | 0 |
| chr 31 | 4096 | 0 |


## Round003 commentary reconciliation started

Round003 map identity 69b1b618068fdb8428fbc9696b53b84b65a54514624ac34cccc704facdd7d980: 68361 Code, 90877 Data, 98304 Image, 4618 Unknown bytes. Full round002 commentary is uniquely snapshotted at analysis/round-003/commentary-round-002 with per-file identities at analysis/commentary-round-003/preservation-identities.json. Frozen originals are retained. Current phase remains in_progress; round002 readability credit remains valid for its unchanged physical regions only.

Current functional frontier: all 579 new Code regions (51857 bytes), 311 new Data regions (57717 bytes), and affected prior explanations. First batch: audio bank header/resource formats and renderer text/dictionary/sprite/OAM mechanics. Other banks pending. Final verification/read and current-scope readability assessment remain pending; no redirect eligibility asserted. Exact added scope: analysis/commentary-round-003/new-regions.json; phase: analysis/commentary-round-003/phase.json.


Round003 commentary checkpoint: {'Code': {'regions': 101, 'bytes': 12040}, 'Data': {'regions': 17, 'bytes': 17985}}; 772 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 101, 'bytes': 12040}, 'Data': {'regions': 230, 'bytes': 30476}}; 559 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 101, 'bytes': 12040}, 'Data': {'regions': 230, 'bytes': 30476}}; 559 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 101, 'bytes': 12040}, 'Data': {'regions': 230, 'bytes': 30476}}; 577 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 101, 'bytes': 12040}, 'Data': {'regions': 230, 'bytes': 30476}}; 577 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 201, 'bytes': 22995}, 'Data': {'regions': 239, 'bytes': 33150}}; 455 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 248, 'bytes': 26939}, 'Data': {'regions': 251, 'bytes': 43738}}; 395 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.

Round003 commentary sequential continuation completed a coherent bank3/bank4 checkpoint, not the phase: new147Code/14899bytes and21Data/13262bytes brought cumulative reviewed added scope to248Code/26939bytes and251Data/43738bytes. Added278behavior/contract entries and context-specific movement/scene/script aliases. Corrected all bank3/bank4 affected-old explanations plus audio pitch fallback and additional stale local continuations. Current395pendingrows:331newCode/24918bytes,fouraffectedoldCode/79bytes,60Data/13979bytes; all lie in banks5–7. Fresh configured verify byte_identical=true and readingcopy refreshed; scope-check independently preserves full partition,input/map identities,frozenoriginals,prior542unitIDs and all historical labels/definitions. Remaining-range handoff updated for same-phase fresh continuation. No redirect/full-readability/final-editorial gate claimed. No new toolkit issues found; existingNES-001 remains the single documented missing feature, no toolkit changes.


Round003 commentary checkpoint: {'Code': {'regions': 313, 'bytes': 34187}, 'Data': {'regions': 266, 'bytes': 51419}}; 314 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 313, 'bytes': 34187}, 'Data': {'regions': 266, 'bytes': 51419}}; 314 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 388, 'bytes': 36838}, 'Data': {'regions': 275, 'bytes': 51513}}; 229 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 399, 'bytes': 39308}, 'Data': {'regions': 279, 'bytes': 51567}}; 214 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 410, 'bytes': 41245}, 'Data': {'regions': 281, 'bytes': 51587}}; 201 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 418, 'bytes': 43385}, 'Data': {'regions': 281, 'bytes': 51587}}; 193 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 433, 'bytes': 45403}, 'Data': {'regions': 284, 'bytes': 54085}}; 175 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 488, 'bytes': 46193}, 'Data': {'regions': 288, 'bytes': 54151}}; 116 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 488, 'bytes': 46193}, 'Data': {'regions': 288, 'bytes': 54151}}; 116 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 488, 'bytes': 46193}, 'Data': {'regions': 288, 'bytes': 54151}}; 116 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 523, 'bytes': 48485}, 'Data': {'regions': 291, 'bytes': 55606}}; 76 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 523, 'bytes': 48485}, 'Data': {'regions': 291, 'bytes': 55606}}; 76 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 549, 'bytes': 50469}, 'Data': {'regions': 298, 'bytes': 56197}}; 43 classified intervals still pending. Exact frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Continue same phase, no redirect eligibility.


Round003 commentary checkpoint: {'Code': {'regions': 579, 'bytes': 51857}, 'Data': {'regions': 311, 'bytes': 57717}}; 0 classified intervals pending. Current frontier: analysis/commentary-round-003/remaining-ranges.json; phase.json stores per-bank counts. Current-source readability complete; final editorial acceptance remains pending.

## Round003 redirect started — r003-local-residuals
Full current classified readability gate met; input69b1b618068fdb8428fbc9696b53b84b65a54514624ac34cccc704facdd7d980. Map/state/source unchanged. Research checkpoint analysis/redirect/r003-local-residuals/frontier.md. Reopening narrower positive Data and finite veneer-family claims rather than inheriting whole-gap exclusions. Exact4618Unknown complement reused; no accepted bytes reproposed. Connected handler follow-through and independent OAM/progression review pending.
Round003redirect milestone1: exact sourcecontexts/unknownconsumers saved inr003-local-residuals. NMI stack-builtF50Ereturn provesmissingF50F22bytecontinuation; BRKfamily22validunknown wrappers/7null wrappers split, targetsalreadyacceptedCode.158Data/2443bytes INTERIMpositivepattern candidates need finalboundaryreview. Currentfrontier updated; samephasecontinues, map/state/source unchanged.
Round003redirect milestones2–3: fresh193newinstructionrecords355Codebytes;161Data2480bytesINTERIM+21BRKoperandpairs42Data. Boundaries refined/headerfragments excluded. Fixed36JMPfamily+21validBRKwrappers andNMIstackreturn followed;noinstructionbarriers. SupportedC2CCprogression shortcutreachesShingan DEFENDUPPER commandcombatprompt;4tracedframes872physical/898contextroots,aggregate_dropped0,artificial. ActualFDB2scriptrecord38fullencountershortcutnowactivefrom842snapshot; no arbitraryselectororprerequisiteforcing. Frontier/evidence inr003-local-residuals;map/sourceunchanged.
Round003redirect milestone4: source-derivedactualscriptrecord38shortcutfrom842reaches lateblue-orbarena/goldarmoredopponent;Aandup+Bcombat exercised,Rickknockdownobserved.4tracedframes1780physical/1900contextroots,aggregate_dropped0;0Unknownfetchesinbothnewscenarios. Bossnameunconfirmed. Combinedreadycandidatepacket2895uniqueNEW=373Code/201instructions+2522Data/182intervals,zerooverlap;projection1723UnknownonlyIFaccepted,actual4618unchanged. Finalledger/leads/handoff/verificationpending;frontierupdatedr003-local-residuals.
Round003redirect coordinatorreasoningreview: correctednullcalleeasstructuralwrapperprerequisite,adding7anchoredBRK/RTSmembersandfiveanchoredD700JMP0000memberswithout0000Code/useclaims. Finalcandidatepacket2940uniqueNEW=402Code/220records+2538Data/190intervals;projection1678UnknownIFaccepted (463PRG/1215CHR),actual4618unchanged. Earlierexclusionreasoningpreserved/correctedinfrontier. Freshsourceverifybyteidentical/mapvalidateok,identitiesunchanged. Finalrecords/handoffpending.
Round003redirect COMPLETEreadybatch: handoffanalysis/handoff-redirect-round-003.md;input/outputmap69b1b618068fdb8428fbc9696b53b84b65a54514624ac34cccc704facdd7d980unchanged.Actual257542/262160=98.24%,4618Unknown. ProducedR003-LOCAL-STATIC-CODE/R003-RESIDUAL-POSITIVE-DATA;2940NEWproposed(402Code/2538Data),notaccepted. Exact210rangeledger/projection1678UnknownIFaccepted.Freshconfiguredrelease mapvalidate/sourcebyteverify pass; currentreadabilitycompleteunchanged. Bothsource-derivedprogressionvisitscomplete; historypreserved. No terminalexhaustion/editorial/archiveclaim. Nextindependentdisassembly; nextcommentaryfreshbaselinepreparationseeanalysis/coordinator-preparation.md.

Round004 disassembly started: independent review of combined round003 redirect packet. Exact input hash 69b1b618068fdb8428fbc9696b53b84b65a54514624ac34cccc704facdd7d980; map/source preserved. Frontier analysis/disassembly-round-004/phase.json.

## Round004 disassembly — independently accepted corrected batch
ROM classification: 99.36% (260481 / 262160 bytes classified; 1679 bytes unknown).
Accepted 2939 new unique bytes: 402 Code (220 instruction records), 2537 Data (190 intervals). Independent configured-release fresh decode matched every proposal instruction; all physical bank slots, complete instruction bounds, Unknown-only overlap, accepted consumer mappings and ordinary successor closure checked. Exact positive patterns/current readable source and finite wrapper/stack contracts inspected. Corrected packet error: B7DE is 0D, not FF; retain that byte Unknown, classify only B7DF..B7E3 five FF bytes bounded by 0D/00. Historical packet unchanged; correction analysis/disassembly-round-004/accepted-data.json.
Static structural claims do not establish natural use. Null BRK/JMP wrappers do not classify or execute address0000; BRK inline pairs remain Data. NMI F50F entry follows synthetic F50E stack return. Unchanged artificial progression evidence reused (no fresh gameplay needed; both retained scenarios had zero Unknown fetches). All prior regions/metadata preserved identically, maintained commentary source SHA f648a17cda80f3e0cc95e1e2421310184da4f98abe33902f33562cd37a4961c2 unchanged. No source editorial claim for new map.
| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3900 | 4179 | 0 | 113 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5492 | 2697 | 0 | 3 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7674 | 510 | 0 | 8 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7511 | 675 | 0 | 6 |
| prg 13 | 5481 | 2705 | 0 | 6 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6117 | 2059 | 0 | 16 |
| chr 0 | 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 0 | 8192 | 0 |
| chr 2 | 0 | 0 | 8192 | 0 |
| chr 3 | 0 | 0 | 8192 | 0 |
| chr 4 | 0 | 0 | 8192 | 0 |
| chr 5 | 0 | 0 | 8192 | 0 |
| chr 6 | 0 | 0 | 8192 | 0 |
| chr 7 | 0 | 0 | 8192 | 0 |
| chr 8 | 0 | 0 | 8192 | 0 |
| chr 9 | 0 | 0 | 8192 | 0 |
| chr 10 | 0 | 0 | 8192 | 0 |
| chr 11 | 0 | 0 | 8192 | 0 |
| chr 12 | 0 | 7615 | 0 | 577 |
| chr 13 | 0 | 7554 | 0 | 638 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete: 464 PRG +1215 CHR Unknown, exact complement analysis/disassembly-round-004/unknown-ranges.json. PRG residuals inherit localized unresolved contracts in round003 ledger, plus B7DE; no Data inferred from absence of execution. CHR executable origin evidence retained; NES-001 remains unsupported uploaded views. Not terminal exhaustion. Fresh map.validate ok; checkpoint maps/round-004-disassembly.json SHA256 9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5; generated/round-004-disassembly rebuild byte-identical, analysis/round-004-disassembly-verification.json.
Toolkit: no new toolkit issues found; zero confirmed/suspected bugs, one existing missing feature NES-001 (analysis/toolkit-issues.md), no blocker to this batch. No toolkit/source/history cleanup or publication performed. Next full current-source commentary; first preserve ENTIRE commentary under unique history and prepare fresh canonical current-map baseline per analysis/coordinator-preparation.md; carry source and physical review credit, reverify. Do not overwrite original frozen files in history or modify toolkit.

## Round004 commentary — preparation and carried-source milestone

Entire prior commentary moved intact to analysis/round-004/commentary-round-003; fresh documented prepare passed and generated a current-map canonical baseline (2092 scaffold rows). Historical file hashes are recorded in analysis/commentary-round-004/preparation.json. Physically reused 1649 classified blocks and all 2340 prior unit records; no old aliases/operand definitions were intentionally discarded. New 402 Code/2537 Data bytes have source explanations, with current resource-note precision and contract checks still in progress. Fresh coherent verify passed byte-identical; final reading refresh and readability assessment remain. No structural/map/state/toolkit edits or final audit/archive execution.

## Round004 commentary — complete current-source readability

All 2092 current scaffold rows and 3063 unit-inventory records reviewed. Preserved all 2340 prior units/aliases/operand definitions and complete historical commentary hashes. New 402 Code/2537 Data bytes reviewed; exact zero pending frontier. Latest configured verification byte-identical, reading refreshed, canonical baseline/manifest/scaffold/source-location contract passes. Only final editorial audit is pending in read-only archive status; no final audit/archive executed. Details and exact hashes: analysis/handoff-commentary-round-004.md and analysis/commentary-round-004/scope-check.json.

## Round004 redirect started — r004-family-residual-review
Input current/state/map checkpoint9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5; commentary gate accepted,260481classified/1679Unknown. Primary residual bytes, current neighbors/source, fresh configured decode and bank-resolved direct references saved in attempt residual-primary.json. Reopening localized finite-slot and mirrored optional-call contracts; broader invalid menu/code fragments stay split. plan.md records prior barriers/changed inference/discriminators. No map/state/source changes.

Round004 redirect COMPLETE readybatch: analysis/handoff-redirect-round-004.md; checkpoint9aa2f27dff084ce877ac2f2271721950e2bf4e745c3844514504e33f7c3c23f5unchanged. Current260481/262160=99.36%,1679Unknown=464PRG+1215CHR. ProducedR004-LOCAL-SLOT-CONTRACTS:31NEWproposed=25Code/15instructions+6Data/3intervals,zeroacceptedoverlap; projected1648UnknownIFaccepted. Corrected localized slot/copy/pairedcall inference; invalid prefixes/NOPalternatives remainunresolved. All33residualdispositions and independentavenues/progressionreview in r004-family-residual-review/decisions.md+unknown-ledger.json. Freshconfigured mapvalidate/sourcebyteverify pass; protectedidentities unchanged. No terminalexhaustion/editorial/archiveclaim. Next independentdisassembly thenfullcurrentcommentary; preservefreshbaselineworkflow/history.

## Round005 disassembly — localized contracts independently accepted
ROM classification: 99.37% (260512 / 262160 bytes classified; 1648 bytes unknown).
Accepted all 31 proposed new unique bytes: 25 Code (15 complete instruction records), 6 Data (3 intervals), all Static. Configured release freshly decoded all candidates, exact effective physical 8KiB bank slots and lengths matched, Unknown-only placement checked, ordinary successors resolved accepted/new Code. All earlier regions and metadata remain identical. Primary finite-family grid, exact inert twins, menu stack/IRQ contract, movement worker/contact scratch flow and mirrored edge handlers reviewed independently; see analysis/disassembly-round-005/review-findings.md and fresh-code-review.json. No observed execution or natural entry inferred. The instruction BNE $B7E7 targets accepted physical $B7F7; file and CPU names differ by header/bank placement and are not interchangeable.

Accepted competing-interpretation review: fourth-byte RTS family members match independently bounded finite slot grids and existing return positions, including JMP members; the repeated role is stronger than isolated $60/padding. Twin60000060 slots share exact boundary placement and an already accepted first RTS in one copy, discriminating a no-op service template; middle zeros are literal Data, not BRK operands. Menu suffix is independently complete with correct service07/PRG01 inline pair and RTI+3, conditional selection return and two-PLA cancellation followed by accepted title initializer; preceding malformed JSR remains Unknown and does not veto the suffix. Coordinate integration preserves actorX, commits positions and contact code reloads scratch, giving a coherent alternate complete entry. Mirrored skipped JSRB052 slots each have exact three-byte skip, matching accepted returning service and paired transition continuation; their incoming complementary branches do not execute them, but the duplicate intended slot structure is supported. Arbitrary Data alternatives lack a consumer/pattern explaining those independent contracts. No original generator or natural invocation claim.

Connected continuations are already classified: menu selector/title init, integration/contact return paths, paired-state init and B052 service. No further supported unclassified connected path emerged. Remaining PRG intervals retain the localized dispositions and counterexamples in analysis/redirect/r004-family-residual-review/decisions.md, including NOP-vs-fill ambiguity, malformed partial menu/cache fragments, mixed target grid and unanchored 253-byte block. This is not terminal exhaustion; redirect may revisit a corrected premise. No minimum gain or repetitive gameplay replay imposed. Broad representative stages1–4, mechanics, late combat, ending/scrolling credits and full initializer routes already exercised; saved scenarios reviewed and reused, zero fresh execution coverage claimed. No known practical withheld milestone.

| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3910 | 4181 | 0 | 101 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5495 | 2697 | 0 | 0 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7676 | 512 | 0 | 4 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7515 | 677 | 0 | 0 |
| prg 13 | 5487 | 2705 | 0 | 0 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6117 | 2059 | 0 | 16 |
| chr 0 | 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 0 | 8192 | 0 |
| chr 2 | 0 | 0 | 8192 | 0 |
| chr 3 | 0 | 0 | 8192 | 0 |
| chr 4 | 0 | 0 | 8192 | 0 |
| chr 5 | 0 | 0 | 8192 | 0 |
| chr 6 | 0 | 0 | 8192 | 0 |
| chr 7 | 0 | 0 | 8192 | 0 |
| chr 8 | 0 | 0 | 8192 | 0 |
| chr 9 | 0 | 0 | 8192 | 0 |
| chr 10 | 0 | 0 | 8192 | 0 |
| chr 11 | 0 | 0 | 8192 | 0 |
| chr 12 | 0 | 7615 | 0 | 577 |
| chr 13 | 0 | 7554 | 0 | 638 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete: 433 PRG +1215 CHR Unknown; exact complement analysis/disassembly-round-005/unknown-ranges.json. Existing NES-001 prevents supported uploaded-Code representation of origin-backed CHR payloads; no generic Data fallback or invented views. Fresh map.validate succeeded; checkpoint maps/round-005-disassembly.json SHA256 c16412752368b098a89ee5bd35b428de171ffbd65a52d5897820104c11e803d5; generated/round-005-disassembly verifies byte-identical (analysis/round-005-disassembly-verification.json). Current source untouched: its prior readability scope was 2092 rows/3063 units; new map needs fresh full current-source commentary. Final editorial audit pending.
Toolkit: no new toolkit issues found; existing missing feature NES-001 only, zero confirmed/suspected bugs (analysis/toolkit-issues.md). No toolkit edits, deletion, archive or publication. Next coordinator preserves ENTIRE current commentary history and prepares fresh baseline per analysis/coordinator-preparation.md before separate commentary worker.

## Round005 commentary gate accepted
2102 rows/3081 units complete; all3063 prior identities and full commentary history preserved; empty remaining scope, fresh byte-identical verification and reading copy, canonical baseline/scaffold valid. Coordinator accepted analysis/handoff-commentary-round-005.md and check-scope.py. Final editorial audit pending.

## Round005 redirect started
Attempt analysis/redirect/r005-complete-suffix-contracts; input c16412752368b098a89ee5bd35b428de171ffbd65a52d5897820104c11e803d5. Corrected complete-suffix inference being tested, then independent residual review. No map/state/source mutation.

## Round005 redirect complete: combined suffix batch ready
Checkpoint c16412752368b098a89ee5bd35b428de171ffbd65a52d5897820104c11e803d5 unchanged;260512/262160classified99.37%,1648Unknown433PRG+1215CHR. analysis/handoff-redirect-round-005.md; attempt r005-complete-suffix-contracts. Produced R005-COMPLETE-COPIED-SUFFIXES,14NEWproposedStaticCodebytes/eightinstructions,zeroData/overlap; projected1634UnknownonlyIFaccepted. Exactlocalacceptedtwins/full77byte mixed-rolecopy/closedbankreturn+fadecontracts correct prior whole-fragment exclusions; unresolvedleadingoperands stayUnknown. Allconnected continuations and independentresidualsuffixes assessed, no useful avenue deferred for scope. All16progression milestones reviewed/no practicalshortcutwithheld; no unchangedruntime replay. Freshconfigured mapvalidate/sourcebyteverify pass, protectedidentities unchanged, exact25intervalledger retained. No terminalexhaustion/editorialaudit/archive/toolkitedits. Next independentdisassembly then fullcurrentcommentary/redirect.

## Round006 disassembly — complete copied suffix contracts accepted
ROM classification: 99.38% (260526 / 262160 bytes classified; 1634 bytes unknown).
Accepted R005-COMPLETE-COPIED-SUFFIXES: 14 new unique Static Code bytes, eight complete instruction records in five intervals; zero Data. Fresh configured release decode exactly matches proposed lengths/opcodes/views; physical bank mapping, Unknown-only placement, prior-region preservation and all ordinary successors checked. Exact ROM comparisons and accepted anchor kinds independently rechecked. Primary decisions.md, exact-comparisons.json, fresh-candidate-decode.json, accepted-contract-source.json and residual-primary.json in analysis/redirect/r005-complete-suffix-contracts reviewed. No execution or natural entry inferred.

Physical B7CB..CD and B7FE..B800 each independently match adjacent accepted AND #07/RTS pairs; argument A returns masked A, preserves X/Y and consumes one caller return. Missing leading LDA operands do not invalidate these complete suffixes. BF8B..8E matches two accepted JSR F059/RTS wrappers; fixed F059 dispatch saves the current PRG selector and restores it through F42D before returning, closing bank and stack contract. Precondition is valid service A/Y/scratch, not an observed caller. BFB6 RTS occupies the sole missing Code byte in the exact 77-byte mixed-role copy BF3D..BF89=BF8F..BFDB: 39 Data bytes followed by 38 Code bytes. This independently fixes its return role and boundary, unlike an isolated $60. 1FFE8..EA JMP C580 matches the adjacent accepted tail and another fixed wrapper; C580 clears carry then balances status/A pushes while performing sound/fade and returns using the existing caller frame. Prefix03/2F/70 bytes remain Unknown. Opaque copied-data alternatives do not explain these local accepted-role boundaries and closed mechanics; no original generator claim.

All supported connected continuations are accepted Code: physical F059 maps to 1F069; C580 to 1C590. Their dispatch/restore and fade paths are already classified. No new supported Unknown continuation emerged. Remaining malformed fragments, mixed BFDC target grid, EA NOP-versus-alignment slots, sprite partition, 253-byte block and small prefixes retain localized ambiguity documented by redirect decisions and residual-primary; no generic Data fallback was justified by lack of execution alone. Existing 1215 origin-backed executable CHR bytes remain unrepresentable under NES-001. No tiny-range terminal exhaustion claim: redirect may assess corrected premises and concrete new tests.

Representative stages1–4, distinct mechanics, late command combat, ending and scrolling credits already exercised; retained scenarios and redirect milestone review reused, no repetitive play/new execution claim. No known useful progression shortcut withheld.

| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3921 | 4181 | 0 | 90 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5495 | 2697 | 0 | 0 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7676 | 512 | 0 | 4 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7515 | 677 | 0 | 0 |
| prg 13 | 5487 | 2705 | 0 | 0 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6120 | 2059 | 0 | 13 |
| chr 0 | 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 0 | 8192 | 0 |
| chr 2 | 0 | 0 | 8192 | 0 |
| chr 3 | 0 | 0 | 8192 | 0 |
| chr 4 | 0 | 0 | 8192 | 0 |
| chr 5 | 0 | 0 | 8192 | 0 |
| chr 6 | 0 | 0 | 8192 | 0 |
| chr 7 | 0 | 0 | 8192 | 0 |
| chr 8 | 0 | 0 | 8192 | 0 |
| chr 9 | 0 | 0 | 8192 | 0 |
| chr 10 | 0 | 0 | 8192 | 0 |
| chr 11 | 0 | 0 | 8192 | 0 |
| chr 12 | 0 | 7615 | 0 | 577 |
| chr 13 | 0 | 7554 | 0 | 638 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete: 419 PRG +1215 CHR Unknown, exact complement analysis/disassembly-round-006/unknown-ranges.json. map.validate freshly passed; configured checkpoint maps/round-006-disassembly.json SHA256 d2bb65e4f7deb9a6913ef9b268448b2d90d8a5af4004bcbd88078c5aaa21121a; generated/round-006-disassembly is byte-identical (analysis/round-006-disassembly-verification.json). Current commentary/source and symbols.inc untouched. Previous full readability credit 2102 rows/3081 units applies to the input map; full current-source commentary is required after this map change. Final editorial audit remains pending.
No new toolkit issues found; existing NES-001 only, zero confirmed/suspected bugs; analysis/toolkit-issues.md retained. ROM/toolkit/history preserved, no archive/deletion/publication. Disk has 26 GiB available; no new bulk captures. Coordinator next preserves ENTIRE commentary history and prepares a fresh baseline before separate full commentary worker.


## Round006 current-source readability complete

All 2112 scaffold rows and 3089 unit records are reviewed; no classified-source or affected-old frontier remains. The entire prior commentary is preserved intact at analysis/round-006/commentary-round-005, with every file hash verified. Fresh canonical baseline/manifest/scaffold match round006, and all previous source labels, operand definitions and 3081 unit identities are retained.

The 14 new Code bytes (eight instructions, five intervals) now explain two A & 7 return suffixes, bank-service selector/stack restoration before the wrapper RTS, the duplicated formatter RTS within a 39-Data/38-Code mixed copy, and the sound/fade JMP tail using its existing caller frame. Accepted targets and mask operand use symbols. Unknown prefixes remain Unknown; no natural entry or original generator is inferred. Split Unknown notes and the affected numeric-copy description now reflect the accepted boundaries.

Fresh configured byte-identical verification passes and reading-after.asm is refreshed. Full-scope evidence, exact hashes and empty remaining ranges are in analysis/commentary-round-006/. Classification separately remains 260526/262160 bytes (99.38%), with 1634 Unknown (419 PRG, 1215 CHR). Final editorial audit remains pending coordinator acceptance; no final audit/archive, redirect experiments, map/state/toolkit edits, deletion or publication occurred.

## Round006 redirect started — localized residual review
Attempt analysis/redirect/r006-residual-rejection-review; input checkpoint d2bb65e4f7deb9a6913ef9b268448b2d90d8a5af4004bcbd88078c5aaa21121a. Retrieved decisive r004/r005 primary evidence, current27interval complement and accepted renderer contracts. Corrected genericData premise for narrower B804..B80F repeated component-like rows is being packaged after independent residual review. No map/state/source/toolkit mutation.

## Round006 redirect complete — narrow repeated-pattern Data batch ready
Checkpoint d2bb65e4f7deb9a6913ef9b268448b2d90d8a5af4004bcbd88078c5aaa21121a unchanged;260526/262160classified99.38%,1634Unknown419PRG+1215CHR. Handoff analysis/handoff-redirect-round-006.md; attempt r006-residual-rejection-review. R006-NARROW-COMPONENT-PATTERN proposes12NEWStaticData bytes B804..B80F,zeroCode/overlap; projection1622UnknownonlyIFaccepted. Corrected prior fullspritepartition prerequisite: three repeated component-like rows support narrower genericData after acceptedrenderer/reference/conflict inspection; prefixB801..03 and trailingB810 stayUnknown. All connected and independent residual avenues assessed; no useful scope-based deferral or terminalexhaustion claim. All16progression milestones reviewed, no known practicalshortcut withheld. Freshconfigured mapvalidate/sourcebyteverify pass, protectedidentities unchanged; exact27interval ledger retained. No map/state/source/toolkitedits, finalaudit/archive/deletion/publication. Next independentdisassembly then fullcurrentcommentary/redirect.

## Round007 disassembly — narrow repeated component pattern accepted
ROM classification: 99.38% (260538 / 262160 bytes classified; 1622 bytes unknown).
Accepted R006-NARROW-COMPONENT-PATTERN: 12 new unique Static generic Data bytes at physical B804..B80F (offset47108,length12); zero Code. Independently inspected decisions.md, localized-comparisons.json, accepted-contract-source.json and residual-primary.json in analysis/redirect/r006-residual-rejection-review. Exact ROM bytes are F8690200/00790200/F86B0210, three aligned four-field rows with constant02 third column and small/signed coordinate-like fields. The independently accepted AC11 renderer supplies a compatible offset/tile/attribute/Y vocabulary. These positive repeated field relationships support noninstruction storage after bounded reference/role inspection; no complete frame, exact schema, semantic sprite identity, natural selection or observed execution is claimed. No semantic label was invented.

Strongest Code alternative: the first row legally decodes SED;ADC#02;BRK, but its following inline software-service fields do not match the accepted service domain, and no complete stack/control contract or accepted code-family copy supports the other alignments. This negative fact alone does not prove Data; the repeated rows and independent renderer vocabulary supply the positive basis. Opaque data with unresolved meaning remains compatible. Prior inability to select a unique full16byte frame partition only refuted that stronger schema claim, not this generic interval. Bounds follow the three full pattern rows. Prefix physical B801..B803 and trailing B81060 remain Unknown; neighboring accepted RTS and pause routine are unchanged. Bank5 physical storage corresponds to CPU B7F4..B7FF under effective PRG[4,5,14,15]; header offset10 is included. Unknown-only placement, zero overlap, exact ROM hash and preservation of every prior region were checked.

Connected renderer count/escape/coordinate/tile/attribute/OAM paths are already accepted Code. No supported pointer producer or new Unknown continuation emerged; extending backward to a header or forward into60 would add an unsupported role. Reused sound redirect review of BF target grid, EA NOP-versus-fill slots, malformed copied fragments,253byte block,50byte cache fragment and tiny metadata/returns. No changed fact from this narrow data acceptance resolves their actual Code/Data or endpoint ambiguity. Those localized negative results remain revisable; this pass makes no terminal exhaustion claim. Origin-backed executable CHR1215 remains a representation barrier under NES-001, never generic Data. Representative stages1–4, distinct mechanics, late command combat, ending and scrolling credits already exercised; retained scenarios reviewed, no repetitive gameplay or new execution claim.

| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3921 | 4193 | 0 | 78 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5495 | 2697 | 0 | 0 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7676 | 512 | 0 | 4 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7515 | 677 | 0 | 0 |
| prg 13 | 5487 | 2705 | 0 | 0 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6120 | 2059 | 0 | 13 |
| chr 0 | 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 0 | 8192 | 0 |
| chr 2 | 0 | 0 | 8192 | 0 |
| chr 3 | 0 | 0 | 8192 | 0 |
| chr 4 | 0 | 0 | 8192 | 0 |
| chr 5 | 0 | 0 | 8192 | 0 |
| chr 6 | 0 | 0 | 8192 | 0 |
| chr 7 | 0 | 0 | 8192 | 0 |
| chr 8 | 0 | 0 | 8192 | 0 |
| chr 9 | 0 | 0 | 8192 | 0 |
| chr 10 | 0 | 0 | 8192 | 0 |
| chr 11 | 0 | 0 | 8192 | 0 |
| chr 12 | 0 | 7615 | 0 | 577 |
| chr 13 | 0 | 7554 | 0 | 638 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete: 407 PRG +1215 CHR Unknown across 28 exact intervals (analysis/disassembly-round-007/unknown-ranges.json). Fresh map.validate passes. Fresh checkpoint maps/round-007-disassembly.json SHA256 779823eb719828ba75e89cbc4453c9a3b1501156bbac277c88d1dbbe2e828564 and generated/round-007-disassembly rebuild byte-identically; analysis/round-007-disassembly-verification.json. Prior 2112-row/3089-unit full readability credit describes the input map only; fresh full current-source commentary is required after this change. Final editorial audit remains pending. commentary/source/game.asm, symbols.inc and other commentary artifacts untouched by this pass.

No new toolkit issues found; existing NES-001 only (analysis/toolkit-issues.md), no toolkit edit. ROM/history/evidence preserved; no archive/deletion/publication. Disk26GiB free/scratch4KiB allocation, no bulk captures or cleanup. Exact resumable frontier: coordinator preserves ENTIRE commentary history and freshly prepares canonical source, separate full commentary, then redirect against the exact new residual complement. No useful connected continuation withheld for a byte quota or phase-scope reason.

## Round007 commentary completed — current-source readability complete
ROM classification: 99.38% (260538 / 262160 bytes classified; 1622 bytes Unknown: 407 PRG + 1215 CHR). All 2114 scaffold rows, 3090 unit records and 58949 source lines are reviewed; remaining-ranges.json is empty. Entire prior commentary preserved intact at analysis/round-007/commentary-round-006 with every file hash verified. Fresh documented prepare matches canonical baseline/manifest/scaffold. Prior aliases, operand definitions and 3089 unit identities retained by physical dependency. Source explains the 12 new Data bytes as three repeated four-field rows with compatible renderer vocabulary, without a frame/schema/consumer/sprite identity claim. Affected Unknown note split exactly at B801..03 and B810. Full assessment: analysis/commentary-round-007/readability-assessment.md. Fresh configured verify is byte-identical, reading refreshed; read-only editorial contract reports only final audit pending. No remaining readability frontier. Next coordinator acceptance, then separate redirect; final audit/archive execution/cleanup/publication remain pending and unauthorized.

## Round007 redirect completed — embedded upload Data batch ready
Input/output checkpoint maps/round-007-disassembly.json SHA256779823eb719828ba75e89cbc4453c9a3b1501156bbac277c88d1dbbe2e828564 unchanged. Current-source commentary gate2114rows/3090units complete. Unique attempt analysis/redirect/r007-embedded-upload-data/. Added ready R007-UPLOAD-EMBEDDED-DATA,24newStaticData proposed/zeroaccepted:3A761..3A76C six-pointer table and3A7EF..3A7FA twelve literal command indexes. Corrected whole-upload NES-001 rejection: immutable-origin-backed embedded Data remains representable independently of Codeviews. Actual finite consumers, independent RTS/direct-entry endpoints and full260instruction secondarygraph inspected;538other executablebytes retainedUnknown. Main/thirdpayload and independentPRG avenues assessed; no useful concrete continuation withheld. No terminalexhaustion claim. Exact ledger28intervals1622Unknown407PRG+1215CHR,99.38%260538/262160; projection1598Unknown407PRG+1191CHR onlyIFaccepted24Data. Fresh configured map.validate/source disasm.verify passbyteidentical; protectedidentities unchanged; no map/state/source/ROM/toolkit edit. Handoff analysis/handoff-redirect-round-007.md; next independentdisassembly then fullcommentary/redirect. Finaleditorial/archive pending coordinator. Storage26GiBfree/scratch0payloadbytes, no deletion/publication.

## Round008 disassembly — embedded upload Data accepted
ROM classification: 99.39% (260562 / 262160 bytes classified; 1598 bytes unknown).
Accepted R007-UPLOAD-EMBEDDED-DATA: 24 unique new Static Data bytes, zero Code. Physical CHR bank13 offsets239457..239468 (3A761..3A76C) are six little-endian transfer-work pointers;239599..239610 (3A7EF..3A7FA) are twelve literal command indexes. Independent primary review: analysis/redirect/r007-embedded-upload-data/{decisions.md,origin-contract-reference.json,consumer-source.json,secondary-control-listing.txt,residual-primary.json}, and r002-residual-contracts/transfer-descriptor-contracts.json. Encoded descriptor117514 establishes physical239120->RAM0500 length768. CPU RAM addresses describe that copy contract, not ROM aliases or uploaded map views. Retained effective bank context[4,5,14,15] applies to external ROM calls; no execution or natural secondary selection claim.

Fresh configured analysis.decode independently reproduced all260 graph instructions (538 unique bytes) with exact instruction lengths, operands and context. Full graph and operands are disjoint from both islands; exact562byte graph complement is24bytes. Fresh evidence: analysis/disassembly-round-008/fresh-graph-review.json. Positive finite consumers, rather than graph absence, establish Data:063E reads paired0651+Y/0652+Y; initialized10 and comparison05 select five words through071A, explicitY0A at06C2 selects sixth0143. The sixth points to generated0143 command buffer from065D; first five point to already classified records076F/077A/0785/0790/079B. RTS0650 and direct-call entry065D independently delimit all12bytes. 06C7 initializes15=0B, reloadsX15, reads06DF+X, ORs14, calls065D, decrements15 and loopsBPL; all12indices consumed. 065D preserves15. RTS06DE and independently called06EB delimit this second12byte array. Accidental legal decode of pointer/literal bytes supplies no competing supported entry/stack contract. Exact ROM hash, origin arithmetic, Unknown-only placement, nonoverlap with previous classifications and unchanged prior regions were checked. Data annotations have no execution views.

Connected pointer/index writers, command composition, special buffer, downstream records, input, delay, OAM and scroll routines were followed in the coherent graph. Remaining538secondary executable bytes retain Unknown under NES-001, rather than being mislabeled Data. Main/third upload primary and independent PRG residual analyses in redirect decisions/residual-primary were reviewed: known main20byte records and third48byte parameters are already classified; instruction operands cannot become new independent Data islands. BF grid, EA NOP-versus-fill,253byte block, malformed fragments and tiny boundaries retain actual role/extent ambiguity. No narrower supported new role follows from accepting these finite-consumer arrays; no productive connected continuation withheld. Retained scenarios cover stages1–4, distinct mechanics, late command combat/arena14, ending and scrolling credits. No changed runtime prospect justifies repetitive gameplay. This is one completed pass, not terminal exhaustion.

| Space/bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header 0 | 0 | 16 | 0 | 0 |
| prg 0 | 2495 | 5697 | 0 | 0 |
| prg 1 | 0 | 8192 | 0 | 0 |
| prg 2 | 7496 | 695 | 0 | 1 |
| prg 3 | 3835 | 4357 | 0 | 0 |
| prg 4 | 0 | 8192 | 0 | 0 |
| prg 5 | 3921 | 4193 | 0 | 78 |
| prg 6 | 7980 | 210 | 0 | 2 |
| prg 7 | 5495 | 2697 | 0 | 0 |
| prg 8 | 2363 | 5576 | 0 | 253 |
| prg 9 | 2798 | 5392 | 0 | 2 |
| prg 10 | 7676 | 512 | 0 | 4 |
| prg 11 | 623 | 7569 | 0 | 0 |
| prg 12 | 7515 | 677 | 0 | 0 |
| prg 13 | 5487 | 2705 | 0 | 0 |
| prg 14 | 4998 | 3140 | 0 | 54 |
| prg 15 | 6120 | 2059 | 0 | 13 |
| chr 0 | 0 | 0 | 8192 | 0 |
| chr 1 | 0 | 0 | 8192 | 0 |
| chr 2 | 0 | 0 | 8192 | 0 |
| chr 3 | 0 | 0 | 8192 | 0 |
| chr 4 | 0 | 0 | 8192 | 0 |
| chr 5 | 0 | 0 | 8192 | 0 |
| chr 6 | 0 | 0 | 8192 | 0 |
| chr 7 | 0 | 0 | 8192 | 0 |
| chr 8 | 0 | 0 | 8192 | 0 |
| chr 9 | 0 | 0 | 8192 | 0 |
| chr 10 | 0 | 0 | 8192 | 0 |
| chr 11 | 0 | 0 | 8192 | 0 |
| chr 12 | 0 | 7615 | 0 | 577 |
| chr 13 | 0 | 7578 | 0 | 614 |
| chr 14 | 0 | 8192 | 0 | 0 |
| chr 15 | 0 | 8192 | 0 | 0 |

Incomplete:407PRG+1191CHRUnknown across30 exact intervals (analysis/disassembly-round-008/unknown-ranges.json). Fresh map.validate passes; maps/current.json, analysis/state.json and maps/round-008-disassembly.json are byte-identical SHA256 7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22. Fresh generated/round-008-disassembly rebuild is byte-identical; analysis/round-008-disassembly-verification.json. Input-map2114row/3090unit readability credit does not cover this changed map; fresh full commentary required. Final editorial audit pending. Commentary source/symbols preserved unchanged. No new toolkit issues found; existing NES-001 retained in analysis/toolkit-issues.md; no toolkit edit. ROM/history preserved; no archive/deletion/publication. Disk26GiBfree, scratch0payloadbytes.

Exact resumable frontier: coordinator preserves ENTIRE commentary history and freshly prepares canonical source for separate full current-source commentary, then redirect against this exact residual complement. No terminal assessment is made by this pass.


## Round008 redirect — proposed terminal incomplete

Attempt analysis/redirect/r008-terminal-structural-review/. Input/output map7009064f142f75fd2d3fe186a6c79d8d96936a2a8948d42e24d64e94612d9f22 unchanged. Current-source commentary accepted separately:2118rows/3092units reviewed, emptyfrontier. Exact recomputed complement30intervals1598Unknown=407PRG+1191CHR;260562/262160classified99.39%. No new/updated/ready leads, no proposed/accepted bytes. Localized primary rejection review covers all residual structures, independent constraints, concrete competing interpretations and why no discriminating revised test remains. Coordinator terminal inspection pending; finaleditorial/archive pending. Fresh configured map.validate and maintained-source disasm.verify pass, byte_identical=true; protected identities unchanged. No ROM/map/state/source/toolkit edits, deletion or publication. See analysis/handoff-redirect-round-008.md.

## Coordinator terminal acceptance — round008

Accepted terminal incomplete after direct inspection of rejection reasoning and primary bytes/source/grid/origin/API artifacts, not merely hashes or attempt counts. See analysis/coordinator-terminal-review.md and analysis/final-handoff.md. ROM classification: 99.39% (260562 / 262160 bytes classified; 1598 bytes unknown). Exact30interval complement407PRG+1191CHR remains Unknown. No productive frontier/ready lead/discriminating revised method remains under reviewed premises. Orchestration termination is separate from whole-ROM completion. Final editorial correction resolves stale descriptor0C comment; supported audit and final verification/document accounting recorded in commentary/editorial-audit.md and analysis/final-verification.json. No archive, cleanup, publication or toolkit edit.
