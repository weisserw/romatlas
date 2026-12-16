# Round1 redirect structural review: proposals only

Input unchanged pass-001 map/state SHA25670f713ae623e7393f77a607b0224747050f5a3ad4802565ed56af0f2b615e18f;224919classified/37241unknown. Exact ranges/views/provenance: code-proposals.json/data-proposals.json. Counts: batch-summary.json; conflicts.json empty. No map annotations, toolkit, ROM or source edits.

## Code graphs

Inspect dispatch-probe.json/more-tables.json, handlers-*.json and closure-nodes.json. Pointers only supplied investigative roots. Field accesses, state changes, branch joins, shared helpers and stack/return contracts independently support roles. Final instructions have official opcodes and consistent nonoverlapping boundaries. Natural selection remains separate.

A2/A3 consumers mask7 and read8words8D0B/9158; firsthandlers8D1B/9168 independently bound arrays. Y=0/record0500 supplied. Initializers install1/2 or81/82,timer4,coordinatesA2/A3. Timed handlers move2pixels, testgrid/collisions, retirestate/updatequeues. Editor8B6B4states and88D4six normalized cases operate0504effect/0600grid, latter with syntheticreturn88B2. Motion/sprite consumers mask invertedcommands into4/16slots; handlers consume streams, mutate offsets/frame pointers and yield/finish through shared interpreters. Tableends83DD/9832 agree independently.

Authored menu/editor arrays use firstfollowinghandler endpoints even when mask permits more bits:8065..806B3words,874B..874F2,849A..84A24,8677..867D3,980F..98174. No intended-selector claim beyond authored arrays. DispatchBankedObjectKind supplies0380+8*slot0..7 in4E/4F; DispatchMenuObjectKind supplies0480+16*slot. Indirectstores targetRAM; handlers retain pointerhigh, separate4C/4D holds source. Kind97F82words->97FC; subkind98BC2->98C0; composite95D94->95E1. PackEditorGrid supplies04A0; reviewed editorqueue spans supply0300.

ActorF5DF4actions->F6E04directions->F70E/F96D16cellhandlers (AND0F), endsF72E/F98D match firsthandlers. All unique handlers/grid continuations inspected. Four-way99BF/FD14 transforms feed six-case99DB/9A6B/9AFB/9B81 andFD30/FDE2/FE96/FF3E tables: subtract6,doubledindex; sixword ends equal firsthandlers. Parallel grid mutation/object/return contracts support roles. OAM4mode arrays use established buffers/cursors. F2EF..F2FF8words contains5uniqueIRQhandlers+3defaultF2FF entries; mode4 preservesPRG. Game8614two words->8618; secondhandler868Atwo->868E has coherent soundtest behavior.

closure.py stops mapper-capable/unknown indirectwrites, unresolved indirectcontrol, BRK/KIL/RTI and unproved returns. Generic return proof rejects PHA/PLA/TXS except inspected abortpairs90B9/90BA,9129/912A,9138/9139: discard exactlyone helperreturn then tailtransfer; these branches do not return to originalcontinuation, ordinary returning paths preservePRG. Initial overbroad3866byte result corrected before proposals; conservative-*/pre-ram-extension-* retain history. RAM exceptions have explicit producer contracts above, not unrestricted pointer assumptions. Fixed game precondition[0,2,14,15],cinema[8,9,14,15]; earlier bank15 alias removed (pre-context-correction-*). Fetches stop before unknownbankchange; datareferences are not fetches.

## Manual contracts

manual-reset.json exact194bytesE8F9..E9BB: resetvector->E000 JMP E8F9. Fixedbank15 invariant under mapperwrites. PPUwaits,RAMclear,APU/MMC3init,taskstacks,finalJMP E009 coherent. Other entrybanks unknown; explicitly maps8000bank1/A000bank2 beforeJSR8012(EditorEntry_InitializePackedEditorGrid), boundedRAMinitializer/noPRGchange, then8000bank0. Fixed helper/task-install contracts in source. E000JMP3bytes separateCode; DMC firstbyte overlap does not override opcode.

manual-chordtail.json15bytes2540..2555: aftercinema5, B4=100/mode13/JMP E133. TrackSelectHoldChord first discards itscallerreturn; cinema helper saves/restores bothbankshadows, tailbank0 preserved. Natural unlock result corroborates transition. TailStatic, executed duringuntraced interval.

