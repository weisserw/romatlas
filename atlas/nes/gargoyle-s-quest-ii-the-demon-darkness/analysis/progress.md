# Disassembly progress

Round 1 — phase disassembly completed; ROM incomplete. One substantive easy-gain pass; next phase commentary then redirect. This is not terminal investigation exhaustion.

ROM classification: 53.61% (140531 / 262160 bytes classified; 121629 bytes unknown).

Counts from unique internal classified physical intervals, including 16-byte header and CHR backing. Generic data counts; unknown raw export fallback does not. 3462 evidence-bearing regions. Structural annotation coverage 53.61%; editorial readability review has not run. Kinds: {'Data': 2287, 'Image': 131072, 'Code': 7172}.

[verification](round-001-disassembly-verification.json): ok=true, byte_identical=true; baseline separately verified. [Current internal state](state.json), [portable map](../maps/current.json), [checkpoint map](../maps/round-001-disassembly.json), [generated source](../generated/round-001-disassembly/game.asm). Exact hashes in [summary](round-001/summary-final.json).

Accepted saved fetch evidence: 2855 unique physical opcode starts, 1384 natural and 2395 artificial (overlap allowed), 4760 contextual identities. This is execution coverage, separate from classification; not a full hardware/game compatibility claim. Trace retained detail capacity0; summaries/contexts retain aggregates, no aggregate drops in startup summary. Initial180-frame traced request and two late20-frame requests timed out; final replay used smaller5-frame evidence windows and60s budgets. Timed-out RPC returned explicit error and server subprocess closed; no pending execution claim.

Static vector closure from NMI C000, reset FDD0, IRQ C144; reset physical1FDE0. Partial initial banks [null,null,14,15], observed effective contexts saved. Initial erroneous physical reset130016 discovery yielded no candidates; superseded, no classifications taken. Header, CHR pattern storage, hardware vectors, inspected direct control paths and50 maximal uniform PRG runs2265bytes are classified. CHR storage role does not identify individual asset semantics.

Natural title/menu/password and narrative visited. Two accepted artificial numeric-password shortcuts visit distinct village/castle rooms. Representative movement attempted; no combat, boss or ending observed. Down80+160 collision stops, alternate Gibea right/down and final A fail to transition. RAM0034 edit200 resets168; actor/door contract unresolved. Interrupted intro-later preserves prior intro-progress snapshot and is resumable. See [gameplay](gameplay.md), [scenarios](scenarios.json) and [ledger](investigation.md).

No initial leads consumed. Produced R1-ACTOR-TRANSITION (blocked on authoritative coordinate/transition contract), R1-PASSWORD-CONNECTED and R1-DATA-BANKS (ready for redirect research). Do not repeat unchanged attempts. Connected static closure from all saved natural/artificial roots reviewed and classified; mapper/call/indirect barriers remain. Specific next work needs consumer/actor contracts or bounded data-boundary investigation, not longer blind input sequences. Exact unknown complement: [ranges](round-001/unknown-complement.json).

Toolkit: one confirmed documentation/API usability bug NES-001, zero suspected bugs or missing-feature entries, no blocker. [Persistent toolkit report](toolkit-issues.md). Configured binary romatlas-cli0.1.0, toolkit commit244155fbf146aa62ddb58f23b7b5c16893aa7ca7; unchanged.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 185 | 8007 |
| PRG 01 | 0 | 336 | 7856 |
| PRG 02 | 0 | 69 | 8123 |
| PRG 03 | 0 | 625 | 7567 |
| PRG 04 | 0 | 218 | 7974 |
| PRG 05 | 0 | 378 | 7814 |
| PRG 06 | 0 | 126 | 8066 |
| PRG 07 | 0 | 0 | 8192 |
| PRG 08 | 2017 | 38 | 6137 |
| PRG 09 | 186 | 0 | 8006 |
| PRG 10 | 531 | 290 | 7371 |
| PRG 11 | 0 | 0 | 8192 |
| PRG 12 | 536 | 0 | 7656 |
| PRG 13 | 27 | 0 | 8165 |
| PRG 14 | 2130 | 0 | 6062 |
| PRG 15 | 1745 | 6 | 6441 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |


## Round 1 — commentary phase complete; ROM incomplete

Full current-source readability completed across all 7,172code bytes,2,287data/header/vector bytes and131,072CHR bytes. 3,534instructions,121 meaningful units,490 descriptive control labels,246 shared symbols/constants. Unknown121,629bytes retained with honest boundary notes. All 3,586 scaffold entries have mechanical review/source references; final editorial audit remains pending, not invoked. No structural annotation or execution coverage changes.

Supported preparation preserved frozen baseline/before and independent source. Consistency review corrected arithmetic overclaims (F630 high scratch ROR; F5C9 all-zero-only guard), documented title copy's256-byte X = $20 behavior, and explained actor target-cell/transition mechanics without asserting an unproved gameplay contract. Existing prior records and archive-options preserved. [Handoff](handoffs/round-001-commentary.md), [phase checkpoint](round-001-commentary-summary.json), [verification](round-001-commentary-verification.json), [readable source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [uncertainties](../commentary/uncertainties.md).

Fresh final rebuild: ok=true, byte_identical=true; input unchanged. Current/internal/frozen map SHA27bd7cdef7ca16698d11b40d200ce609451a23bd24aa694108fce8303de42b7e. Source game.asm SHA6f7fe56951de508cc907caff249edce4b9ae3a6b5adb724edf43fbfe2bf2e0e3. Next: redirect, follow connected password/actor leads and concrete consumer questions; no terminal exhaustion claim.

