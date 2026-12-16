# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Baseline established at `maps/baseline.json`, `generated/baseline`, `analysis/baseline-verification.json`; byte-identical rebuild verified. ROM identified visually as Dr. Chaos (FCI/Pony Canyon, 1988), UxROM mapper 2, 131088 physical bytes. No prior classifications or leads. Startup traced through frame 183; static reset/NMI and inline-parameter/dispatch helper investigation underway. Local file RPC bridge (`analysis/rpc_bridge.py`, `analysis/rpc.py`) owns persistent server; record every request/result in `analysis/round01-rpc.jsonl`. No toolkit modifications.

Active frontier: title splash waits in fixed-bank $C359-$C35D; initial Start presses before splash completion are ignored. Need progress past splash and New Game menu, then explore corridor/room/warp mechanics. Bank 5 contains title/menu/transition paths; bank 6 room routines; fixed-bank $C860 is main corridor loop. $C440 consumes two inline parameter bytes; $C53A consumes variable indexed inline jump tables; respect data barriers. $C566 selects 16 KiB PRG bank (effective 8 KiB indices twice selector and twice selector+1), verified by code and startup contexts. Snapshot/route/checkpoint and final classifications pending; do not treat baseline as classified.

Round 1 milestone: natural New Game corridor reached at frames 601–606. Natural left movement initially stopped at house-entry step; jump+left overcame it. At frame 1319 aligned with ground-floor door, then up 12 frames entered first-person room; by frame 1396 effective banks [12,13,14,15], room image and menu confirmed (`analysis/round01-room9.ppm.png`). Routes are exact scripts `analysis/round01-run01.py` through `round01-run09.py`; each run imports its predecessor's durable snapshot, reasserts buttons, and exports a unique snapshot. Trace-disabled segments explicitly marked in scripts; only accepted traced opcode contexts support Observed annotations. Per-run roots/summary JSON and full RPC ledger retained. No RAM shortcuts used yet. Static fixed-bank graph and coherent tile sheets are now under classification with independent inline-data barriers; `analysis/round01-code-review.json` will retain boundaries/provenance. Warp/later areas/boss/ending still open; next investigate room exit/warp initialization contract and exercise representative artificial progression states.

Round 1 first artificial warp milestone: selector 3 confirmed in a distinct green cavern/water layout (`round01-warp3-initialized.ppm.png`, frame 1548). Simple room-command RAM edits ($55=3,$62=1,$06C7=4) alone remained inside room command handling; recorded failed attempt run10, do not repeat unchanged. Successful supported room-return continuation: restore clean room, release inputs, finish one operation; patch $55=3,$62=1, player $0401..$0406=[B0,00,30,00,00,00], synthetic RTS stack $01FE..$01FF=[6A,C8]; set PC=$CCC0, SP=$FD. This executes the ordinary post-room initialization branch, returns to main loop $C86B; initialized warp graphics, collision and enemies confirmed. Artificial fetch evidence proves structural code in this scenario only. Snapshot and exact recipe `analysis/round01-run11.py`. Natural warp entry still unverified.

First classification batch saved/validated: 8481 instruction starts (5120 directly observed starts at that checkpoint, remainder supported fixed-bank static closure), known inline parameter blocks, header/vectors, bank identity bytes, uniform tails and independently inspected tile data. Further data batch inspects level data through CF1E/CF6E consumers and complete per-256-byte physical summaries. Final counts pending subsequent scenarios and checkpoint.

Round 1 broad progression update: warp selectors 0, 3, 6 and 10 visited through supported artificial initialization (run11/run14), with directional movement, jump/attack and distinct enemy/layout evidence. Natural corridor, room menu/hand and interaction mechanisms visited separately. Successful far-position redraw uses $CE77 (disables rendering and rebuilds caches/columns) with synthetic RTS to main loop; earlier partial $CE0E entry omitted the PPU disable contract and yielded corrupted output (run12), superseded by run13. A stage-3 boss entry was then triggered by artificial positioning at X=$0AFF followed by right; bank4 $9248 requires moving at exactly $0B00. Scrolling transition sets arena flag $63=1 and locks camera to $0B00; blue worm boss visibly active in `round01-boss3-active.ppm.png` (run15a/run16). Long run15 was externally terminated with exit143 mid-wait; smaller resumable repeat run15a completed. No evidence identifies this as a toolkit bug.

Final selector10 entry at ground-level X=$0AFF was obstructed (run15b); supported arena setup plus full redraw succeeded (run17): $63=1, camera/bounds=$0B00, X=$0B20,Y=$00B0, all ten laser-piece/completion bytes and assembled-laser flag set. Orange final boss and laser inventory displayed (`round01-final-boss-attempt.ppm.png`); actual accepted fetches after artificial edits remain scenario-specific. Ending experiment now tests understood laser phase and one-hit boss counters; outcome pending. Do not claim natural late-game reachability, normal boss victory or ending from these patches.

