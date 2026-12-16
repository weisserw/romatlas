# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 01 — disassembly active
Baseline established: maps/baseline.json, generated/baseline, analysis/baseline-verification.json; byte_identical true. ROM unchanged, MMC3 128 KiB PRG + 128 KiB CHR. Reset vector $F400, physical $1F410, initial effective PRG slots [0,1,14,15]. Other vectors NMI $FE96, IRQ $FF8F (fixed bank 15). Persistent server held by Python PTY session 37066; configured binary only. Loaded initial state, emulator started and bounded traces enabled (capacity zero, aggregates retained; no aggregate drops). First 93 frames startup captured; physical screenshot title confirms Galaxy 5000 (Activision). Discovery query corrected to NES-specific entry {offset,cpu_address,context}; 1,924 candidates, not yet annotated. Working artifacts analysis/r01; helpers.py records frame/input methods. Startup 180-frame/10s request timed out after 28 frames; 60-frame/30s succeeded. Exact active machine state remains session-local until snapshot; title at frame686 exported analysis/r01/title-snapshot.json. Research found title cheat B Left Up Right B after alien appears (https://cah4e3.shedevr.org.ru/cheatsbase_gen.php); first attempt at frames687–692 preceded alien and is not yet confirmed. Waiting further bounded title progression. Current classification remains zero; CHR header-designated image and validated vector regions are ready to classify along with reviewed static flow. No toolkit edits/cleanup/archive/publishing.

### Interim verified checkpoint
ROM classification: 51.63% (135356 / 262160 bytes classified; 126804 bytes unknown).
1980 exact instructions grouped as 193 code regions; CHR Image/header/vector Data annotated. maps/r01-disassembly-interim.json and analysis/r01-disassembly-interim-verification.json confirm byte identity. Evidence analysis/r01/startup-candidates.json, observed-contexts.json (no overlapping candidate instructions). NES input correction: buttons arrays required; shared button/pressed schema silently releases all NES inputs. Actual cheat attempt at frames1060–1080 used B/Left/Up/Right/B each2 frames then2 release; Start then2/release2, screenshot frame1094 is transition black; further menu settling active. Initial frames before1060 had no actual held buttons and cannot claim gameplay inputs.

### Progression frontier after interim
Actual correct inputs reach 1 Player/Alpha menu (menu-ready.png / controls-ready.png), ship pre-race panel then GET READY FOR RACE 1 MERCURY (race-or-cheat.png). Start at frame1501 triggers map/ship travel into Mercury (after-shop.png), effective banks [8,9,14,15]. 60frames idle then60frames held Up+A+B sampled through frame1640; race1-action.ppm and durable race1.json, RAM dump ram-race.json. Current frontier: ship travel/countdown still settling; next bounded300frames traceoff then inspect, static broaden from every recorded observed context via expand.py. Named/saved snapshots remain local. First cheat attempt did not expose cheat menu; no proof cheat accepted. Source/API inspection confirms input array schema. Toolkit issue NES-R01-01 recorded, nonblocking workaround.

### Expanded checkpoint and supported progression shortcut
maps/r01-disassembly-expanded.json verifies byte-identical (analysis/r01-disassembly-expanded-verification.json). Static closure broadened from every accepted observed context, adding5699 instruction starts/506 grouped regions, no overlaps; evidence expanded-candidates.json / expanded-observed-contexts.json. Mercury actual race track at race1-action.png frame1640 and race1-settled.png frame1940; supports race visit, countdown then timer199 and racers. Cheat menu practical RAM shortcut: restore title-snapshot.json(frame686), release all buttons, traceoff, Start2/release2,190frames idle, Start2/release2, write RAM$04C7=$FF, Start2/release2,15idle ->black transition then traceon30idle ->DR DAVES CHEAT SCREEN at frame933 (cheat-ready.json/png). CPU context[12,13,14,15], subsequent evidence artificial. Sourced RAM hypothesis https://forum.gamehacking.org/forum/video-game-hacking-and-development/hacker-threads/9042-terpsfan101-codes-mostly-genesis/page38 locally confirmed; CRC32 headerless1D20A5C6 matches listed USA ROM. Static cheat-handler-decode.json proves$4E planet0..8 and$51 race0..3. Patched$4E=8,$51=3, right, later$4E=7,right then fourStart advances; ready panel late-race-panel.png says RACE4 NEPTUNE. Current stage memory$4E=8,$51=2 after panel routine adjustments; active call starts ordinary stage transition then450frames traceoff to track. This is supported-menu artificial progression, not natural reachability. Do not infer planet names solely from RAM indices before checking screen.

### Later progression and data review active
Cheat menu screenshot cheat-pluto.png shows Pluto/race4 when RAM$4E=8,$51=3. Subsequent experiment changed planet again, exiting to Neptune race4 panel; late-track.png at frame1511 still map travel. Traced Up+A+B40frames ->frame1551 effective banks[10,11,14,15], thenRight+B30 ->frame1581; neptune-action.json/png preserves result. Active replay restored cheat-ready.json, released buttons, directly writes$4E=8,$51=3 and fourStart2/release2 to choose Pluto race4, then150frames traceoff. Physical banks2–5 generic noncode review: all32 pages/bank, repeated low-domain cells, zero runs, packed patterns; exact formats unresolved but no code conflict. Report patterned-data-review.json. Pending annotate_data.py applies32KiB evidence-backed genericData. No speculative semantics. Current emulator helper step max10million was insufficient for450frames (core ticks), yielded explicit budget stop after335frames; increase supported max_operations100million for bounded <=600frames. Any stage visit requires actual screen+execution, not RAM write.

### Data annotation and later stage result
32KiB generic Data banks2–5 accepted via map.annotate and validated/saved. Pluto panel pluto-panel.png explicitly GET READY RACE4 PLUTO after direct cheat patch$4E=8,$51=3 then fourStart2/release2 (no directional changes),150idle. Start then15tracedframes,600frames traceoff reaches pluto-track snapshot;50frames Up+A+B +20Right+B traced reaches pluto-action.json/png frame1788 with ice track/racers and timer240. Neptune-action.png likewise track/racers timer400 at1581. Artificial progression through supported cheat; ending shortcut currently being tested. Current local RAM93=1 (raceengine phase),04C5=8 before patch; attempted04C5=$FF then20frames under snapshot, outcome pending. Race-exit/result decoded immutable views preserved; this patch is hypothesis, not supported finish yet. Generic audio-like fixed-bank packed stream review sample-pattern-review.json supports noncode$1C010..$1F410, pending annotation.

### Last-race/ending contract investigation
Neptune-action.png verified purple track timer400; Pluto-action.png verified ice track timer240. Snapshot pluto-action.json at frame1788, supported cheat branch initialized last race. First finish hypothesis$04C5=$FF failed to conclude race: after300frames screenshot pluto-finish-result.png shows ordinary race timer236, no terminal transition. Do not retry this flag unchanged; result retained. Current promising static consumer race-phase-transitions.json: bank8 CPU$8D58 onwards scans player status$0603,Y, compares#$0D, then equal completed/live counts calls$8EA5 and writes global phase$93=$0D. Mode$98=0 requiresplayer0 only. Testing direct RAM$0603=$0D from clean pluto-action snapshot (no$04C5 patch),25tracedframes, inspecting outcome. This is scoped artificial finish-status test, not proof natural completion.
Fixed packedData stream$1C010..$1F410 length13312 annotated with Static generic role after sample-pattern-review.json boundary/pattern inspection; map saved validated. Structural classified193324 bytes,68836unknown before next observed/static expansion. No semantic DPCM type claimed without consumer-length proof.

### Accepted last-race conclusion
$0603=$0D patch verified via supported consumer: after settle300frames, screenshot finish-settled.png explicitly RACE4 PLUTO COMPLETED,2ND,125000points; not natural finish. Start2/release2 then25tracedframes enters post-finish shop message YOUR ... UNDAMAGED, score125000 (post-finish-menu.json/png),stage$4E=9,race$51=3. Current 300frame shopsettle traceoff then late static expansion active. Finishflag rejection$04C5 retained separately. Ending route now ordinary shop confirmation then final-win branch; plausible concrete continuation, still active. scenarios.json updated with visited title/early/late/debug milestones and both finish attempts.

### Late verified checkpoint and completion frontier
ROM classification: 74.93% (196427 / 262160 bytes classified; 65733 bytes unknown).
Verified checkpoint maps/r01-disassembly-late.json / analysis/r01-disassembly-late-verification.json, byte_identical true. Grouping rule explicitly separates provenance: a start is Observed only if present in actual opcode-fetch offsets; otherwise Static. Groups split on provenance, context, CPU/physical noncontiguity. No mixed-provenance promotion. Final metadata wording now provenance-specific, with174 additional observed instructions added after late checkpoint; final fresh verification pending.
Last race completion reached naturally processed artificial status edit; subsequent shop offers Crusher. ShortStart/heldStart30 did not exit; A12 buysCrusher and fireballweapon, score125000 andmoney25000. AnotherA8 returns undamaged message; still shop, so no ending claimed. Current states saved ending-terminal.json, final-machine.json. Static ending-entry-contract.json (CPU$AC5D,bank12) independently shows good-ending score threshold at$075F/$0763/$0767 compared against$05/$57/$30 (350000). A8B1 textwait explicitly waits$89=5. A bounded final shortcut is pending: saved pre-ending-shortcut.json; patch scorebytes[05,57,30] at075F/0763/0767 plus textcompletion89=5,15frames thenA5/release2+15frames. This artificial shortcut aims to expose ending handler, not natural score reachability. If unsuccessful, defer exact shop/text completion control to redirect rather than repeatblindconfirmations. Evidence, checkpoints and historical failed attempts preserved; no cleanup.

### Ending screen correction and confirmed visit
Inspection of last-menu-attempt.png reveals alien+spaceship ending had already begun after A20 following heldStart20, before score/text patch. Therefore do NOT attribute ending entry to later score/text edit. ending-shortcut.png explicitly displays YOU ARE PRETTY GOOD FOR A HUMAN. This confirms terminal narrative visit after Pluto completion via supported artificial finish status. Score350000 and89=5 patches occurred after ending entry and only test dialogue/state mechanics; natural score reachability and good-ending branch are not established. Current300frame dialogue settling then15traced+A8+15traced, then final capture/map/verification. No further blind shop confirmations required. Terminal screen reached best-effort; full credits variant remains unverified, not a blocker to this easy-gain phase.

## Round01 disassembly pass finished — incomplete ROM
ROM classification: 75.21% (197160 / 262160 bytes classified; 65000 bytes unknown).

Internal map final region count 1168; classified Code 19986, other structural Data/Image 177174; Observed provenance bytes 15033, Static bytes 182127. All classified regions carry evidence. Distinct physical ROM opcode starts 7828; coverage address/context keys 13173; unique contextual roots 14663; aggregate_dropped 0. Trace detail capacity zero intentionally drops detail; execution coverage is separate from classification. Snapshots/replay can rewind cycles; aggregates preserve historical branches, including artificial ones.

|PRG 8 KiB bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|1710|0|1710|6482|
|1|0|0|0|8192|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|1453|0|1453|6739|
|7|0|0|0|8192|
|8|3583|0|3583|4609|
|9|5146|0|5146|3046|
|10|0|0|0|8192|
|11|364|0|364|7828|
|12|1288|0|1288|6904|
|13|4394|0|4394|3798|
|14|0|8192|8192|0|
|15|2048|5126|7174|1018|

Header: 16 bytes Data; CHR 8 KiB banks 0–15 each have 8192 Image bytes classified and 0 unknown (total 131072). Counts use physical file offsets including header; no Unknown or raw fallback counts. Machine-readable classification-counts.json and exact unknown-complement.json under analysis/r01.

Final map analysis/state.json / maps/current.json validated; verified checkpoint maps/r01-disassembly-final.json, generated/r01-disassembly-final, analysis/r01-disassembly-final-verification.json byte_identical true. Input SHA256 unchanged. Baseline and interim checkpoints retained.

Gameplay: natural startup / 1 Player / Alpha controls / Mercury track; artificial supported debug selector, Neptune 4 and Pluto 4 tracks, accepted player finish status, postrace purchase / fireball ship, final alien narrative. ending-confirmed.png explicitly CHEATERS NEVER PROSPER after ending-shortcut.png YOU ARE PRETTY GOOD FOR A HUMAN. Cheat-associated ending variant visited; full credits/high-score clean ending not claimed. RAM score/text patch happened after ending entry; do not attribute transition to it. Exact routes, budgets, releases, snapshots and limits in analysis/scenarios.json and gameplay.md.

Ready for commentary then redirect. Productive static / normal gameplay gains captured; residual sound dispatch/scripts, selector/table formats and unvisited distinct midgame/high-score ending contract require targeted research. This is an easy-gain handoff, not terminal exhaustion. Lead R01-L1 superseded; L2/L3/L4/L6 verified; L5 rejected; R1/R2 research. Do not repeat failed 04C5 finish hypothesis.

Toolkit: 1 confirmed input documentation/API usability issue, NES-R01-01; nonblocking buttons-array workaround. See analysis/toolkit-issues.md; no toolkit edits. Disk 24 GiB free, r01 evidence 200 MiB, scratch 4 KiB; no cleanup performed.

## Round01 commentary active
Input checkpoint r01-disassembly-final. Baseline prepared byte-identical; source readability in progress in commentary/source. See commentary/progress.md for exact covered/remaining scope. No redirect authorization from an incomplete commentary checkpoint.

## Round01 commentary completed — current-source readability only
All current classified source and unknown boundaries reviewed: 1365 scaffold entries and 328 meaningful routine/control units; no remaining readability ranges. Final fresh byte-identical verification and refreshed reading copy complete. See analysis/handoff-r01-commentary.md and analysis/r01-commentary/checkpoint-final.json. Structural map/state unchanged; classification remains 75.21% with 65000 unknown bytes. Final editorial audit remains pending. Redirect was not started by this worker; bounded questions are recorded in commentary/uncertainties.md.

Round01 commentary gate repair complete: source-relative review locations validated; every Code scaffold entry carries appropriate clipped routine coverage (1259 records, 328 unique units). Assembly unchanged, byte-identical verification/read refreshed, checkpoint review hash updated. Prior metadata preserved; no writers pending. Final audit remains reserved for terminal acceptance.

## Active redirect r01-sound-policy-20261212
Input r01-disassembly-final, current-source commentary complete; 197160/262160 classified, 65000 unknown. Research only; map/state/source untouched. Reviewing sound dispatcher tables physical582..662 under [0,1,14,15], exact domains from command masks, then static handler continuations and independent bank11 policy/ending candidates. Durable research in analysis/redirect/r01-sound-policy-20261212/. Table pointers and bounded handler graph retained; next inspect newly decoded paths and consumer data bounds, then independent avenue triage. Not a terminal/exhaustion checkpoint.

Redirect update: sound masked pointer tables and full supported bank0 code-root closure expose static missing handlers/bridges; artifacts sound-handler-graph.json/list.txt. Independently, bank11 $AE48 trampoline supplies CMP state/$FF flag contract to 27 handler pointers $AE65..$AE9B; graph covers723 instructions including animation, tile-copy, actor allocation and all referenced concrete handlers. Fixed helper contracts $F53E (pair8/9 call $A879), $F5FA (pair2/3 copy), $FC9B (live-racer distance/direction) decoded; pending connected descent through $A879 and exact helper contracts. Sound scripted callback/table data analysis remains active; no final lead batch/handoff or terminal conclusion yet. Map/state unchanged.

Redirect durable checkpoint: analysis/redirect/r01-sound-policy-20261212/research-notes.md now records sound script1051-command hypothesis, object dual-dispatch1290-instruction closure, special-stage state-save/restore contract and fixed-helper frontier. Ready proposals accumulated in analysis/leads.json: R01-R3 soundCode199bytes, R01-R4 soundData584bytes, R01-R5 objectCode2626bytes; all proposed, none accepted. Independent ending/sprite triage and sound payload consumer extents remain active. Resume redirect directly; no phase-completion or terminal exhaustion claim.

Redirect checkpoint extension: R01-R6 objectData1465bytes and R01-R7 fixed-helperCode440bytes now ready, for5314 proposed bytes total; accepted/classified remains197160,unknown65000. Exact unknown complement197ranges retained with proposal intersections in attempt/unknown-ledger.json. Helpers and both object dispatcher graphs complete within stated scope; continuation frontier sound data/modulation extent, embedded scalar mini-tables, independent ending gate and sprite consumer triage. Detailed notes/artifacts provide no-replay recipes. Phase remains redirect active; no terminal/phase-complete assessment.

Round01 redirect continuation active: input r01-disassembly-final remains197160/262160 classified,65000unknown. R01-R3..R01-R10 now propose19213 additional bytes, none accepted; map/state/source unchanged. Sound complete512-byte modulation aperture,25-byte independent APU contract,44 embedded object scalar bytes and13312-byte generic sound payload reviewed with exact primary artifacts under analysis/redirect/r01-sound-policy-20261212/. Current bounded operations: clean pre-ending snapshot route with score350000/debugUsed0 set before finish; independent pair6/7 sprite graph from accepted code roots. Neither operation permits map changes or establishes natural reachability. Research remains active; this is not exhaustion or a phase handoff.

Round01 redirect pair6/7 sprite investigation complete: R01-R11/R12 propose264Code and14667genericData after complete accepted-root graph and practical payload inspection. Combined R01-R3..R01-R12 ready total34144bytes, none accepted; ledger exact65000unknown complement refreshed with nonoverlapping proposal intersections. Clean ending experiment retained as ending-probe-log.json/clean-ending.json, currently shop after score/debug-before-finish edits; supported textwait completion experiment remains active. Map/state/source unchanged.

Round01 redirect combined ready proposals now42008bytes (R3..R15), none accepted. Race pair8/9 graph closed5346instructions, full residualcode/data proposed. Menu graph closed4560instructions; remaining standalonePPU/palette/fade contracts and genericpayload review active. Noncheat/highscore dialogue explicitly invites TO PLANET X; following that newly exposed supported milestone, no finalcredits claim. Exact outcomes/frontier in active research-notes.md, no live RPC currently. Original197160classified/65000unknown unchanged.

Round01 redirect checkpoint: combinedreadyR3..R17=52699proposedbytes,noneaccepted. Currentmap197160classified/65000unknown unchanged; exactunproposed12301bytes across19intervals. Menu graph/contracts/data packaged. PlanetX nowvisited afterexplicitgreatest-racer/TO PLANETX dialogue;RAMplanet10/race0,mode1to3,representativecontrols and550actualfetchcontexts retained. No finalcredits/naturalrouteclaim. Remaining concretework: bank10prefix11776bytepracticaldatareview, smallobjectcode/tables, fixedservicegraph/continuations andsinglebyteambiguities. Exactfrontierinresearch-notes.md; sameactiveREDIRECT,notexhaustion/disassemblyhandoff.

Redirect checkpoint 2 is saved at `analysis/handoff-r01-redirect-continuation-2.md` with normal-spaced rationale. Ready proposals remain 52,699 bytes; accepted classification remains 197,160 and unknown remains 65,000. The fixed-service graph completed 1,420 instructions with no pending queue and exposed 230 additional unknown code bytes, not yet packaged. The complete 11,776-byte bank 10/11 prefix page review is saved and likewise not yet packaged. No process or write remains pending. Resume this same redirect from the exact 19-interval frontier; this is an interruption, not exhaustion.

## Round01 redirect phase-complete → Round02 disassembly active (2026-12-12)

Authoritative combined redirect handoff: [handoff-r01-redirect.md](handoff-r01-redirect.md). Attempt r01-sound-policy-20261212 completed connected and independent research; ready R01-R3–R01-R19 propose 64995 nonoverlapping bytes, not yet accepted. Input checkpoint r01-disassembly-final remains 197160/262160 classified, 65000 unknown. Current-source commentary preserved, gate handoff-r01-commentary.md.

Current round: 02. Current phase: disassembly, active independent review. Exactly one pass; no commentary/redirect started. Frontier: reviewing primary handler graphs, standalone contracts, every-page data evidence, bank/stack contracts and localized five-singleton rejection review before annotation. No runtime replay warranted by unchanged evidence. Disk 24 GiB free; existing evidence/source preserved. Fresh round02 checkpoint pending.


## Round02 disassembly complete; independent combined batch accepted (2026-12-12)

Current round: 02. Current phase: disassembly complete, handed off; commentary/redirect not started by this worker. Input r01-disassembly-final; output fresh r02-disassembly-final.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Incomplete: rounded100.00% does not erase five unknown bytes. Added64995=11652 Code+53343 Data, all Static; prior197160 bytes and provenance preserved. Total classified Code31638; execution coverage remains separate and unchanged. Independent structural review: [r02/review-findings.md](r02/review-findings.md); whole-batch fresh decode/boundary/overlap/control-data checks: [r02/independent-structural-checks.json](r02/independent-structural-checks.json). Accepted all R01-R3–R01-R19 with exact per-lead outcomes in leads.json; no proposal rejected or range widened. Fixed wrapper views split at mapper changes; unresolved lower banks retained null at path merges. Automatic address-only consumer matches atFB5D/FB60 and menu MMC3 writes were corrected locally in review, without weakening independently patterned Data support.

| PRG bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 1969 | 6222 | 8191 | 1 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 1717 | 6475 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 4653 | 3539 | 8192 | 0 |
| 9 | 6733 | 1459 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 3074 | 5116 | 8190 | 2 |
| 12 | 2856 | 5336 | 8192 | 0 |
| 13 | 7679 | 511 | 8190 | 2 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 2957 | 5235 | 8192 | 0 |

Header16 Data; CHR banks0–15 each8192 Image,0 unknown. Full physical counts/residuals: r02/classification-counts.json. Unknown physical offsets: $00C0F, $17A1D, $17BF1, $1B0C7, $1BB2F (each1byte). Independently reassessed against primary neighborhoods and exact accepted neighbors; no new contract discriminates TYA/scalar or RTS/stub/padding. Reuse redirect/r01-sound-policy-20261212/residual-rejection-review.md and residual-primary-evidence.json. No forced arbitrary-PC or adjacency classification.

Saved internal analysis/state.json, exported maps/current.json, map.validate passed. Fresh checkpoint maps/r02-disassembly-final.json and generated/r02-disassembly-final; analysis/r02-disassembly-final-verification.json confirms byte_identical=true. ROM SHA unchanged. Existing commentary/source/game.asm and symbols.inc unchanged, checked against r02/preserved-input-hashes.json; prior source remains local and preserved. New full current-source commentary gate is still required, carrying old explanations forward; no source regeneration over commentary.

Reused broad gameplay/clean ending/PlanetX550-context evidence and scenarios.json. No redundant runtime scans; unchanged progression does not discriminate residual singleton roles. Final credits/natural reachability/full-game behavior not claimed. Existing nonblocking toolkit issue NES-R01-01 retained in [toolkit-issues.md](toolkit-issues.md); no new toolkit issues found. Disk24GiB free; scratch inspected and no deletions. No live server/process/pending write remains.

ROUND02 COMMENTARY active; preserved entire old commentary under analysis/round-02/commentary-r01. Fresh baseline and physical carryforward pending; see analysis/round-02/progress.md.

ROUND02 COMMENTARY active:1301/1446 reviewed,145 pending/7510 Code bytes; sound/object/sprite/fixed services/data/unknown notes covered. Remaining race/menu new code; exact active checkpoint and progress under analysis/round-02. Fresh coherent rebuild byte-identical, reading refreshed; no handoff.

ROUND02 COMMENTARY complete for current r02 source:1446/1446 entries,1378Code entries/31638Codebytes,589meaningful units/1533clipped records; no readability gaps. Fresh byte-identical verify/read passed; metadata coverage/locations valid. Classification still incomplete262155/262160,5unknown. Handoff analysis/handoff-r02-commentary.md; final audit pending; no next phase started or writes pending.

FINAL EDITORIAL ACCEPTANCE passed (2026-12-12). Targeted assessment retained valid full r02 readability credit and corrected stale current credits claims: supported artificial Planet X finish ($0603=$0D only) visited fourteen final panels and returned to title. Natural completion and full compatibility remain unproven. commentary/editorial-audit.md records naming/dependency/shared-return checks and limitations; no known editorial defect remains. Supported commentary audit passed with fresh byte_identical=true, 1446 reviewed scaffold entries, 1533 reviewed unit records and refreshed reading-after.asm. Final evidence/hashes: analysis/final-acceptance/; handoff: analysis/final-editorial-handoff.md. Classification remains incomplete: 262155/262160 bytes, five Unknown, Code31638. Map/state/ROM/toolkit unchanged; no archive, publication, cleanup or live jobs/pending writes. Earlier progress entries are historical.

## Coordinator terminal handoff — justified incomplete

Round02 redirect completed with no new structural proposal after current-source/primary rejection review; coordinator accepted localized five-byte insufficiency, including corrected MMC3 fallthrough reasoning. Supported Planet X finish visited all fourteen credits panels and returned to title. Final editorial acceptance passed, fresh byte-identical audit/read complete; map/store independently validated.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

This rounded percentage is not whole-ROM completion. Final checkpoint r02-disassembly-final, map SHA256 c828dfcb992236dfdf45c0c2b09cddbd387ee972dd7c302894259bda7ed7cd78. Terminal handoff: analysis/terminal-handoff.md; final editorial handoff: analysis/final-editorial-handoff.md. Final coordinator verification and complete Markdown selection accounting are under analysis/final-acceptance/. archive-options.json preserves conclusions/handoffs and omits only duplicate instruction copies. No ready lead or useful improved method remains on current evidence; reopen only for new evidence or justified corrected inference. No live worker/job, archive, publication, cleanup or toolkit edits. ROM classification remains incomplete; the coordinator workflow is terminal incomplete, not blocked.

## Explicit user-directed singleton fallback complete — 2026-12-12

The user authorized a narrow override of the prior justified-incomplete structural decision: first verify the exact physical complement; stop blocked if >10 unknown, with no broader exception; only for the expected five singleton offsets use supported map.annotate to assert generic Data UNKNOWN MEANING with Manual provenance. The complement was exactly [3087,96797,97265,110791,113455], five gaps and no explicit Unknown region. No expanded range or structural proof was inferred. Prior policy/evidence judgments and historical terminal handoff remain preserved.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is full annotation coverage **under the user-directed Manual fallback**: 262155 prior evidence-backed bytes plus five authorized assertions; it does not resolve the five code-versus-data ambiguities. Prior practical inspections are reused. Physical$000C0F/$8BFF remains TYA versus scalar/padding with mapper-sensitive fallthrough; $017A1D/$BA0D remains RTS stub versus scalar/padding; $017BF1/$BBE1 remains middle RTS versus padding between supported Code returns; $01B0C7/$B0B7 remains extra RTS after a nonfallthrough font loop; $01BB2F/$BB1F remains extra RTS between independently bounded routines. Exact contexts, prior evidence and authorization limits are in [handoff-manual-fallback-20261212.md](handoff-manual-fallback-20261212.md). This supersedes the previous stopping status only for the explicitly authorized fallback, without rewriting history.

Supported map.annotate added exactly five one-byte Data regions, Manual provenance, UNKNOWN MEANING comments and explicit user-directed/non-proof evidence. All prior regions unchanged; ROM and prior commentary/source/reading hashes unchanged. Totals Code31638, Data99450, Image131072; PRG banks0–15 each8192classified/0unknown; header16classified; CHR banks0–15 each8192classified/0unknown. Before/after counts, preserved input store/map, hashes, supported API description and complete RPC evidence: analysis/manual-fallback-20261212/.

map.validate passed; analysis/state.json saved; maps/current.json exported. Fresh checkpoint manual-fallback-20261212 verified byte_identical=true; verification analysis/manual-fallback-20261212-verification.json. Map SHA25614148617d9f67f19f43d36966fa4bf652a9e9b6848b3bc52c72e36e99fb83feb. No research or gameplay replay; prior progression evidence retained. No new execution/natural reachability/full compatibility claims. Existing nonblocking NES-R01-01 preserved; no new toolkit issues found, see [toolkit-issues.md](toolkit-issues.md). Disk24GiB free/scratch4KiB checked; no cleanup, archive, deletion, publication or toolkit edits.

Next: preserve whole prior commentary, reconcile five changed source classifications/current-map metadata using valid r02 review credit, refresh reading and verification, and perform final editorial audit for the changed map. This worker did no commentary. No process/job or pending write remains. Compact durable handoff: analysis/handoff-manual-fallback-20261212.md.

## Coordinator final recovery acceptance — complete under explicit exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
This includes262155 previously supported bytes plus5 user-authorized Manual generic
Data assertions, not new structural proof. Exact ranges/prior ambiguity/authorization
are retained in handoff-manual-fallback-20261212.md and manual-fallback-terminal-handoff.md.
Fresh checkpoint manual-fallback-20261212 passed byte-identical verification.
Separate sequential commentary and final-review workers completed all1446 scaffold
entries/1533 unit records; strict editorial audit and subsequent fresh verification
passed, reading copy refreshed. Independent coordinator verification proves full
partition, unchanged prior1441 regions, exact5 Manual additions, frozen/current map
identity, source references and complete Code-unit coverage. Final evidence is in
manual-fallback-final-acceptance/ and manual-fallback-coordinator/. Prior terminal
incomplete records are historical and preserved. Current final handoff is
manual-fallback-terminal-handoff.md; archive-options.json retains fallback disclosure
and all conclusions, with complete Markdown accounting. No remaining blocker,
research cycle, archive, deletion, publication, ROM or toolkit edit.