Toolkit: no new findings; persistent NES-001 one confirmed documentation/API usability bug, zero suspected bugs/missing features, no blocker. [Report](toolkit-issues.md). Configured release binary/toolkit unchanged.

## Round 1 redirect — active, attempt r001-contracts-20261212

Current-source readability gate accepted. Input map SHA27bd7cdef7ca16698d11b40d200ce609451a23bd24aa694108fce8303de42b7e; unchanged140531 classified/121629 unknown. [Active plan](redirect/r001-contracts-20261212/plan.md). Research only, no map/source/toolkit edits. First primary static batch recovered bank6 validator8E2E..8F55, encoder8FCA..90F7/permutation90F7..9106, decoder9106 onward and fixed-bank room/doorD6A3..DCBC. D6A3 compares authoritative0328/033C and0364/0378 against6-byte FF-terminated bank9 transition records; D7CC initializes position and mode from4-byte destination record. Changed method from rejected0034 edit: inspect actual transition records and initialized actor arrays. Exact frontier: finish decoder9294 continuation, decode bank9B500 split pointers/records, test supported destination transition from final snapshot; then non-code banks/title-inline formats. Raw decodes crossing inline/data are explicitly not proposals. API and evidence in attempt directory. Initial disk24GiB free; scratch separate. No terminal claim or handoff yet.

Redirect checkpoint2: [plan updated](redirect/r001-contracts-20261212/plan.md). Supported castle→overworld door initialization succeeded; follow-on actual record transitions visited distinct mode4 jungle and mode7 mirror interior with movement/jump/fire exercises and retained artificial fetch evidence/snapshots. Password encoder/decoder now bounded to929B RTS and15-byte permutation proven. New static map geometry (30 stage selectors, page matrices/dimensions,10 six-byte descriptors,64-byte blocks,4-byte metatiles,five tile planes) gives actionable data-container evidence; exact frontier is full bounds/generic gaps, actor continuations, late events/ending shortcuts and title inline data. No classification edits or terminal claim.

Redirect checkpoint3: durable [attempt plan](redirect/r001-contracts-20261212/plan.md) records exact bounds/late actors/title results and next frontier. New initialized stage shortcuts visited mode9 castle,mode24 arena,mode29 cave boss; source-backed camera/actor reinit reached throne boss in mode9page1,5 (boss-room evidence). No defeat/natural reachability claim. Found actual ending path bank6odd text selector→DCCB→bank11B800 eight-scene presentation→DD1B terminal loop; bounded ending shortcut experiment is next. Title-specific64-byte palette,three terminated PPU streams and sprite strip fully parsed. Map/page/spawn records have mechanically bounded parsers and primary decode artifacts. Map/source unchanged. Current unknown121629; research-only candidate gains not yet accepted.

Redirect checkpoint4: ending experiment succeeded. [Gameplay](gameplay.md) and [scenarios](scenarios.json) now persist authoritative door,combat,late stages,throne boss and actual terminal display visits. At matched main taskE430 SPDF, DCCB withBC0/7 produced NAGUS/FIREBRAND cast scenes; documentedBD1 scene-completion bypass then360neutral frames reached THANK YOU FOR YOUR PLAYING;A+Start did not leave terminal. Artificial provenance retained;no natural completion/defeated-boss claim. Ending snapshots/frames/context summaries in active attempt. Next frontier: exact ending scene/data/handler bounds and static bank-preserving actor-call closure;then package combined password/transition/tileset/map/spawn/title/ending proposals plus exact unknown ledger. Current map/source unchanged;no terminal classification exhaustion.

Redirect checkpoint5: [attempt plan](redirect/r001-contracts-20261212/plan.md) updated with ending structure bounds and exact graph frontier. Rooted static actor graph expanded beyond initial handler entries through proven bank-preserving calls and immediate persistent-state pointers; mapper-changing collision probes independently restore entry pair, correcting the conservative rejection. Active graph replay uses this return contract; then finite pointer continuation closure and combined proposal/unknown-ledger packaging remain. Ending visits and bypass already recorded in gameplay/scenarios. No classification/source edits.

Redirect checkpoint6: finite actor/player persistent-state continuation closure reached. [Actor graph](redirect/r001-contracts-20261212/actor-reviewed-graph.json) contains6439rooted instructions14574bytes across263function contracts;257bank-preserving,explicit unresolved mapper/indirect/taskfrontiers.98distinct continuationtargets from104writer/tableproofs;no newimmediatetarget remains afterfinal extraction. Includes9supported player-tableentries andall64spawn-derived actor type roots,plus bounded4-state/3-choice computeddispatches. [Ending graph](redirect/r001-contracts-20261212/ending-reviewed-graph.json) covers1268instructions2825bytes and12persistent-state targets. [Data proposals](redirect/r001-contracts-20261212/data-proposals.json)67specific/generic bounded intervals:ten tileset containers,mapblocks,30mapconfig/geometry,door/spawn/class tables,password,title,ending. Research-only proposals,not annotations. Exact proposed-unknown union and per-range disposition ledger are being built,alongside observedartificialfetch validation;combinedhandoff thenready. Earlier snapshots/source/maps/input remain unchanged. Current121629unknown unchanged.

Redirect checkpoint7: manifest validation found zero proposed-data/code or existing-code conflicts;initialcombinedmanifest69955newunknownbytes beforelastNPCaddition. LastpromisingroomNPCavenue was followedratherthandeferred:DC72 masks0122/4 andcallsBA80 inpair8/9;48splitdirectoryentries parse5-byteactors toFF pluspalette/audio,exactpoolBBAA..BE35;producedtypes1/10followed. Actorgraphnow6506instructions14728bytes,264contracts258bank-preserving,noadditionalpersistentstatetargets.69data proposalsfinal. FinalmanifestrefreshinprogressincludesNPCinitializer/catalog,artificialfetchdecodes,nearestclassifiedneighborsforeachunknownslice. Existingcurrentunknown121629andallmap/sourcebytesunchanged. Readyhandoffpackagingnext;notterminalexhaustion.