Classification includes second banked static batch: direct branches and called entries from observed switch-bank roots, only independently inspected bank-preserving helper returns continued. Unresolved calls stop local propagation; indexed dispatch tables remain barriers. `analysis/round01-banked-static-review.json` records 621 additional instructions / 1354 bytes, 140 deferred diagnostics. At this checkpoint internal map classifies 97355 bytes; final observed aggregation, uniform-data slices and byte-identical checkpoint remain pending.

## Round 1 — disassembly complete, ROM incomplete

ROM classification: 75.83% (99399 / 131088 bytes classified; 31689 bytes unknown).

Final checkpoint: `maps/round01-final.json`, `generated/round01-final/game.asm`, `analysis/round01-final-verification.json`; internal store `analysis/state.json`; current portable map `maps/current.json`. Baseline and intermediate pass-001 checkpoints preserved. Validation and whole-file reassembly report byte-identical=true; input SHA-256 still matches workspace identity.

| Physical region / effective 8 KiB bank | Code bytes | Data/image bytes | Unknown bytes |
| --- | ---: | ---: | ---: |
| header | 0 | 16 | 0 |
| PRG8K-00 | 0 | 8192 | 0 |
| PRG8K-01 | 0 | 8192 | 0 |
| PRG8K-02 | 0 | 8192 | 0 |
| PRG8K-03 | 0 | 8192 | 0 |
| PRG8K-04 | 0 | 8192 | 0 |
| PRG8K-05 | 0 | 8192 | 0 |
| PRG8K-06 | 0 | 8192 | 0 |
| PRG8K-07 | 0 | 8192 | 0 |
| PRG8K-08 | 1947 | 0 | 6245 |
| PRG8K-09 | 0 | 1849 | 6343 |
| PRG8K-10 | 469 | 578 | 7145 |
| PRG8K-11 | 800 | 4699 | 2693 |
| PRG8K-12 | 2474 | 115 | 5603 |
| PRG8K-13 | 0 | 6064 | 2128 |
| PRG8K-14 | 7814 | 34 | 344 |
| PRG8K-15 | 6771 | 233 | 1188 |

All 664 current annotations have structural evidence; code has explicit validated CPU execution views. Classification, execution and editorial coverage are distinct. Saved scenarios collectively fetched 7153 unique physical ROM instruction starts / 14071 unique instruction bytes (10.73% of entire image). Natural-only scenario files provide 5453 unique fetched starts; artificial scenarios may overlap and do not prove natural reachability. Trace-detail drops are deliberate bounded-buffer behavior; captured aggregate summaries report no aggregate drops. RAM execution is excluded from ROM coverage/origin claims.

Ending attempt run18 exercised final-boss combat/projectiles with laser phase and one-hit counter patches, but counters remained one, completion flag $075D remained zero and no ending was observed. This is an attempted shortcut, not a defeat. Natural pause/password screen was confirmed in run19 from the preserved unedited corridor snapshot (Start, release, A); `round01-password.ppm.png`.

Pass stopping frontier: substantial startup/menu/corridor/room/representative warp/boss code and static closures are recorded. Further switch-bank continuation requires callee preservation/inline-dispatch contracts; largest mixed gaps need consumer/record-boundary research, not repetitive play. Indexed dispatch targets and current region-specific unknown complement are concrete redirect leads. Ending needs accepted collision/death-transition contract rather than more unchanged projectile input. This is a nonterminal phase handoff, not exhaustive gameplay/method exhaustion. Current-source commentary and all-byte/editorial completion remain outstanding.

Toolkit findings: no toolkit issues found. See `analysis/toolkit-issues.md`. External process termination was preserved as operational interruption; no toolkit diagnosis is asserted.

## Round 1 — commentary active

Prepared commentary with documented commentary.py prepare; preparation verification byte-identical=true. Frozen baseline is maps/round01-final.json (99399 classified bytes, 31689 unknown); no classification changes. Full 789-entry source inventory is pending readability review, including all 20275 code bytes and 79124 data/image bytes. Active frontier: commentary/source/game.asm physical 0..131088; no prior review credit. Exact remaining ranges will be tracked in commentary/progress.md and review.json. No handoff or redirect authorization follows preparation.

Commentary milestone: all 79124 classified data/image bytes now carry source-local explanations; 31689 unknown bytes carry honest boundary/uncertainty notes without changed classification. Added 45 functional fixed-bank routine names and consistent hardware/established RAM symbols; coherent batch freshly verified byte-identical and reading-after.asm refreshed. All 20275 code bytes remain conservatively pending final control-flow/branch review. Exact pending physical intervals are commentary/remaining-ranges.json; active next range is fixed CPU C000..C765 (physical 114704..116597), then startup/player/camera/streaming. commentary/progress.md records precise continuation. No handoff or phase completion.