manual-completiontail.json9CA4..9D3A: completes maskstore/scan, finalworld9 selects mode12 withPLA/PLA discarding onecallreturn. TXA/PHA saves completionindex acrosscinema,PLA restores. Index>=20 selects IRQmode4,cinema7,cooperativecommitloop. Cinema restoresPRG; cooperativeyield restores taskbanks/stack. Actual sequencedclear reaches cinema27 then7. Masks9D3A..9D42=01,02,04,08,10,20,40,80, consumed bycompletionwriter and nextcode boundsend. Named sourceunits/decodes are immutable primary evidence.

## Data roles/bounds

TriggerAudioDMC reads4registers bank10CPU87FF(physical1480F). Next independently consumed StartAudioCommand table8873 bounds29records. dmc-records.json retains spans. Address=C000|(byte<<6),length=(byte<<4)+1 verified local vendor/jgenesis/backend/nes-core/src/apu/dmc.rs:135,139. Records0..28 coverC000..DFFF. MMC3mode0 fixesC000 penultimate14/E000last15 (mapper mmc3.rs:51..63); sourceModeShadow bit6clear/effectivecontexts corroborate[*,*,14,15]. Packedbitstreams/AA agree. Unknown8079+existing113=8192. Samples3..5 includeE000firstbyte too: keepresetCode. Claim staticstorage, not natural selection/every original samplesplit.

Cinema25words9067..9099; ReadCinemaTextRow independently starts low/high arrays9099/909D. Apparent26th8343 was row-byte coincidence, excluded (initial artifact retained). Fourlow/fourhigh bytes9099..90A1. Restbank8physical110B1..12010 genericData: palettevalues,pointers,object/frame/CHR/PPU/timedstreams;128bytesamples/12refs in tail-data-review.json, no invented whole-tail schema.

Audio147F6..15FE6 followsRTS87E5. Consumers87E7periods,87FFDMC,8873commands,8962banks,89D9/8AD9envelopes,9688duration,96EAregisters anchor reads.128bytesamples show boundedvalues,pointers,envelopes/authoredstreams; no accepted/candidate fetchconflict. Split29DMC specifically; remainder genericData, no fullsong/schema extent. Existing42FF unchanged.

Cellcomposites4C2..584: DrawGridCellComposite sixpointers84B2..84BE to84BE/84D7/84F0/8511/8532/8553, counts6,6,8,8,8,8 then4bytes/sprite. Everyendpoint equalsnexttarget,last8574 nextindependentcode. Arithmetic cell-composite-records.json. Cellanimation285..2FA genericData:8275period/pointer consumer, internalframepointers/repeatedspritepatterns,nextcode82EA. Do not claim8fullrecords frommask: zero-periodterminal shorter.

Menu genericDataCBC3..CD73,CECA..CF9E,DCB7..DF71: repeatedrelativeY/tile/attribute/X,duration/pointers,countedcomposites/commandstreams. Source AdvanceMenuCompositeAnimation/AnimateRoundSelectionCursor/DrawCountedMenuComposite/DecodeMenuSpriteStream are inspectedconsumers. Immediate-loaded pointerorigins matter even withnodirectref. menu-tail-data-review.json every64bytesamples/availablerefs. Boundaries againstprecedingroutines/followingcodeorFF inspected. Fullsubsegmentation/spritenames unresolved.

## Independent disassembly recipe / deferred barriers

Load unchanged analysis/state.json andcheck checkpoint hash. Inspect tableconsumers/handlers, then decode each proposedCode at exactphysical/CPU/context andcompare bytes/length; check control/stack/tablebarriers. Observed requires matching actual per-scenario root; runtime-entry-evidence.json preserves origins. AllotherCodeStatic. GenericData requires reviewedpatterns/neighbors/refs/noopcodeconflict; specificarrays additionally endpoints/counts. Only disassembly annotates/validates/saves/exports/checkpoints; split/reject independently, then fullcurrent-source commentary.

Ordinary productivebatch, not terminalexhaustion. residual-ledger.json gives exactremainingsegments andlocalbarriers. Remainingmixedcode/data, state-dependentRAMpointers, mapper-return effects/cooperativeentry contracts are not generalized from successful routines. Parenthelper maywritebank or use nonlocalstack; missing post-callbank/stack effect must be established before continuation. Some small table-like fragments still abut plausiblecode without independent split/consumer endpoint; absenceofexecution alone cannot makedata. Most remaining major cutscene/audio/sample/patterned avenues were resolved; repeating gameplaywaits or pointer enumeration would not answer these specificlocalcontract questions. No assertiondead/unreachable or permanentexhaustion.