## Round1 redirect complete — ready for independent disassembly

[Combined handoff](handoffs/round-001-redirect.md) saved. Final [validation](redirect/r001-contracts-20261212/validation.json) ok=true: exact physical execution views, no incompatible instruction overlaps, no proposed data/code or existing-data conflicts. Final proposals71170newunknownbytes (18199Code+52971Data);acceptedthisphase0. Current accepted140531/262160;unknown121629unchanged. Conditional projectedunknown50459ifallaccepted.69data intervals,codeviewmanifest,124originalunknownintervals and315piecewise bank/neighbor dispositions saved. [Leads](leads.json) five ready IDs include preserved history and concrete recipes.

Connected password/initialization/door/player/actor graphs and independent data/title/ending/NPC avenues completed to useful finite boundaries. Actor graph6506instructions14728bytes;ending1268/2825;password880/1786 include old/shared bytes,not additive accepted counts. Broad initialized sideview/late/boss/terminal visits and artificial bypass provenance recorded. No terminal-exhaustion or final-editorial claim;deferred avenues give specific prerequisites/diminished prospects. Current map/internal/source/ROM hashes unchanged,prior byte-identical verification applicable. No source/classification/toolkit edits,publication,archive or workspace deletion. Existing NES-001 only;no new toolkit issues,zero blocker. Disk24GiB free,scratch4KiB,attempt153MiB;durable cited evidence retained.


## Round 2 disassembly — active independent review

Input map/state/checkpoint SHA27bd7cdef7ca16698d11b40d200ce609451a23bd24aa694108fce8303de42b7e, 140531classified/121629unknown. Baseline and prior commentary preserved. Reviewing combined r001-contracts-20261212 primary consumers, finite root/writer contracts, bank-return proof, exact boundaries and inline barriers. Review frontier: independent configured-decoder replay of explicit code views and data physical ranges; validate original classifications are preserved before annotation. Successful broad progression evidence reused; no unchanged runtime replay. No accepted changes yet.

Independent review checkpoint: configured decoder replay passed8550views/142boundedgroups; root/caller/writer/return contracts and primary data consumers reviewed in [review](round-002/review.md). Found localized negative-length spawn proposal: physical1B6A2..1A010 erroneously empty; B692..B695 is code, corrected suffix1B6A5..1C010 is2411bytes independently bounded by27mode offsets,80row pointers/records,six80byte columns andbankend. Original proposal/history unchanged; this is not toolkit defect. [Independent spawn check](round-002/spawn-independent-check.json). Annotation underway through supported API, existing regions protected verbatim; pending save/export/fresh checkpoint.


## Round 2 disassembly complete — ROM incomplete

ROM classification: 81.67% (214112 / 262160 bytes classified; 48048 bytes unknown).

Unique internal physical byte union; unknown gaps/raw fallback excluded. Added73581bytes:18199Code+55382Data (original71170supportedunion plus2411correctedspawn suffix). All original regions preserved verbatim. Counts include header/CHR structural backing; asset meanings and natural reachability are separate. [Summary](round-002/summary-final.json), [exact unknown complement](round-002/unknown-complement.json), [independent review](round-002/review.md), [decoder validation](round-002/review-validation.json).

Five ready leads consumed/verified as connected structural batches: R1-PASSWORD-CONNECTED, R1-ACTOR-TRANSITION, R1-DATA-BANKS, R1-TITLE-RECORDS, R1-ENDING-CONNECTED. Independent bounded decoder replay8550views/142groups plus finite producer/writer/caller, mapper-return and data-consumer bounds. Original negative-length bank13proposal corrected locally: B692..B695 is code; data1B6A5..1C0102411bytes. Original research artifacts preserved. No toolkit change. Static paths retain Static provenance;628accepted artificial fetch views support Observed slices with explicit edits/bypass provenance, not natural play. No new runtime execution claimed.

Existing successful broad gameplay reviewed/reused: representative sideview movement/jump/fire, latercastle,arenas,throneboss andactualterminalending. No unchanged experiment replay; no newly discriminating ordinary gameplay question remained after finite graph closure. Remaining audio/text/graphics directories need selector/extent/bank contracts and belong to next redirect after readable source; not terminal exhaustion. Produced R2-RESIDUAL-CONTRACTS (deferred to commentary/redirect; concrete starting references in handoff). Current-source commentary still covers old7172code bytes; new source has not received full readability review. No final editorial/completion claim.

Fresh checkpoint [map](../maps/round-002-disassembly.json), [generated source](../generated/round-002-disassembly/game.asm), [verification](round-002-disassembly-verification.json): ok=true,byte_identical=true. State/current/checkpoint SHA3e553190a121ec9845f3cc704288b2d4cb5a977adbf9ec330f64f2e89e71414e; ROM unchanged583d207b3c0c51dbabb5f5243c80d873f9de599a7a1632d9f1fd8c17042e1968. Internal map and stock portable export validate. Historicalbaseline/source/checkpoints/commentary/archive-options preserved.