Commentary code milestone: 4075 / 20275 code bytes now reviewed with functional routines and branches, twelve meaningful unit records, full existing data/unknown review preserved. Covered fixed-bank physical [114704,116597) and [116773,119118), excluding unchanged unknown scaffold gaps. Added startup/main/controls/room/camera/metatile/attribute algorithms and corrected frame-delay input to X. Pending 16200 code bytes are exact in commentary/remaining-ranges.json. Next fixed-bank entry physical119118 / CPU D13E; switch-bank code physical65552..105063 also remains. Fresh byte-identical verification passes and reading copy refreshed. Continue same commentary phase; no redirect/handoff.

Commentary audio milestone: 5166 / 20275 code bytes reviewed; pending15109 exact intervals in commentary/remaining-ranges.json. Added full current bank4 audio interpreter explanations (1091 classified bytes across physical71065..72510), descriptive command/branch names, tempo/stack/modulation mechanics and effective [8,9,14,15] context. Fresh source verification byte-identical=true. Fixed object-system frontier119118 / D13E and nonaudio switch-bank regions remain active same-phase work.

Commentary bank4 milestone: all1947 classified bank4 code bytes now reviewed, with area dispatcher, object21/28 controllers, arena camera transition, warp player-position copy, run-length nametable decoder and audio interpreter. Total code readability6022/20275, pending14253 exact intervals in commentary/remaining-ranges.json. All79124 classified non-code bytes and31689 unknown-byte explanations remain reviewed. Verify fresh byte-identical=true, reading-after refreshed. Same commentary phase remains active; next switch-bank pending physical81961 (bank5 CPU8019), bank6 then fixed119118(D13E). No successful commentary handoff, redirect or final audit.

Commentary resumed bank5 milestone:7291/20275 code reviewed,12984 pending. All1269 bank5 classified code bytes now named/explained, covering intro/menu and password transform/display fragments. Verify byte-identical=true. Exact remaining-ranges.json reflects this credit. Active bank6 physical98369; same phase continues.

Commentary bank6 milestone:9765/20275 code bytes reviewed;10510 fixed-bank code bytes remain in commentary/remaining-ranges.json. All2474 bank6 classified room-system code bytes named/explained, including record schemas/persistent masks, rendering, cursor/menu and OAM/frame work. Added room-local field/pointer aliases while preserving CPU/storage identities. Fresh byte-identical verify and refreshed reading copy. Same-phase frontier119118/CPU D13E; all classified switch-bank source now reviewed.

Commentary object-system milestone:12662/20275 code reviewed,7613 pending exact in commentary/remaining-ranges.json. Added2897 fixed-bank code bytes across physical119118..122052: five-byte spawn records, slot links, view windows, typed movement/timers, bursts/child allocation and signed24-bit orbit mechanics. Added object-field symbols where pointer context supports them. Fresh byte-identical verify/read completed. Continue same phase at122052/DCB4 through130829; no handoff/redirect/audit.

Commentary collision/terrain milestone:15565/20275 code reviewed,4710 pending. New2903 code bytes cover gravity, health/death/knockback, hit rectangles/strict overlap, terrain axis resolution and probes, one-way/medium rules, object integration and view culling. Added contextual player-damage/rectangle/terrain symbols; byte-identical verification and reading copy refreshed. Continue same phase at125481/EA19 (frame selection/rendering) through130829; exact gaps in commentary/remaining-ranges.json. Final audit and successful handoff remain pending.

## Round 1 — commentary complete, ROM incomplete

Full current-source readability completed: all99399 classified bytes (20275 Code,56708 Data,22416 Image) explained/named, plus local uncertainty notes for31689 unknown bytes. All789 scaffold entries and35 meaningful units reviewed; commentary/remaining-ranges.json empty. No classified source backlog remains deferred. Functional routine/branch/RAM/field symbols and behavior/format explanations cover all classified source, preserving fetched/static provenance and effective bank context.

Fresh commentary/verification.json byte_identical=true; source game.asm SHA-256760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32. Reading copy refreshed. Map/internal state/frozen baseline hashes remain da3bf368d70f606c9dea30785994e54ffa312648896390631abb763a22a31cca; ROM unchanged. Completion assessment analysis/commentary-round01-completeness.json; compact handoff analysis/commentary-round01-handoff.md. Final editorial audit remains pending and was not invoked.

Concrete questions are retained in analysis/leads.json and commentary/uncertainties.md. Added F528's masked three-bit removal-selector table case and E1E0 area-hit dispatcher details to existing R01-L07. Generic schemas/unknown table bounds, bank-preserving call summaries and natural ending remain unresolved without invented meaning/classification. No toolkit issues found in commentary; analysis/toolkit-issues.md. No redirect performed or goal completion declared by this worker.

## Round01 redirect active: r01-dispatch-contracts
Input checkpoint maps/round01-final.json, analysis/state.json, maps/current.json: 99399 classified,31689 unknown. Current-source commentary complete with source SHA256760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32; final editorial pending.
R01-L07 active: inspect F532 removal table/domain and connected handlers, then bank6 command/event and area dispatch. Changed inference: commentary mask0..7 does not prove eight words; actual first six words target F53E/F53F/F549/F565/F595/F5A5, then F53E RTS and F53F routine. Evaluate narrower six-word prefix using target/boundary and descriptor constraints; do not replay artificial selectors. Other actionable R01-L08/L09/L10 and ending contract remain to triage, not exhausted. No classification mutations. Free disk28GiB.

Redirect r01-dispatch-contracts milestone: expanded read-only CFG research now has supported table-root graphs and recursive no-mapper summaries, explicit RAM-pointer/bank-save contracts in contracts.md, graphs in graph-candidates.json. Current candidate union~7KiB, proposals remain unaccepted; no map changes. Exact instruction overlap check found zero conflicting starts. Continued audio nibble16/16 tables and bank5 four-group animation dispatch, plus bank6 item effects. Independent R01-L09: inspected largest bank4 audio/modulation data gap72510..78996, residual modulation and sound effects through80812; bank6 graphics/room/persistence region105063..108640; bank5 ending/credit/password text. Generic data may be proposed where pattern and boundaries are clear, without full schema.
R01-L06 materially revised shortcut: patch075D=1 and palette timer75=0 at saved final-boss state, ordinary frame loop accepted completion interlude. Snapshot ending-snapshot.json at200frames and backdrop capture ending-200.ppm; distinct from natural defeat. Slow interlude80*8*2frames warrants continued bounded2-frame calls;40frame request exhausted1Moperations, budget failure only. Exact patches and failed/successful methods in ending-shortcut-result.md. Current frontier: finish interlude/credits capture, close finite dispatcher contexts, assess raw data consumer scopes and natural roomGo recipe.

Redirect milestone: progression gate accepted completion interlude and bank5 credits (banks10/11/14/15). Fast recipe imports preserved200frame interlude snapshot, patches79=1 only and runs250*2frames; ending-700.ppm shows credit text/house. ending-fast-snapshot.json is retained. Paired-actor interlude scene atending-1800.ppm independently observed before fast reroute. Final text under source975E pointer9C7F with synthetic return9229 and initialized bank5 video is being tested; natural defeat remains unresolved.
Static graph now~12223 candidate unknown code bytes across coherent dispatch/helper batch, including explicit resetbank5 and completionbank5 entry contracts; no map changes. Summary and candidate counts are provisional pending exact proposal review. Additional indirectRAM summaries documented in contracts.md. RoomGo independent avenue: source data identifies room4 north warp3 window[48,63,93], unlike currentroom7 sensor-gated warp1. New room4 initializer keeps original CCC0/frame-loop return stack, cursor geometry derived from record packedpos and tiletemplate; testing Open then Go buttons. First register edit rejected midinstruction; revised recipe finishes1operation before entry. Exact attempt history retained.

Redirect latest verified outcomes: room4 Open/Go succeeded. Source wall record at9ED9 is[48,63,93]; initialized room4/cursor103,144/Open0 ordinaryA set flags63→E3, then commandGo2+A storedArea3, textwait completed, WarpMode1 and cave playable (r01-room-go/go3.ppm/.snapshot/.ram). Artificial room/cursor/command setup separate from ordinary interaction; noGo/progressionflags forced. Natural corridor route to room4 remains unverified. Full record-domain analysis now proves all108room/facing wall lists terminate within9E36..A247 and yieldwarp area0..10; interactionfour-byte listsA6A6..A778 yield0,2,3; collectiblelistsA3F7..A4F6 yield1..5. Artifacts wall-domain.json and record-domain-a31f/a5ce.json. These independent domains strengthen11area/6item/7event pointer prefixes without claiming unused defaults dead.
Data review proposes14258unknown data/text bytes,27bounded groups, data-proposals.json/data-primary-dump.txt; code research last12291unknown instruction bytes. Static vs observed and proposed vs accepted distinct. No map/source changes. Farcall nesting review found no nested C584 on inspected paths, with few remaining cache/context barriers; closing those under explicit bank-select contracts rather than assuming global saved-byte nesting safety.
Terminal-text experiments: credits visited, first terminal975E pointer9C7F render omitted955C clear; revised clear fixed leftoverglyphs. Further source inspection disproved tentative0E delay interpretation:0E is per-glyph slide distance26-column, decremented even across spaces; patching1 can underflow at laterglyphs and produce256iterations. Preserve failed attempts; final bounded retry removes0Epatch entirely and uses full normal975E slidewriter after955C, synthetic return9229. This is corrected contract, no unchanged replay. Current productive frontier: finish intact terminal writer, finalize nesting/selector/data exact proposal union, update persistent leads/scenarios and handoff coherentbatch.