Toolkit: existing NES-001 one confirmed documentation/API usability bug; zero suspected bugs/missingfeatures,no blocker,no new issues. [Persistent report](toolkit-issues.md). The local proposal-script correction is not a toolkit defect.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 1167 | 156 | 6869 |
| PRG 07 | 75 | 0 | 8117 |
| PRG 08 | 2020 | 38 | 6134 |
| PRG 09 | 340 | 2858 | 4994 |
| PRG 10 | 533 | 290 | 7369 |
| PRG 11 | 1083 | 576 | 6533 |
| PRG 12 | 6805 | 404 | 983 |
| PRG 13 | 4988 | 2439 | 765 |
| PRG 14 | 3963 | 1688 | 2541 |
| PRG 15 | 4397 | 52 | 3743 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |


## Round 002 commentary active

Previous commentary preserved in analysis/round-002/commentary-prior/ in full before fresh changed-map preparation. Fresh baseline verification byte_identical=true. Frontier: physical/view-aware carryover, then full current classified source naming/comments and dependency corrections. No handoff/readability completion yet; classification unchanged81.67%.


## Round 002 commentary complete — classified-source scope

All25,371codebytes /11,593instructions,57,669data/header/vectorbytes and131,072CHRbytes readable at supported mechanical level;413functional/dataunits and11,760scaffoldreviews. Prior commentary preserved in analysis/round-002/commentary-prior/;3,534priorinstructions carried,8,059newinstructions explained,3,515exactscaffoldentries retain historical credit. Source/dependency/table/axis/PPU-format consistency corrections applied; no current-source gaps remain. Source SHA1698b19367c7051e93d14b638249bb4a8c66be46e6758601badd351e695f84fb; fresh verify byte_identical=true; reading-after refreshed. Current/state/frozen baseline SHA3e553190a121ec9845f3cc704288b2d4cb5a977adbf9ec330f64f2e89e71414e unchanged;ROMunchanged. Classification81.67%,48,048unknownbytes remains separate. Final editorial audit pending, no audit run.

Compact handoff analysis/handoffs/round-002-commentary.md; summary analysis/round-002-commentary-summary.json; verification analysis/round-002-commentary-verification.json. Concrete new direct-control references and residual text/audio/bank9 questions in commentary/redirect-questions.md; nextredirect. No toolkit changes/newissues, no archive/publication/deletion. ExistingNES-001confirmed documentation/APIbug, no blocker. Disk24GiBfree,scratch4KiB.

## Round002 redirect active — r002-source-contracts-20261212
Current checkpoint SHA3e553190a121ec9845f3cc704288b2d4cb5a977adbf9ec330f64f2e89e71414e remains214112classified/48048unknown; current-source readability accepted; final editorial reserved. Proposals only. Decisive primary target decodes show C79D/C7AF/C2AF/CF58 ordinary RAM-only code, correcting a prior traversal omission rather than requiring new natural selection. A429 direct branch writes A43B state; E4DE has explicit bank-changing loop. Active plan/frontier analysis/redirect/r002-source-contracts-20261212/plan.md and batch1 decodes/RPC. Continue connected downstream plus independent text/audio/bank9 avenues; no phase stop or terminal assessment. Prior completed research unchanged. Disk24GiBfree,scratch4KiB. No new toolkit issue.

Redirect batch2: corrected F965 pointer premise via decisive F925 coordinate consumer, saved text-directory decode and pools.py/JSON; future commentary must call these relative Y/X pairs. Split text/screen directories newly exposed, callback BB69 pushes BB6C return. Audio high-reader remap27bytes and inline handlers reviewed. Conditional task resume precondition separated from bank preservation; fixed mapper continuations use unknown lower slots. Active frontier plan.md; still productive redirect, no map/source edits or phase stop.

Redirect batch3: source-backed grammars now parse all147primary text directory entries and168substitution strings exactly: main9971..B92D plus fixed-bankFC71..FDxx strings, substitutions93EC..984B, zero missing/extra bytes; independent split-directory spacing and first-string origins agree. Seventeen screen streams tileBE08..BF87 exactly and expose23callback targets; followed all finite callback roots, yielding3492unknowncodebytes before overlap review. Audio encoded47count, directory ending8AA1,51eight-byte instruments ending8C39firsttrack;1086instruction connected graph with197newbytes plus27high-readerbytes. Artifacts text-streams.json,screen-streams.json,audio-pool.json,*-final-graph.json in active attempt. Conditional call/stackcontracts documented; source wording F965pointer superseded. Exact current complement still48048 because proposals only. Frontier: validate audio data pool/generic tails, continue direct camera callers and E4DE bank loops, package whole supported batch after other actionable avenues assessment. No phase stop; originalmap/source/toolkit unchanged.

Redirect batch4: full audio consumer-derived grammar now covers all8989bytes8C39..AF56 in6767records,zeroissues/gaps,following47trackheaders,21fourchannelpointerheaders,sequenceflags,parameter masks,25effectcommands andloop targets. Encoded47directory and51eight-byteinstrumentrecords independently bounded. Generic packed-tail subranges localized at exact AA-clear alternating runs, excluding counterexample bytes rather than declaringwholegap data. Camera callers/NMI HUDcontinuations andE4DE explicitpair12actorupdate→E510pair10renderer/fixedreturns decoded; map dynamicreturncontinuations useunknownlowerbanks. Preliminary coherentbatch27320newunknownbytes(5799code/21521data),zeroexisting/proposedconflicts,20728potentialresidual; currentmapstill48048unknown. Primaryaudio-streams.json,packed-tail-review.json,proposal-summary.json/code-proposals.json/data-proposals.json. Frontier: additionalconcreteabsoluteindexed datareferencebases exposed by source+newgraphs; bounded role/boundary review,especiallyfiniteactorlookups andrendererstructures before decidingphaseend. Currentinput/complementunchanged;noacceptedbytes/noexternalwrites/toolkitchanges.

Redirect batch5: concrete renderer source consumers establish primary256/alternate192splitframepointer slices,192layoutpointer slots,224animationpointer slots.438countedmetasprite records exactlytile8912..A71C;129referencedlayouts +252unreferencedpatternedcoordinatebytes spanA71C..B308. Validanimations exactlytileB308..B73E withnoinvalidframeindices. Initialbroad224animationparsefalsifiedonlyslots220..223whichrepeatB73Epaddingstart;counterexamplepreserved renderer-records-initial.json,correctedrenderer-records.json excludesonlythose4sentinelindices. Directorypaddingbytesremainnoncode independently. Bank10renderer codegraph adds61newbytes;8052bankreturncontract requires8250BNE knownnonzeroF8,notfalsefallthroughintotable. Frontier: finaldataaddition forrenderer andboundedremainingreferencedactortableprefixes; mixedcode/tablegaps splitatactualconsumer/tableextent ratherthanwholegap. Stillproposals-only,resumable,notterminal.

Redirect batch6: rendererfinitepools andboundedlookup-prefixreviewadded;proposal42902newbytes(5860code/37042data),5146potentialresidual,zerooverlapconflicts. Smallmixedactorgapsretaincodebeyondreviewedtableprefixes;noentiremixedgapdataassumption. Rendererpadding220..223counterexamplelocalized/preserved. AllcurrentabsoluteindexedreferencebasesnowcoveredexceptNPCpaletteBE35,onepotentialstale-bankBF06referenceand3byte9721lookup;checkingthoseprimarycontextsnext. Remainingresidualmostlycontrol/stackcontinuationsorsmallpackedtailcounterexamplebytes;exactcomplement/proposalcomplementpreservedseparately. Activephasecontinues;noacceptedmap/sourcechanges.

Redirect batch7: primarysourceconfirmedBF06isrealpair8/9reference;sceneindices1..7selectsevenoverlaypointers/patchstreams exactlyBF0E..BFCD (index0unusedconceptualbase,8returns). Elevenmessagepointers low/high8BB0/8BBBproduce9uniquealiases exactly8BC6..8C5F. New17roominitializerdirectory84D3/84E4hasall0..17selectorsfrom48roompropertybytesBB7A;all17handlers andconnectedcalls followedstatically. Source-backedtextdispatchfivehandlersandexplicit807Creturnfollowed;false807Efallthroughintopointertableexcludedunderboundedstreamcursorcontract,preservedearlier4bytecandidateconflictthenresolved. NewstatewriterreviewfindsonlyA43BfromA429,alreadyfollowed;noomittedotherimmediatehandlerpair. Combinedproposal45045(7591code/37454data),3003potentialresidual,zerooverlapconflicts;actualcurrentunknownstill48048. Remaining-data-ref-bases emptyafterfiniteboundreview. Frontier: fixedmaincallercontinuationsafterE00E/E4DE/titleandmenu,whereexactstackreturnsallowfixedslotdecodingwithoutinventinglowerbankpreservation;thenassessremainingorphancode/paddingambiguitybeforehandoff. No naturalreachabilityoracceptedclassificationclaims.

Redirect batch8: fixedmain/title/menu callercontinuations followed under explicitnormal-returnstackcontracts andfixedslot[null,null,14,15]aftermappereffects. Correctedoverbroadmapperbarrier:MMC3A000/A001/C000/C001/E000/E001writes do notselectPRG;8000/8001/indirectwritesremainbarriers. Actualknownbankedcallee identities suppliedbyimmediateSelectPrgPair6/10/12sites;conditionalnormalreturnonly,notblanketunknownbankpreservation. Menutextnormalreturns distinguishedfromsharedF8CAstackabort. Combined45508newbytes(8054code/37454data),2540potentialresidual,noconflicts. Newconcreteknown-statewriterchecksremainonlyA43B alreadycovered. Fixedmaincontinuationyieldsmateriallydiminishingnewgain(lastbankcontextcorrection6bytes);remainingfrontiersmostlypreviouslyproposedknowncode,explicitindirectdispatchcoveredbyfinitecatalogs,ororphanstate/packedtailrootambiguity. Finalfrontierreviewinprogress;notterminalexhaustionorclassificationacceptance.

Redirect batch9: endingremainingcatalogreviewcombinedexplicitB8type-dispatchpreconditionwithhandlermechanics(E60D/E71Bsaverestorecontract),notpointeralone. FollowedBBFD/BE7BandnewactualpersistentwriterBBB3throughallconnectedstateinstructions;145newbank11codebytes. Endingnewstatewriterrescanstable14targets;nofurtherproducedstates. SeparateendingBF0D..C000suffix243byteshas122/122AA-clearevenfieldsplusvariablepartners,boundedbylastcode/bankend;genericnoncode,notanimationorfillclaim. Audio170/renderer194tailsalignmentfixedfromfullpairorigins(100%oddfields),newinlineE574pointerincluded. Combined46093newbytes(8199code/37894data),1955potentialresidual,zerooverlapconflicts;currentunknownstill48048. Frontier: inverse-checkthealreadyestablished112-entryactorcatalogagainstremainingconcretecodefragments;onlymatchingentriesgetboundedstaticcontractreview,noarbitraryactor/gameplaysweep. Readybatchnotterminal,noacceptanceclaim.