Redirect coherentbatch ready (records being finalized): final normal terminal writer completed; final-normal-400.ppm.png shows@1988/FCI/PONY CANYON/The end; snapshot final-normal-snapshot.json retained. Intact975Ebody after955Cclear reachedfinaltext endpointer9CE4; terminal-idle-contexts.json traces ordinaryidle9229 under the artificialscenario. Prior0Epatch failure corrected, normalwriter usedno0Eedits.
Residual review expanded through all identified actionable interval families, not limited to first readygraph. Proposalpacket analysis/redirect/r01-dispatch-contracts/proposals.json now contains31688of31689currentlyunknown bytes:12809Staticcode,18560data/text and319inline/table; overlapconflicts0. Additional52data groups4302bytes include seven-byte bossdescriptors, signedvelocitytables, tile/attribute/OAMpatterns, compressed count/value nametablestreams, text/APU constants; consumers/bounds and rawprimarydumps retained. Roomclassattribute fields corrected after8125/81D1/8410consumer inspection (extra-role-corrections.json). Unreferenced coherenthelpers have independently supported PPUshadow/register/headerparser or knownwait contracts; no caller prerequisite imposed.
Only unproposed bytephysical121601 fixedCPUDAF1 (60): no encodedcaller/pointer or graphbranch; previousfunction endsRTSDAF0, followingDAF2has independententry. Literal60 vs unreferencedRTSstub materiallyambiguous; leaveUnknown. This is a localizeddisposition, notterminalexhaustion. Accepted classification remains99399/131088 (75.83%),31689unknown, map/source unchanged. Nextphase independentdisassembly must validate proposals, annotations andbyte-identicalbuild, thenfullcurrent-sourcecommentary andredirect; finaleditorialaudit remainspending. Current work finalizeslead/scenario/ledger/handoff bookkeeping, no productiveexperiment frontier left open.

Round1 redirect phasehandoff saved analysis/redirect-round01-handoff.md. Combined31688-byteproposalready, onlyDAF1byte60unproposed; acceptedmapunchanged. Leads/scenarios/exactunknownledger/hashchecks andmapvalidation finalized. No liveproductivefrontier, no terminalexhaustion/completionclaim. Nextindependentdisassembly→fullcurrent-sourcecommentary→redirect.


## Round 2 — independent disassembly complete, ROM incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

This rounds to100.00% while one byte remains Unknown; whole-ROM classification and final editorial completion are not achieved. Accepted31688 new Static bytes (12809 Code,17993 Data,886 Text), in277 new annotations. All664 old annotations are preserved exactly; cumulative33084 Code,74701 Data,22416 Image,886 Text. Read analysis/disassembly-round02/review.md for the independent structural/competing-interpretation assessment, exact fresh6057-context/6016-instruction checks and inline/dispatch/preservation contracts. No new Observed or natural-reachability claims.

| Physical bank | Classified | Unknown |
| --- | ---: | ---: |
| Header | 16 | 0 |
| PRG8K-00 | 8192 | 0 |
| PRG8K-01 | 8192 | 0 |
| PRG8K-02 | 8192 | 0 |
| PRG8K-03 | 8192 | 0 |
| PRG8K-04 | 8192 | 0 |
| PRG8K-05 | 8192 | 0 |
| PRG8K-06 | 8192 | 0 |
| PRG8K-07 | 8192 | 0 |
| PRG8K-08 | 8192 | 0 |
| PRG8K-09 | 8192 | 0 |
| PRG8K-10 | 8192 | 0 |
| PRG8K-11 | 8192 | 0 |
| PRG8K-12 | 8192 | 0 |
| PRG8K-13 | 8192 | 0 |
| PRG8K-14 | 8191 | 1 |
| PRG8K-15 | 8192 | 0 |

R01-L06/L07/L08/L09/L10/L11 verified within their structural/mechanism scope; prior attempt histories remain. Artificial ending and room Open/Go evidence were reused without replay. Natural lethal combat/corridor travel remain unverified, separate from accepted structure. R02-L01 retains physical[121601,121602), fixedDAF1 byte60: isolatedRTS stub versus literal60 is materially ambiguous; no caller/pointer/branch or composed contract discriminates. Rejecting that isolated classification does not reject adjacent supported code.

map.annotate→map.validate→map.save/export completed; maps/current.json, analysis/state.json and maps/round02-final.json SHA25678dd147ee9d9b77212f057c2ba6542e4924299e14498e7e5434a9dca5583e428. Fresh generated/round02-final rebuild verifies ok=true,byte_identical=true; analysis/round02-final-verification.json. ROM unchanged. Prior commentary/source/game.asm remains SHA256760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32 and all prior commentary/history retained. New classified-source commentary is pending and must carry prior work forward; final editorial audit remains pending.

Compact handoff analysis/disassembly-round02-handoff.md; round/phase/frontier analysis/disassembly-round02/phase.json. This is a productive-batch phase handoff, not terminal exhaustion. No toolkit issues found; analysis/toolkit-issues.md. No toolkit changes, downloads, archive/publication or deletion. All evidence/source/assets remain local;28GiB free.


## Round 2 commentary active

Full prior commentary preserved at analysis/round-2/commentary-round01-preserved, with original also retained at commentary-round01-original. Fresh round02 baseline map/state hash 78dd147ee9d9b77212f057c2ba6542e4924299e14498e7e5434a9dca5583e428. Carried 664 unchanged classified source blocks and 35 meaningful units. Reviewed all 18879 newly classified data/text bytes with local consumer/format and uncertainty explanations. Current-source readability remains incomplete: 12809 new code bytes plus affected prior dependency corrections remain pending. Exact pending scaffold ranges: commentary/remaining-ranges.json. One unknown byte physical [121601,121602), CPU DAF1 remains explicit. Merged source verified byte-identical before the data-comment batch; next coherent code batch will reverify. No commentary handoff or final audit.


## Round 2 verified code checkpoint

Reviewed all 18879 newly classified data/text bytes, all 4322 new bank4 code bytes (boss/group controllers, rewards/removal/interlude and audio extensions), and584 new fixed-bank code bytes (hit policies, removal and incoming flag classifier). Preserved664 prior classified blocks and35 prior meaningful units; added6 compact units. Corrected stale unclassified-tail/table prose and checked bank-save/farcall and ending uncertainty claims against round2 evidence.

Current source SHA256 4d66e959ef30e48a4f49ddd965fefd35618c84b0ff90b5d7c7b262d672657c9a. Fresh commentary verify byte_identical=true after this coherent batch. Readability remains incomplete: 7903 new code bytes remain, in bank5 and bank6; exact ranges in remaining-ranges.json. First frontier81936 (bank5 CPU BFF0), then81964 (CPU801C), continuing through92774; bank6 pending98320 onward through104896. Unknown physical121601 CPU DAF1 remains explained and unclassified. Final editorial audit pending; no handoff or redirect. Do not rerun historical edit scripts; continue maintained source.


## Round 2 commentary complete

All 131087 classified bytes have current-source explanations: 33084 Code,74701 Data,886 Text and22416 Image bytes. All942 scaffold entries are reviewed, including an honest note for the remaining one unknown byte. Retained664 exact prior classified source blocks and35 meaningful units; added13 units for48 total. All12809 new code bytes and18879 new data/text bytes are covered. remaining-ranges.json is empty; no readability ranges remain deferred.

New source explains bank4 type-specific boss/group motion and attacks, area rewards/removal and audio extensions; bank5 startup/intro, ending credits/glyph slides, game-over/retry and full password validation/input; bank6 room setup/video caches, wall probes, Open/Go/special-wall commands, item effects/persistence and sprite matrices; fixed hit policies, stack cancellation, sign-flag classification and removal descriptors/effects. Descriptive routine/branch/RAM symbols preserve exact encodings. Meaningful uncertainties retain mechanical names.

Corrected stale unknown-tail/table notes and affected prior inventory summaries. Six removal words at F532, five offset bytes at F604 before F609, EB38 incoming N/Z classification, and ending workspace0E as decreasing glyph-slide distance are explicit. Reviewed farcall closure/bank-preservation limits and artificial ending observations without claiming natural completion or arbitrary nested farcall safety.

Fresh verify byte_identical=true; source SHA2568bf24c18ce487ece846a851bd00f7d7f0526c694669aec21756254c3f81ea958. reading-after.asm refreshed. Baseline/current map/state hashes all78dd147ee9d9b77212f057c2ba6542e4924299e14498e7e5434a9dca5583e428. Input ROM unchanged. Completeness/evidence: ../analysis/commentary-round02-completeness.json; compact handoff: ../analysis/commentary-round02-handoff.md.

Previous commentary is entirely preserved in ../analysis/round-2/commentary-round01-preserved, with original separately retained at commentary-round01-original. Prior source hash remains760168b0c67193d6e590f2596880943a6750c694143e3d4084477dfa393c5b32. Historical edit scripts are records, not idempotent transforms; do not rerun them.

Physical[121601,121602), fixed CPU DAF1=$60, remains Unknown: isolated RTS stub versus literal. Rounded100.00% does not mean whole-ROM classification complete. Natural lethal combat/corridor/ending route, original graphics/record schemas and specific visual identities remain unresolved where documented. These are semantic/structural uncertainty, not unread source. Final editorial audit remains pending for final acceptance; no audit, toolkit change, publication, archive or redirect was performed.

## Round02 redirect — terminal-incomplete review submitted