Redirect batch10: inverseactorcataloglookupmatched40aliases/26distinctremainingentrytargets,notruntimeactorenumeration. Combined112-entrytypeddispatchercontract(Xvalid20slots,ActorTypepropertyindex),coherentactorRAM/helpersemantics,andindependentdirectoryextentjustifyStaticentrieswithoutrequiringnaturalselection. ThirteensameRTSnull-handleraliasesareactualdispatchtargets,notanunreferencedreturnopcode. Followednew7persistentstates,then2furtherproducedstates;rootsfileactiveandnextrescanmustfinishclosure. Combined47267newbytes(9373code/37894data),781potentialresidual,zerooverlapconflicts;actualcurrentstill48048unknown. NewB518lookupconsumerboundsX1..0,twoYpositions50/80;remaining6tailbytesuncertain. Frontier: nextactorstateiteration8F7A/AB1F,twovariant93DF/93E1handlerfieldconsumerpointing936F,andboundedfixedresume/staticutilitycontractswhereentrysemanticsareindependentofactualcallers. Noexhaustivegameplay/orphansearch;noacceptedmap/sourcechanges.

Redirect batch11: completednewactorwriterclosureandtwo-variant93DF/93E1handlerconsumer(static935D/936F). AdditionalactualcontrolsuccessorsC459afterSTA0600,Y;C068afterJSRC1AB;E2C5/E48B/E491afterdocumentedstage/gameoverreturns;E887afterE88C,allfixedslotsresolvedwithoutfabricatedlowerbanks. StaticutilitycontractsforF206angularupdate,F541directionalvelocityconstruction,FEF9/FF01taskrecordtermination,C1CC/C1D6PPUcontrolupdatesusecoherentknownfield/helpermechanicsandindependentboundaries,notlegaldecodingalone;naturallycallingtheseentriesunresolved. 88B7isactualcontinuationof82A4even/normalreturn,noorphancallerprerequisitenecessary. Combined47728=9834code+37894data,320potentialresidual,noconflicts,currentunknown48048unchanged. Frontier: finalboundedgenericnoninstruction/patternedtailreviewandexactresidualdispositions;remainingloneB8D3RTS(type0excludeddispatch)mustnotbeclassifiedjustforreturnopcode. Readyleadhandoffforthiscombinedbatchafterpreservation/hashchecks;notterminalincompleteassessment.

## Round 002 redirect complete — ready combined proposal

Finaluniqueproposal48047previouslyunknownbytes=9812Code+38235Data,zeroexisting/proposedroleorCodeinstructionboundaryconflicts. Actualclassification214112/262160and48048unknownunchanged. Provisionalone-byteresidual0178E3/B8D3(value60)excludedasmateriallyambiguousunusedreturnstub/data;nonterminalreadyhandoff,noexhaustionorcompletionclaim. FinalDatareviewcoversclearpacked/noninstructiontailswithoutrequiringunknownsemantics. 22-byte83ABcopiedRAMtemplate representedasData becauseitsmapperchangeevictsnativeROMalias. Newactor/endingstatewritercoverageclosed;noexposedproducedtargetuncovered. CurrentabsoluteROMdatareferencebasesalladdressed.

Allinput/map/state/frozen/sourcehashesmatchacceptedinput;Codeproposalsneitherpartiallyoverlapexistinginstructionsnordisagreewiththeirboundaries. Immutableoldr001recordsretained. Durableexactactualcomplement140ranges/48048byteswith255dispositionsegments:analysis/redirect/r002-source-contracts-20261212/unknown-ledger.json. Maincontracts/proposals/parsers/rejectioncounterexamples/validationandcontinuationassessmentinthesameattempt. Compacthandoffanalysis/handoffs/round-002-redirect.md;leadsstablehistoriesupdatedreadyforcombinedindependentreview. Noacceptedbytes,thisphasemadezeroROM/map/source/toolkitchangesandnonewexecutionclaims. Finaleditorialauditreserved. Noarchive/publication/deletion. ExistingNES-001oneconfirmeddocumentation/APIbug,noblocker;nonewissues. Disk24GiBfree,scratch4KiB.


## Round 003 disassembly active

Input current/state SHA3e553190a121ec9845f3cc704288b2d4cb5a977adbf9ec330f64f2e89e71414e;214112 classified/48048 unknown. Baseline and prior commentary already verified; unchanged. Primary text/screen/audio/renderer/overlay parsers inspected, with finite origins/endpoints separated from natural selector use. Reviewing their actual consumers, conditional text stack unwind versus normal return, nullable fixed-code bank contexts, utilities and local generic tails before annotations. Active frontier: round-003/frontier.json. Proposal48047 bytes is unaccepted; lone0178E3 stays unresolved pending independent evidence.

Round003 primary review complete: independent5606 decoder views/139 groups;9812Code+38235Data conflict-free union. Primary consumers/stack/bank/utility and bounded generic patterns reviewed (round-003/review.md). Local correction: linear text parser scans beyond F7, but actual supported prefixes max250bytes; all callback operands covered by other roots. B8FE/00F90E accepted only as unselected FE terminator Data. All original evidence retained. Independent structured validation round-003/structure-validation.json; next annotation then fresh checkpoint.

Round003 annotation complete:9812Code+38235Data accepted with Static provenance;11620existing regions retained verbatim. map.validate succeeded; state/current saved/exported. SHA6bd822496e2027caeb977f527553ba63893baddb6d8728dd085e95014baa0d37. Exact expected complement0178E3 length1; fresh checkpoint now pending.


## Round 003 disassembly complete — ROM incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Exact internal unique physical union; percentage unrounded=99.999618553555%. Rounded100.00% is not completion: physical0178E3..0178E4, PRG11 CPU B8D3 byte60 remains unknown (excluded type0 return-stub/data ambiguity). Added48047 unique bytes,9812Code+38235Data, all Static. All 11620 original regions preserved verbatim; input/toolkit/prior commentary/source and historical checkpoints untouched. [Exact summary](round-003/summary-final.json), [unknown complement](round-003/unknown-complement.json), [primary independent review](round-003/review.md).

Independent configured release decode5606 views/139 bounded groups, exact bank/CPU/physical identities and instruction/role boundaries passed.137 data objects reviewed through actual text/screen/audio/renderer/actor/ending consumers, finite origins/endpoints, stack/mapper contracts and localized numeric/packed pattern checks; [structure validation](round-003/structure-validation.json). Corrected original text parser proof locally: ten linear records exceed256 after F7 transfer; actual executable prefixes stop F7/FE/FF with max250 bytes and cover every callback operand. Sole unselected B8FE/00F90E FE byte receives generic terminator Data, preserving original parse history. F965 is camera-relative Y/X; commentary must correct old pointer wording. RAM83AB22-byte copied template stored Data; renderer indices220..223 are padding targets, outside animation schema. Static utilities supported by coherent actor/PPU/task helper contracts, not pointers or legal decoding alone.

Five ready leads verified with corrections: R1-ACTOR-TRANSITION,R1-DATA-BANKS,R1-TITLE-RECORDS,R1-ENDING-CONNECTED,R2-RESIDUAL-CONTRACTS. No new observation/natural reachability claim. Broad initialized gameplay, later mechanics,boss and terminal ending scenarios reviewed/reused; no unchanged replay. All concrete proposal continuations have bounded supported outcomes; no useful new ordinary gameplay experiment identifies the one-byte role. Remaining inference goes to commentary/redirect after updated readable source; this pass does not assert terminal exhaustion. Current commentary/source intentionally preserved and stale for9812 new code bytes; full current-source readability and final editorial audit remain separate pending gates.

Fresh [checkpoint map](../maps/round-003-disassembly.json), [generated assembly](../generated/round-003-disassembly/game.asm), [verification](round-003-disassembly-verification.json): ok=true,byte_identical=true. Internal map validation passed. State/current/checkpoint SHA6bd822496e2027caeb977f527553ba63893baddb6d8728dd085e95014baa0d37; ROM unchanged583d207b3c0c51dbabb5f5243c80d873f9de599a7a1632d9f1fd8c17042e1968.

Toolkit: no new issues; existing NES-001 one confirmed documentation/API usability bug,zero suspected/missing features,no blocker. [Persistent report](toolkit-issues.md). Local missing cpu field in first rejected annotation request was corrected before mutation; not a toolkit defect. No toolkit edits,archive,publication or deletion. Disk24GiB free;scratch4KiB.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 4411 | 3781 | 0 |
| PRG 07 | 1189 | 7003 | 0 |
| PRG 08 | 2239 | 5953 | 0 |
| PRG 09 | 340 | 7852 | 0 |
| PRG 10 | 594 | 7598 | 0 |
| PRG 11 | 1228 | 6963 | 1 |
| PRG 12 | 7520 | 672 | 0 |
| PRG 13 | 5580 | 2612 | 0 |
| PRG 14 | 5809 | 2383 | 0 |
| PRG 15 | 6273 | 1919 | 0 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

## Round 003 commentary active

Entire previous commentary preserved at round-003/commentary-prior/ before supported fresh preparation; byte_identical=true. Exact carry parsed11593 prior instructions and4647 new instructions. Active source readability scope includes9812 new Code+38235 new Data and affected older dependencies. Frontier:round-003/commentary-frontier.json. Final editorial audit reserved; no current readability completion claim.

Round003 commentary mechanical draft:244new code units cover4647new instructions;139data objects have source-local format/uncertainty prose. Physical instruction carry applied to fresh baseline. Pending changed dependency correction, old concrete gaps, data column refinement, full review anchors and freshverify/read. No handoff/audit.

Round003 commentary: first complete mechanical draft byte_identical=true. Corrected equal-valued constant/RAM naming collisions, actor type versus animation/frame/tick field prose, F965 relativeY/X and stale older gap claims. Allnew code/data covered in source draft; final consistency/reviewanchors/finalverify/read pending. No audit.

Round003 current-source inventory assessed:16240instructions/35183Codebytes,244newcodeunits+139newdataobjects,796totalmeaningfulunits. Full16412-row scaffold reviewed with source anchors;zero pending source rows,one explained Unknown. Corrected actual22-byte RAM helper encoding from primary text-template evidence and explicit selected-bank call aliases. Finalverify/read and handoff remain; no final audit.

## Round003 commentary complete — ROM incomplete

Current-source readability complete for all16240instructions/35183Codebytes and Data/CHR.244new codeunits/139new dataobjects;796totalunits,16412reviewedscaffoldrows,zero pending/sourcegaps.11593prior instructions carried by physical identity and reverified; entire prior commentary preserved. Old concrete dependency and actor/RAM alias defects corrected. Fresh verify ok=true,byte_identical=true; reading-after refreshed. SourceSHAce98af93c76d82496bbdb622fc10cceba38e7347707fa99dd7e53c2389b77ec3; symbolsSHA37fb2396d470d2eff79ea9bb9a4285df05b25d3954f97bb5641900b10097f6ef. [Handoff](handoffs/round-003-commentary.md), [assessment](round-003/commentary-readability-assessment.md), [summary](round-003-commentary-summary.json), [verify](round-003-commentary-verification.json).

ROM remains262159/262160classified,oneUnknown0178E3/B8D3bank11. Rounded100.00% is incomplete. Current/state/baseline/checkpoint SHA6bd822496e2027caeb977f527553ba63893baddb6d8728dd085e95014baa0d37; input/binary unchanged. Next redirectR3-B8D3-ROLE with evidence-policy premise review; no terminal exhaustion claim. Finaleditorial audit reserved/notrun. Toolkit1existingconfirmedNES-001,0suspected/missingfeatures,no blocker/no newissues. All artifacts local; no map/toolkit/archive-options modifications,publication/archive/deletion.