Attempt r02-daf1-role-review, input/output checkpoint round02-final, unchanged map/state SHA25678dd147ee9d9b77212f057c2ba6542e4924299e14498e7e5434a9dca5583e428. Current-source readability gate complete942entries/48units, source8bf24c18ce487ece846a851bd00f7d7f0526c694669aec21756254c3f81ea958; commentary/verification.json remains byte-identical. Final editorial acceptance pending.

Updated R02-L01 with direct primary-evidence combined-constraint review, no new leads/proposals/accepted bytes. Local DAF0 closed velocity-store return and independent DAF2 geometry contract establish isolation, not role. Exact encoded pointer/return-minus-one, overinclusive relative branches and supported graph references contain no DAF1 entry; actual negative scope documented without excluding dynamic construction or requiring natural selection. Single valid RTS and proximity do not prove Code; outside-neighbor boundaries and two60bytes do not prove Data. Competing stub/literal models remain materially indistinguishable. No useful revised test or productive continuation identified after current-source/opportunity and broad-progression review; no runtime replay or active experiment interrupted.

Exact residual physical[121601,121602), fixedCPUDAF1=$60, bank14;131087/131088 classified,1unknown. Primary complement/identity/audit: analysis/redirect/r02-daf1-role-review/primary-audit.json. Required compact rejection review and primary artifacts are linked from analysis/redirect-round02-handoff.md; coordinator must inspect before accepting terminal incomplete. Research phase disposition does not declare ROM/goal complete. Natural full route/lethal defeat unverified, existing artificial ending/broad visits unchanged. No toolkit issues found; no map/source/toolkit changes/archive/publication/deletion.

Coordinator inspected rejection-review.md, local-bytes.txt, local-source.txt, audit.py and primary-audit.json and accepted the scoped terminal-incomplete assessment; no corrected inference/test exposed. Phase persisted in analysis/redirect/r02-daf1-role-review/phase.json. Resume trigger is new supported role evidence, justified corrected inference/method or explicit reassessment; no automatic unchanged review loop. Final editorial acceptance remains separate, goal not completed.


## Final editorial acceptance — accepted

Targeted assessment and documented commentary.py audit passed:942 reviewed scaffold entries,48 meaningful parent units represented by735 unit records (687 inventory fragments), byte_identical=true,editorial_audit=true. Current-source readability is complete with no deferred ranges. Source SHA2563c8d723abb7905a7e9ecdd71fd7ef2cd3706024bae15ab4045a6e2709b8df20f; reading-after.asm refreshed by audit. Findings: editorial-audit.md; checks: ../analysis/final-editorial-checks.json; final handoff: ../analysis/final-editorial-handoff.md.

Named geometry destination/frame-descriptor pointers within their proven scope, corrected the boss-dispatch unit extent, rooted/refreshed source locations, and attached bounded fragments of existing meaningful units to every Code scaffold entry. Preserved the942-region scaffold, prior review credit, DAF1 Unknown note, frozen baseline and all input/map/state identities. Historical pre-acceptance source/review/verification are retained at ../analysis/final-editorial-before.

Classification remains incomplete:131087/131088 with one Unknown byte at physical121601,CPU DAF1=$60. Natural route/ending and documented semantic limits remain. No archive/deletion, toolkit change, publication or goal completion. Earlier pending-audit notes below are historical and superseded by this acceptance.



## Coordinator terminal handoff — orchestration achieved, ROM incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown). Rounded 100.00% is not whole-ROM completion. Sole residual physical [121601,121602), fixed CPU $DAF1=$60. The coordinator inspected the rejection reasoning and decisive primary bytes/source and accepted terminal incomplete; no useful corrected inference/test or interrupted productive frontier remains. This is not blocked work. Resume triggers are in coordinator-rejection-review.md and redirect-round02-handoff.md.

Final editorial acceptance passed with fresh byte-identical rebuild; current source SHA256 3c8d723abb7905a7e9ecdd71fd7ef2cd3706024bae15ab4045a6e2709b8df20f. All 942 regions and 48 meaningful units (735 inventory records) reviewed, reading copy current. Current state/map/checkpoint remain 78dd147ee9d9b77212f057c2ba6542e4924299e14498e7e5434a9dca5583e428; ROM unchanged. Fresh configured-binary map/store validation passed.

Coordinator completion checks: coordinator-completion-audit.json. Terminal handoff: terminal-handoff.md. Final archive-options.json selects 23 additional final/history documents, classifies six duplicate instruction copies for omission and omits no final results; coordinator-document-inventory.json accounts for every analysis/commentary Markdown path under the inspected archive.py contract. No archive execution, cleanup/deletion, toolkit changes or publication. All internal source/assets/state/evidence remain local. No toolkit issues found. Orchestration terminal handoff achieved; ROM classification explicitly incomplete.


## Explicit user-authorized fallback disassembly complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user explicitly authorized a batch exception for the verified residual (stop if more than 10 bytes), using generic Data of unknown meaning with Manual provenance. Before mutation, the unique physical complement was exactly [121601,121602), one byte $60 at fixed CPU $DAF1, physical 8 KiB bank 14. No research was reopened. The prior isolated RTS stub versus literal $60 ambiguity remains unresolved; this manual choice is neither Observed nor Static proof and does not establish execution, natural reachability, or semantic meaning. Prior rejection reasoning remains at redirect/r02-daf1-role-review/rejection-review.md.

Supported map.annotate added one Data/Manual region; all 941 prior internal regions are preserved exactly. map.validate passed, analysis/state.json was saved, maps/current.json exported, and server analysis.unknown returned zero ranges. Counts: Code 33084, Data 74702, Image 22416, Text 886; total 131088. Header has 16 classified/0 unknown bytes; each of PRG8K-00 through PRG8K-15 has 8192 classified/0 unknown bytes. Counts and preservation audit: disassembly-fallback/counts.json; RPC evidence: disassembly-fallback/rpc-retry.json.

Fresh actual fallback checkpoint: maps/disassembly-manual-fallback-20261205-complete.json; generated/disassembly-manual-fallback-20261205-complete; analysis/disassembly-manual-fallback-20261205-complete-verification.json. Rebuild ok=true, byte_identical=true. Map/state/checkpoint SHA256 77c4a486178f146d3e212a3e8a6a6fc5929834e39bf3b70fd1c9dbbbb02c5da3. ROM SHA256 remains 460ef8ae5446809fceaf90304b0949530c111d16ece24f301b8bc877babac6df.

A first request used lowercase enum variants and was rejected without mutation (rpc.json); retry used supported NES Data/Manual variants. The initial checkpoint disassembly-manual-fallback-20261205 inadvertently captured the unchanged pre-fallback map after that rejection; it remains preserved as history and is not the final checkpoint. This is a request correction, no toolkit issue.

Current commentary and prior editorial acceptance remain preserved, but their one-byte Unknown description and map baseline now require the next separate commentary phase. No commentary was changed in this phase. All older handoffs remain immutable historical records; this handoff supersedes their classification counts only. No final editorial acceptance of the new state is claimed.

No toolkit issues found; analysis/toolkit-issues.md. No toolkit edits, research, gameplay replay, downloads, archival/deletion or publication. Input, source, evidence and assets remain local. Configured binary was used; no live server/helper existed, so a bounded subprocess was opened and closed. 28 GiB free at phase start; no exploratory scratch output created. Next: separate current-source commentary reconciliation, then the coordinator's requested final steps.

## Independent final editorial acceptance after manual fallback — 2026-12-05

Targeted substantive review completed and documented strict commentary.py audit passed (ok/byte_identical/editorial_audit=true; 942 regions, 735 units). Fresh rebuild and reading copy; full inventory/physical partition and all 733 Code coverage checks pass. Corrected the stale boss update table-status comment at game.asm:362; existing fallback note honestly retains RTS versus literal ambiguity. Current classification 131088/131088 includes one user-directed Data/Manual byte; 131087 prior evidence-backed bytes remain distinct. Updated current editorial/uncertainty status and preserved history. Handoff: analysis/final-fallback-editorial-handoff.md; evidence: analysis/final-fallback-editorial-checks.json. No readability gaps, toolkit change, archive/deletion or publication.


## Coordinator final fallback handoff — accepted under explicit exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Exactly one residual byte physical [121601,121602) is Data/Manual under the explicit user batch exception; it is not evidence-backed data proof. Prior isolated RTS/literal ambiguity remains. Other 131087 bytes preserve prior classification. The separate sequential disassembly, full current-source commentary and final review workers completed; no residual research was reopened.

Final strict editorial audit passed after the last source correction: 942 reviewed regions, 735 units, all 733 Code records locally covered; byte_identical=true. Current source SHA256 9f2d8b847dec12cc6b86ff750351f4edd9465c2d6cc57f6a8726664ca72e95a0. Current map/state/baseline/checkpoint SHA256 77c4a486178f146d3e212a3e8a6a6fc5929834e39bf3b70fd1c9dbbbb02c5da3. Configured-binary map and store validation both returned ok=true. Input ROM unchanged. Prior commentary and historical final handoffs preserved.

Final conclusions: final-fallback-terminal-handoff.md. Audit: final-fallback-editorial-handoff.md and final-fallback-editorial-checks.json. Authorization retention: manual-fallback-record.md. Archive contract inspected at /root/romatlas/scripts/archive.py:375-404; archive-options.json and coordinator-fallback-document-inventory.json account for all Markdown and retain final fallback results. Coordinator current-state completion checks: coordinator-fallback-completion-audit.json. No archive/deletion/publication/toolkit edit. No toolkit issues found.