Round003 same-phase coordinator correction: the remaining F94A entry label and its caller now use InitializeTextCursorOffsets_Read_F94A consistently. Source line count and review anchors unchanged. Fresh final verify byte_identical=true; reading copy refreshed. Source SHAec3f955a0d107069719e6999ad3bc29d4146299e9a2b6a4394e56116fcea322f; symbols unchanged37fb2396d470d2eff79ea9bb9a4285df05b25d3954f97bb5641900b10097f6ef. No final audit.

## Round003 redirect complete — proposal only

Attempt analysis/redirect/r003-null-contract-20261212. Input/current map SHA6bd822496e2027caeb977f527553ba63893baddb6d8728dd085e95014baa0d37; exact physical complement independently recomputed [96483,96484),1Unknown. Reopened R3-B8D3-ROLE under newly combined typed-directory, synthetic-RTS ABI, absent-actor no-op, accepted type4 return-stub and independent one-byte endpoints. Strongest inert-placeholder alternative retained in contract-review.md. Proposed1Codebyte, accepted0; no ROM/map/source/toolkit mutation. Independent disassembly next; no terminal exhaustion claim. Current-source stale StartTask unknown-byte sentence reported for commentary repair. No unchanged gameplay replay. Disk24GiBfree; no scratch output created. NES-001 remains existing confirmed usability/documentation issue, no new toolkit issues.


## Round004 disassembly — structural classification complete; final gates pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Added exactly1Static Code byte [96483,96484), CPU B8D3, PRG11 context[10,11,14,15], EndingNullHandler. No observed or natural-use claim. Independent primary procedure-directory/stack/no-op/same-directory return-stub/boundary constraints jointly support the role; strongest inert-placeholder competitor reviewed in [review](round-004/review.md). Earlier exclusion evidence applies to natural dispatcher lookup, not static procedure role. Exact configured decode and physical bounds checked in [primary validation](round-004/primary-validation.json). All original annotations preserved verbatim. Exact complement empty; [unique counts/per-bank/identities](round-004/summary-final.json). Broad initialized later gameplay/boss/terminal scenarios reused; no unchanged replay.

Fresh checkpoint maps/round-004-disassembly.json; generated/round-004-disassembly/game.asm; [verification](round-004-disassembly-verification.json) ok=true,byte_identical=true. State/current/checkpoint SHA612ae4563efa4453a025c14a319a1a1680b39e4ee8d6a316dce7681706ea3b4c. Input, configured binary, prior source/baseline and archive-options unchanged. No final completion claim: current-source commentary must incorporate the new byte and correct old type0/StartTask prose, then final editorial audit and verification.

Toolkit: existing NES-001 one confirmed documentation/API usabilitybug,zero suspected/missingfeatures,no blocker,no newissues; [report](toolkit-issues.md). Disk24GiBfree,scratch absent. No toolkit edits,publication,archive or deletion.

| Space/bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 0 |
| PRG 06 | 4411 | 3781 | 0 |
| PRG 07 | 1189 | 7003 | 0 |
| PRG 08 | 2239 | 5953 | 0 |
| PRG 09 | 340 | 7852 | 0 |
| PRG 10 | 594 | 7598 | 0 |
| PRG 11 | 1229 | 6963 | 0 |
| PRG 12 | 7520 | 672 | 0 |
| PRG 13 | 5580 | 2612 | 0 |
| PRG 14 | 5809 | 2383 | 0 |
| PRG 15 | 6273 | 1919 | 0 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

## Round004 commentary — final editorial acceptance passed

Full prior tree preserved at round-004/commentary-prior; current baseline/state/map SHA612ae4563efa4453a025c14a319a1a1680b39e4ee8d6a316dce7681706ea3b4c. Integrated static EndingNullHandler with ABI/no-natural-use explanation; corrected typed-no-op/task prose. Final audit resolved spanning-unit inventory references and one off-by-two metasprite unit extent. Full16412-row review,16241instructions/35184Codebytes,allData/CHR; no pending current-source ranges. Supported audit and fresh rebuild passed byte_identical=true; reading copy refreshed. See handoffs/round-004-commentary.md and round-004/commentary-summary.json. Separate coordinator redirect/currenthash validation remain; no archive execution. Existing NES-001 only,no newissues.

## Round004 redirect — final triage complete

Current source/questions/uncertainties and corrected structural contracts rechecked against decisive evidence. Exact independent map union262160/262160,0Unknown; source/audit identities current. No new structural contradiction, editorial gap or ready lead; valid earlier review credit retained. Research records at redirect/r004-final-triage-20261213 and handoffs/round-004-redirect.md. No map/source/toolkit/runtime/archive change. Coordinator final completion audit and archive-options refresh remain. Existing NES-001 only; no new issue/blocker.

## Terminal coordinator acceptance — whole-ROM complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Final redirect accepted after decisive-contract triage. Independent configured-binary map/store validation and fresh current-source rebuild passed; current final editorial audit, source hashes and refreshed reading copy accepted. Exact complement empty. Checkpoint maps/round-004-disassembly.json SHA612ae4563efa4453a025c14a319a1a1680b39e4ee8d6a316dce7681706ea3b4c. See handoffs/final-handoff.md, handoffs/coordinator-acceptance.md and coordinator-final-verification.json. Final archive-options and Markdown inventory prepared; no archive/cleanup performed. Structural completion does not assert natural completion, full semantics or hardware compatibility.
