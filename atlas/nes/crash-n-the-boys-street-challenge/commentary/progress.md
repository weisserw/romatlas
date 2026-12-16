# Round 001 commentary progress

Current-source readability is complete. This continuation finished the exact interrupted frontier: PRG12 1,405 code bytes, PRG13 1,614, PRG14 2,664 and PRG15 1,957, totaling 7,640. Combined with preserved prior review, all 18,733 currently classified code bytes are covered. All 1,490 Data bytes, 12,403 Text bytes and 131,072 CHR bytes retain format/role notes. All 98,462 unknown bytes retain explicit boundary uncertainty; they were not decoded or promoted to classified source.

The complete remaining frozen source was read, including scattered one-instruction fragments and their callers/continuations. Added 217 functional anchors for event decisions, camera/raster calculations, OAM composition/sorting, collision extents, dialogue, motion, input, banking and interrupt/reset paths. There are now 1,547 named instruction/control boundaries. Shared coordinate, velocity, controller, palette, dialogue and transfer fields use consistent exact-address symbols. Known fixed-bank calls and the established PRG12/13 paired context now name their targets. Existing code commentary was preserved; old text notes were corrected because the dialogue consumer is now identified at PRG14 $CC24/$CC90.

Full-scope assessment: the intact 1,305-entry scaffold has no pending entries, missing summaries or missing source links; its 947 clipped functional-unit records are reviewed. No address-only generated region labels remain. Functional notes distinguish reconstructed mechanics from unresolved game identities and retain explicit explanations around unknown gaps. Earlier valid review was reused; no cosmetic whole-source rewrite was performed. Newly affected shared aliases and cross-bank call references were checked against byte-identical assembly. TerrainMaterialPair remains an explicit alternate RAM alias for the earlier terrain consumers; new pair-control consumers name the same address ActorOpponentDistance.

Significant findings include a concrete dialogue-directory consumer, duration/frame script layout, four-array sprite part records, directional collision extent records, three-axis fixed-point integration, descending render-order sort and raster segment plans. Unresolved event/action identities, unknown decision/control handlers and partial interrupt/startup paths are documented in uncertainties.md. The bank-call restore sequence at $F8A8 reads rather than restores the popped low pointer byte; comments preserve this behavior without proposing a ROM change.

Fresh final verify passed: ok=true, byte_identical=true. ROM SHA-256 remains 62fbd4f140be7820bcad6ed76dab345d20d5acf6b1974bd5490360c501d89428. Source hashes: game.asm 186c7d60483f422242bd693ee135741fbe707549c405f4f4b0a191c3c7c1a345; symbols.inc 6585a3447659ad941b57fb362b88a0e2107ce1b71aa7d95e1a2754f8d9545a40. reading-after.asm was refreshed after final edits. Final editorial audit remains pending as required; this is the current-source readability gate, not final archive acceptance.

No deferred classified readability ranges remain. analysis/commentary/remaining-code-ranges.json is empty; continuation-original-ranges.json and interrupted-handoff.md preserve the original frontier and interruption record. Before/ and the pre-continuation maintained source/review snapshots are preserved. Frozen phase1 state and baseline map compare equal to analysis/state.json and maps/current.json. Structural classification remains 163,698 / 262,160 bytes (62.44%), independently of readability. No toolkit edits, cleanup/deletion, archive, publication or redirect were performed. No toolkit issues were found.

## Round 002 current-source reconciliation

Input checkpoint: pass-002, 200,049/262,160 classified (76.31%), 62,111 unknown. Output checkpoint remains pass-002 with the same state/map and classification. Current-source readability is complete; no classified ranges remain pending. This is separate from whole-ROM classification and final editorial acceptance.

The entire prior commentary, maintained source, symbols, review credit, frozen before/ and baseline references are preserved intact under analysis/round-002/commentary-prior/. Because the map changed, documented commentary.py prepare created a fresh verified pass-002 baseline. Reconciliation reused exact prior classified blocks by physical boundaries and retained all 1,568 prior labels; it did not copy stale generated assembly over maintained source. Newly classified ranges replaced only former unknown emission. The fresh scaffold has 1,816 entries and 1,339 reviewed functional units; all entries have summaries and valid current source links. No address-only generated region labels remain.

Added scope: 2,088 instructions/4,808 Code bytes and 31,543 Data bytes in 373 sections. The full new listing, including one-instruction continuations and state stubs, was read against the preserved context and structural consumer evidence. Added 164 functional explanations and 67 descriptive ABI aliases while retaining old public labels. Full covered scope is now 23,541 Code, 33,033 Data, 12,403 Text and 131,072 CHR bytes. All 62,111 unknown bytes retain honest boundary notes; no unknown bytes were decoded or structurally promoted by commentary.

Examples: sound fractional-pitch/hold commands, period/header/handler arrays and encoded payload; complete sprite directory/frame/count-array formats; selection-cursor state, controller wrapping and blink logic; summary maximum/minimum-group calculations; packed-decimal subtraction and random-threshold scanning; ending script/frame wrappers and result identity permutations; PPU fill/setup, fixed API entries and arithmetic helpers. Exact pose, award, sound and actor identities remain ordinary tentative prose. New source comments explain constraints and algorithms rather than claiming natural selection.

Affected prior inconsistencies were reconciled: the threshold scanner and sound command table are no longer described as entirely unclassified; connected dialogue controls are now described with their numeric insertion streams; Random_step's X=$3B indexed accesses name the random-state base instead of suggesting controller indices. The exact F8A8 low-pointer restore discrepancy is retained. Source assessment corrected over-specific motion wording and checked all carried labels and current scaffold identities. Static result calls with unresolved lower slots retain their numeric CPU targets.

Lead outcome: existing R002-RETURN-CONTEXT remains redirect-needed for C0B4/C033/C0AE return/bank contracts and actual lower-bank context at result-local calls. Commentary introduced no structural lead rejection, exhaustion or new reachability claim. No runtime probes were needed; saved bounded consumer evidence was sufficient for mechanical naming. See uncertainties.md and analysis/round-002/commentary-assessment.json.

Fresh final verification: commentary.py verify returned ok=true, byte_identical=true. Source SHA-256: game.asm 524059a37828daff715e9d59c88c8eb8f8de7654f39708e7a983bed3be161fcf; symbols.inc b3926af4856bf76452f80a87c41b154fe02c276e210519194553c6ac1446d02d. ROM SHA-256 remains 62fbd4f140be7820bcad6ed76dab345d20d5acf6b1974bd5490360c501d89428. commentary.py read refreshed reading-after.asm after final source edits. Final editorial_audit remains pending; audit was not invoked. No toolkit issues, toolkit edits, deletion, cleanup, archive, publication or redirect were performed. Everything remains local.

## Round 003 commentary — in progress, batch01 checkpoint

Current phase is commentary, not redirect. Pass-003 remains 262,142/262,160 classified (99.99%), with 18 genuinely unknown bytes. Current-source readability is NOT complete. Previous round completion paragraphs above describe their historical checkpoints only.

Preserved the entire previous commentary uniquely at analysis/round-003/commentary-prior/. Documented prepare created a fresh verified pass-003 baseline; physical exact-block reconciliation carried valid source, symbols, review and prose. All 2,248 prior labels survive. Baseline/state match maps/current.json and analysis/state.json. The complete new frontier has 803 sections, 38,962 Code and 23,131 Data bytes.

Batch01 reviewed all newly classified bytes in physical banks 0 and 2: 23 sections, 789 Code and 6,447 Data bytes. New explanations/names cover the sound-channel wrapper, event resource directories, reverse attribute quadrant merge, terrain masks, direct PPU background copying, control-stream row preparation, and player-label text formats. Shared established fields are reused; background copy scratch has scoped names. Existing event-init prose now correctly states that mirroring preserves lower PRG, and the former unclassified eight-byte transfer continuation is explained. Data consumer references, primary raw patterns and neighboring maintained code were inspected; unresolved record domains/game identities remain explicit.

EXACT REMAINING WORK: analysis/round-003/commentary-remaining-ranges.json contains all 780 pending half-open physical intervals (offset + length), 38,173 Code and 16,684 Data bytes. Resume at physical bank 3; then banks 6/7/8/9/11/12/13/14/15. commentary-frontier.json is the complete ledger with reviewed/pending status. commentary-affected-prose.json queues 15 stale prior dependency notes for reconciliation as their new bodies are reviewed. This is a same-phase continuation; no partial-batch success or redirect readiness is claimed.

Fresh batch01 verify succeeded (ok=true, byte_identical=true), and read refreshed reading-after.asm. Source hashes and pending per-bank counts are in analysis/round-003/commentary-assessment.json. No structural promotion, runtime experiment, toolkit edits/issues, cleanup, deletion, publication or final audit. Final editorial_audit remains pending. Critical sparse/table/flag/FA53 context corrections remain authoritative in analysis/redirect/r002-a/contracts.md and round-003-disassembly-handoff.md; their pending source must be reviewed before commentary can finish.

## Round003 commentary continuation — batches02/03, incomplete

Same-phase commentary resumed without prepare/reconciliation. Classified count remains262142/262160,18 unknown. Readability remains incomplete; redirect and final editorial audit have not run.

Recovered interrupted bank3 source edits without rerunning the historical source-writing script, read its new bodies and maintained consumers, corrected prose/symbols and recorded60 sections (1326Code+4525Data) reviewed. Concrete fixes include true2726/2746 move-name destinations, retained nine-tile marker length, height/depth fields, choice layout fields and mode5 selection. Four prior dependency comments reconciled. Reviewed bank11 ending actor mechanics across68 sections (1178Code+995Data): complete slot update, state initialization/target comparisons, partner placement, nested FE/FF frame-countdown interpreter, motion records, presets and exact local integration. Game pose identities and full internal animation-directory domains remain explicit uncertainties; unknownB8FC bytes remain separate.

Cumulative newly reviewed151/803 sections=3293Code+11967Data, preserving older valid credit. EXACT remaining652 ranges=35669Code+11164Data in analysis/round-003/commentary-remaining-ranges.json; complete ledger commentary-frontier.json,11 pending stale dependency notes commentary-affected-prose.json. Resume bank6 then7/8/9/12/13/14/15; bank11 is complete. Compact handoff analysis/round-003-commentary-handoff.md and machine assessment commentary-assessment.json agree. This is a context-limited same-phase checkpoint, not a successful readability handoff.

Fresh batch03 verify succeeded (ok=true,byte_identical=true); read refreshed. Source hashes game.asm226439d8772e1647951991fac1eda3441a6d23781941ff46869d1d9bf7377f4b/symbols.inc065599a943fb68a3fedbe0c773f2d341cf598e137bfbd47fed648f7df9fc6598. ROM hash unchanged. No toolkit edits, map/state classification changes, runtime probes, final audit, redirect, cleanup/deletion, archive or publication.

## Round003 commentary batch04 — same phase incomplete

Batch04 reviewed20 sections=1704Code+1722Data. Source explains paired action selection/confirmation, input state choices, contact profiles, local meter arithmetic, command and animation containers, state initializer/update directories, thirty parallel sequence directories, and linked bank7 scaling/sequence/facing/meter helpers. Names stay scoped to pair6 CPU execution [6,7,14,15]; physical bank7 helpers were read independently, not blanket credited. Concrete encoded quirks:81D7 side table load's flags are overwritten by LDY before BMI (negative table values do not cause that return);815C helper clears067C twice and leaves067D as encoded;A62F facing compare biases partner X by its slot index. Unresolved game-stat/action identities are documented mechanically. Prior animation note51211 reconciled;10 dependency notes remain pending.

Cumulative171/803 newly reviewed sections;632 pending (33965Code+9442Data). Exact remaining physical ranges in analysis/round-003/commentary-remaining-ranges.json. Banks0/2/3/11 complete; first pendingPRG6$8C38. Valid older review credit preserved. Fresh verify succeeded byte-identical; reading copy refreshed after checkpoint. No map/state/ROM/toolkit changes, redirect, final audit or publication.

## Round003 commentary batch05 — same phase incomplete

Batch05 reviewed62 sections=2379Code+1216Data: all30 action-sequence duration/direction/function records and their209 distinct per-record indirect entries, shared partner-placement helpers and directional velocity columns. Read every handler body and fixed CHR consumer. Labels describe placement, motion, sound, ground-expiry, action scaling, auxiliary-slot ownership and pending-state changes; game move identities remain unresolved. Correct exact helper contracts:9553 SETS event bit04;955C CLEARS it. C006 reloads CHR registers2..5;061A is register4's bank (13), not palette. Sparse8B32/8BF4 handler spans include animation payload holes, not dense pointer tables. Earlier batch04 comments and review corrected accordingly.

Cumulative233/803 newly reviewed sections, pending570=31586Code+8226Data. Bank6 now only two initializer ranges52296..53502 and53503..54743 pending. Exact remaining ranges, assessment and compact handoff synchronized;10affected dependency notes pending. Fresh verify byte-identical; reading refreshed after checkpoint. Classification stays262142/262160 with18unknown. No final audit/redirect/toolkit/ROM/map changes or publication.

## Round003 commentary batch06 — bank6 complete, phase incomplete

Batch06 reviewed the final2 bank6 regions2446Code bytes: full sparse player-state initializer families8C38..90EE and90EF..95C7. Read all valid initializer entries and linked bank7 update consumers. Names/comments explain directional speed columns and parameter adjustment, meter contest/paired placement, sound/CHR setup, signed velocity/height reactions, auxiliary pending states and bounded60..7D sequence initialization. Understood bank7 consumers received entry names/purpose comments, but their still-pending regions were NOT credited. The isolated90EE byte stays unknown. State IDs and arithmetic are exact; game move/stat identities remain unresolved.

Cumulative235/803 reviewed frontier sections=9822Code+14905Data; pending568=29140Code+8226Data. Banks0/2/3/6/11 now complete; begin bank7 exact pending59169..59174. Additional27concrete stale continuation comments added to affected-prose queue;37pending,5reconciled. Exact frontier, assessment and same-phase handoff synchronized. Fresh verify passed byte-identical and reading refreshed. Classification stays262142/262160,18unknown. No final audit/redirect/structural/map/ROM/toolkit change or publication.

## Round003 commentary batch07/08 — bank7 movement and paired updates, incomplete

Reviewed11sections943Code+82Data throughAC65: constrained movement/depth-indexed boundary columns and paired contest/action/recovery/command/jump updates, with mechanical body/branch/RAM names. Corrected result19 to player-separation rejection and documented predictive movement restoration, including unsaved depth high. Contest countdown modifies actor frame; fixed motion integrates all coordinates.

Cumulative246/803reviewed=10765Code+14987Data; remaining557=28197Code+8144Data. Exact first pending60544..60558 ($AC70);37stale prose notes still pending. Frontier/assessment/handoff synchronized. Fresh verify byte-identical and reading refreshed. Same commentary phase; no final audit/redirect/map/state/ROM/toolkit change or publication.

## Round003 commentary batch09 — auxiliary actor groups and launch mechanics, incomplete

Reviewed22sections978Code+126Data: groupsA/B/C transitions, initializer/update directories, player-following streams, activation countdown, bouncing actor, paired lift/follower and actor2 launch quotient calculation. GroupC delay overlaps its animation duration byte. Launch helper writes actor2 fields but final integration retains incoming X. Corrected obsolete groupB unclassified prose;36affected notes remain pending.

Cumulative268/803reviewed=11743Code+15113Data; remaining535=27219Code+8018Data. Exact first pending61819..61833 ($B16B);36stale prose notes still pending. Frontier/assessment/handoff synchronized. Fresh verify byte-identical and reading refreshed. Same commentary phase; no final audit/redirect/map/state/ROM/toolkit change or publication.

## Round003 commentary batch10/11 — bank7 complete, phase incomplete

Reviewed27sections2418Code+420Data: groupsD/E/F initializers/update dispatch, charge/outcome arithmetic, trajectory/landing/input adjustment, animation containers, camera retirement, deterministic/random summaries and finish/timeout continuations. Reviewed bodies and consumers, not entry comments alone. Corrected old summary sums to five disjoint groups bounded by all six start/end values; corrected stale empty-handler/random-selection prose. GroupD deficit is cleared before adding2; computed actor2 launch integrates incomingX=0; exact quirks retained. Significant mechanical limitations are in uncertainties.md.

This worker batches07..11 reviewed60sections4339Code+628Data, completing bank7. Cumulative295/803reviewed=14161Code+15533Data; remaining508=24801Code+7598Data. Banks0/2/3/6/7/11 complete; start bank8 physical65606..66268, then9/12/13/14/15.34affected-prose notes pending,8reconciled. Exact frontier/remaining/assessment/handoff synchronized. Fresh verify byte-identical, reading refreshed and inspected. Source game.asm7a231cd34c8499ad9d426b8e4e80c3a90a189d18070af82d8a6dd1225e2c7cc4;symbols.inc81a80732e600c353c25a794eb25eb6f0484a75aee2019a061969b111a8618383. Classification remains262142/262160,18unknown. Same-phase context-limited interruption; no final audit/redirect/map/state/ROM/toolkit change or publication.

## Round003 commentary batch12 — bank8 started, phase incomplete

Reviewed9sections702Code+902Data: collision graphics/state directories and extent records, complete articulated actor-chain spacing/feedback, phase centering/spread, signed8.8 vector geometry and frame selection, plus two-state follower installation/placement/animation. Read fixed collision consumer and caller phase setup; preserved mechanical uncertainty about event identity. Follower placement uses source X low bit7 and deliberately does not propagate position carry/borrow. Chain phase spread writes actors2..7; frame generation includes actor8. Reconciled stale67271 continuation prose.

Cumulative304/803reviewed=14863Code+16435Data; remaining499=24099Code+6696Data. Exact remaining/frontier/assessment synchronized;33stale prose dependencies pending. Next physical67529..67549 (bank8), then9/12/13/14/15. Fresh verify ok/byte_identical=true and reading copy refreshed/inspected. Source game.asm6fdfc90008192009148e18c440c3923913a7f7fdfd1947146ba99379e2f029ab;symbols.incbf70c796966b3f00f2241e760bb49a7b452de5059d6df96eac708cb4112fbe35. Same commentary phase incomplete; classification262142/262160,18unknown unchanged. No structural/map/state/ROM/toolkit edits, runtime probes, audit, redirect, archive/deletion/publication.

## Round003 commentary batch13 — attached/tracking actors, phase incomplete

Reviewed17sections666Code+123Data through8B7C: attached-actor state initialization, player-relative low-byte placement,48-tick transition and height updates; paired tracking actors, random16-bit delay, opposite-player control/input gate, chase/crossing/idle paths and complete animation consumers. Exact no-carry placement and page-zero enqueue mechanics retained. Named state/animation directories and shared field aliases. Pointer-shaped animation cells that point into following code are explicitly outside the established stream domain. Fixed input-counter consumer was read to reconcile the gate's return behavior. Game identities remain unresolved.

Cumulative321/803reviewed=15529Code+16558Data; remaining482=23433Code+6573Data. Next physical68503..68517 bank8;33stale dependency notes pending. Exact frontier/remaining/assessment synchronized. Fresh verify byte-identical and reading refreshed/inspected. Source game.asma989ff4850e5d43cf64bebb08ab772a6dee8c7d773a2107c5952ddfe6681e7c2;symbols.inc65facc14a76cfa59e7ba28ea4255f6ddca3635da6def1b06bbd41d2cc9bee296. Classification262142/262160,18unknown unchanged. Same-phase incomplete; no audit/redirect/structural/map/state/ROM/toolkit changes or publication.

## Round003 commentary batch14 — auxiliary states and chain controls, incomplete

Reviewed6sections510Code+28Data. Auxiliary slots10/11 have three initializer/update states: hidden, random launch/moving animation, rest/possible respawn; complete animation consumers and table domains read. Named chain phase accumulator, override decay, bound/release branches and actor8 motion-to-primary-velocity conversion. Preserve byte-sum decay test, positive override-high increment, state2 origin freeze and horizontal clamp clearing height fraction. The actor8 saved height pair is fraction/low, not low/high. Verification first caught an incorrect alias at69023; repaired it and fresh verify passed byte-identically; reading copy refreshed and inspected.

Cumulative327/803reviewed=16039Code+16586Data; remaining476=22923Code+6545Data. Next physical69230..69257;33stale dependency notes pending. Exact ledgers synchronized. Classification262142/262160,18unknown unchanged. Same commentary phase incomplete; no audit/redirect/structural/map/state/ROM/toolkit change or publication.

## Round003 commentary batch15 — primary/secondary initialization, incomplete

Reviewed18sections760Code+158Data: input recovery selection, camera retirement and frames, slot11 pose copy, all23 primary state initializers and directories, decision parameter columns/consumer, seven-state chain actor group, five-state secondary group, and two-state special call-initializer/update dispatch. Read fixed input/scaling helpers and bank9 count-to-velocity consumer. Preserved isolated928ARTS and table boundaries. Repeated-state comparison controls cursor restoration only; backward velocity is installed on both paths. Slot11 copy enqueues incoming X and retains fractions/depth high. Secondary positive launch retains fractions.

Cumulative345/803reviewed=16799Code+16744Data; remaining458=22163Code+6387Data. Next physical70333..70359;33stale dependency notes pending. Exact ledgers synchronized. Fresh verify byte-identical and reading refreshed/inspected. Classification262142/262160,18unknown unchanged. Same commentary phase incomplete; no audit/redirect/structural/map/state/ROM/toolkit change or publication.

## Round003 commentary batch16 — inline actors and ground timing, incomplete

Reviewed12sections166Code+28Data: two inline actor groups, shared transition installer, initializers, animation directories/streams and unsigned camera retirement. Corrected prior dispatch/inline directory prose and ground-motion timing: moving paths bypass cursor reload; zero-speed path resets it. The transition installer saves primary cursor without X indexing. Read fixed interpreter and both state consumers; stream completion alone does not retire the inline actors.

This worker batches14..16 reviewed36sections1436Code+214Data. Cumulative357/803reviewed=16965Code+16772Data; remaining446=21997Code+6359Data. Next physical70636..70880;33stale dependency notes pending. Exact ledgers synchronized. Fresh verify byte-identical and reading refreshed/inspected. Source game.asmb251d90d9bc2948ca131899ca5bac2177a0c327f939419853dbd81ea7c1ceb3f;symbols.inc7d9c31d7497989ed18ea97756a22cb9db07912cdc658131b3c06e57caa2677d1. Classification262142/262160,18unknown unchanged. Same-phase context-limited interruption; no audit/redirect/structural/map/state/ROM/toolkit change or publication.

## Round003 commentary batch17 — incomplete

Reviewed12sections526Code+10Data: primary chain launch/endpoint, identity height record, temporary air steering and terrain landing continuations through9723. Reconciled stale96D6 unclassified-tail prose. Four-byte94D0 frame data has a fifth allowed index reading code opcodeAD; reachability unresolved. All exact mechanics and remaining meanings are explained in source. Cumulative369/803reviewed; pending434=21471Code+6349Data; 32affected prose notes pending. Fresh verify byte-identical, read refreshed/inspected. Continue SAME phase at71535 ($975F); no audit/redirect. See analysis/round-003/commentary-batch17-handoff.md.

## Round003 commentary batch18 — incomplete

Reviewed13sections274Code+199Data: primary chain launch/endpoint, identity height record, temporary air steering and terrain landing continuations through9723. Reconciled stale96D6 unclassified-tail prose. Four-byte94D0 frame data has a fifth allowed index reading code opcodeAD; reachability unresolved. All exact mechanics and remaining meanings are explained in source. Cumulative382/803reviewed; pending421=21197Code+6150Data; 32affected prose notes pending. Fresh verify byte-identical, read refreshed/inspected. Continue SAME phase at72592 ($9B80); no audit/redirect. See analysis/round-003/commentary-batch18-handoff.md.

## Round003 commentary batch19 — bank8 complete, phase incomplete

Reviewed4sections885Code+112Data:28-state arena initializers/directories, arena resource/delay/mode fields and per-entry mechanical notes; bank9 consumers read for evidence only. This worker batches17..19 reviewed29sections1685Code+321Data, completing bank8. Facing9E46 retains partner-index bias; state20 nonzeroX writes fixedactor1;0513 pending-slot correction from batch18 preserved. Cumulative386/803reviewed; pending417=20312Code+6038Data. Banks0/2/3/6/7/8/11 complete. 32affected notes pending. Fresh byte-identical verify and read refreshed/inspected. Continue SAME phase at73751 ($A007) in bank9, then12/13/14/15. Exact handoff analysis/round-003/commentary-batch19-handoff.md. No audit/redirect/structural change.

## Round003 commentary batch20 — bank9 contact/animation, incomplete

Reviewed18sections308Code+234Data: input returns, pair reactions and parameter-dependent costs,28-state animation directory/streams, parallel velocity/frame data, clamp/pull and resource-underflow continuations. Clamp overwrites scratch18; pair-reaction post-clamp tests use its horizontal-boundary flag. Resource cost wraps low byte of twice scaled result+$30; delay decreases only on zero-integer underflow. Reconciled two stale reaction/clamp notes. Cumulative404/803reviewed; pending399=20004Code+5804Data;30affected notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. Continue SAME phase at75154 ($A582); no audit/redirect. Exact handoff analysis/round-003/commentary-batch20-handoff.md.

## Round003 commentary batch21 — arena updates, incomplete

Reviewed6sections1037Code: complete arena state3..27 updates throughAA92, independent entry/branch labels, parameter and comparison-queue symbols, initializer targets. State5 underflow stores sound-wrapper return A=pair identity4; subsequent tests can override pending state. State12 completion overrides underflow pending25 with2/delay160. Frame transitions queue contacts; countdown uses parameter0359; state25 blink and state27 unclamped integration retained. Physical76321/AA11 remains unknown. This worker batches20/21 reviewed24sections1345Code+234Data. Cumulative410/803reviewed; pending393=18967Code+5804Data;30affected notes pending. Fresh byte-identical verify and reading refreshed/inspected. Continue SAME phase at76478 ($AAAE), then9/12/13/14/15. Exact handoff analysis/round-003/commentary-batch21-handoff.md; no audit/redirect.

## Round003 commentary batch22 — arena input, incomplete

Reviewed12sections49Code+7Data: eligible six-state list, landing counter mask80, action chooser mask10, return priorities and direct state/frame changes on held02/release. Fixed consume-counter body read. Cumulative422/803reviewed; pending381=18918Code+5797Data;30affected prose pending. Fresh byte-identical verify, reading refreshed/inspected. Continue SAME phase at76830 ($AC0E); no audit/redirect. See commentary-batch22-handoff.md.

## Round003 commentary batch23 — arena contact effects, incomplete

Reviewed18sections304Code+26Data: contact arbitration continuations, parameter profiles, two auxiliary allocation/copy helpers, slot/height lookup columns. Named066A contact flags and separate hit-slot scratch18. Helper inputs/outputs, state priorities, threshold wrap and unchecked second-slot allocation documented; nibble>3 reachability unresolved. This worker batches22/23 reviewed30sections353Code+33Data. Cumulative440/803reviewed; pending363=18614Code+5771Data;30affected prose pending. Fresh byte-identical verify, reading refreshed/inspected. Continue SAME phase at77679 ($AF5F), then bank9/12/13/14/15. See commentary-batch23-handoff.md; no audit/redirect.

## Round003 commentary batch24 — action initializers, incomplete

Reviewed4sections677Code+112Data: all28 action initializers, directories and state1/2 updates. Shared arc left-shifts16bit velocity then uses shifted high; signed count clamps, zero-linked state11, low-byte-only height shifts, current-camera launch and cursor-preserving temporary states explained. Primary updates B436..B72D read for evidence, not credited. Cumulative444/803reviewed; pending359=17937Code+5659Data;30affected prose pending. Fresh byte-identical verify, reading refreshed/inspected. Continue SAME phase at78443 ($B25B); no audit/redirect. See commentary-batch24-handoff.md. No toolkit issues found.

## Round003 commentary batch25 — action updates, incomplete

Reviewed3sections737Code: complete action-family updates throughB72D, descriptive branches/fields and precise wrap/landing/link/countdown/blink/cycle behavior. State7 velocityFFFF only on animationwrap; state18 height HIGH landing differs from other signed LOW tests; lift/recovery omit timer increments. Cumulative447/803reviewed; pending356=17200Code+5659Data;30affected prose pending. Fresh byte-identical verify, reading refreshed/inspected. Continue SAME phase at78443 ($B25B); no audit/redirect. See commentary-batch25-handoff.md. No toolkit issues found.

## Round003 commentary batch26 — bank9 complete, phase incomplete

Reviewed26sections985Code+542Data:15-state auxiliary family, sparse main and dense auxiliary animation containers, pose/input/terrain columns, contact and summary tails. Auxiliary state9 encoded self-loop, depth-selected primary versus originating contact slot, selective drawing/timer omissions and two-edge terrain classification documented. This worker batches24/25/26 reviewed33sections2399Code+654Data, completing bank9. Cumulative473/803reviewed; pending330=16215Code+5117Data;30affected prose pending. Banks0/2/3/6/7/8/9/11 complete. Fresh byte-identical verify, reading refreshed/inspected. Continue SAME phase at bank12physical98480 ($80A0), then12/13/14/15. See commentary-batch26-handoff.md. No audit/redirect/structural changes; no toolkit issues found.

## Round003 commentary batch27 — incomplete

Reviewed18sections486Code+31Data: bank12 event/ending setup, waits, skip/actor staging, tile-row/dialogue columns, mode continuation words and ending dispatcher. C146 returns Y19: following81DA writes only value19 at0396+19; blink counterFF yields17toggles, and0504 is pending state6. Repaired3stale prose notes. Cumulative491/803reviewed; pending312=15729Code+5086Data;27affected notes pending. Fresh byte-identical verify and reading refreshed/inspected. Continue SAME phase at99485 ($848D), then remaining12/13/14/15. Exact handoff commentary-batch27-handoff.md; no audit/redirect/structural edits.

## Round003 commentary batch28 — incomplete

Reviewed9sections716Code+48Data: complete ending handlers, numeric commit/feature/variant actions and cost/group-width/action/cap tables.8578BEQ always taken; final timer0 wraps256ticks; random fallback X+6 and backward groupBase-index<5 test preserved; cap table20bytes ends887F. Read primary consumers, corrected1stale continuation note and connected inventory summaries. Cumulative500/803reviewed; pending303=15013Code+5038Data;26affected notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. Continue SAME phase at100526 ($889E), then12/13/14/15; no audit/redirect. See commentary-batch28-handoff.md.

## Round003 commentary batch29 — incomplete

Reviewed8sections234Code+16Data: decision continuation selection, complete eight-action dispatch/handlers, page category and return tails. Reconciled2stale notes. Connected333-byte decision payload physically subdivided/named in source;89CDloads world-XHIGH for all callers, not callerflags. First local misplaced label caught/corrected by byte verification before final fresh success. This worker28/29reviewed17sections950Code+64Data. Cumulative508/803reviewed; pending295=14779Code+5022Data;24affected notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. SAME-phase context interruption; resume101405 ($8C0D), then12/13/14/15. Exact commentary-batch29-handoff.md. No audit/redirect.

## Round003 commentary batch30 — incomplete

Reviewed4sections625Code+273Data: actor0 pair-choice state machine, all handlers, forward windows and connected dispatch/lookup/threshold/response records. F4AD restoresAfromX;8CEA skips frame load,8F54root points to actual directory8F56. Cumulative512/803; pending291=14154Code+4749Data;24affected notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. Resume102314 CPU8F9A, then12/13/14/15. Exact commentary-batch30-handoff.md; SAME phase, not success.

## Round003 commentary batch31 — incomplete

Reviewed4sections214Code+59Data: actor0 timed pulse choice sequence, complete handlers and threshold/duration records. Negative dispatch guard self-spins; state1 gates initial96-tick delay, repeated state11 spacing decreases5to2, then independent finaldelay. Cumulative516/803; pending287=13940Code+4690Data;24affected notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. Resume102735 CPU913F, then12/13/14/15. Exact commentary-batch31-handoff.md; SAME phase, not success.

## Round003 commentary batch32 — incomplete

Reviewed13sections861Code+173Data: full range-decision selection/ten handlers/abort and motion helpers/data. Reconciled2stale notes. Dispatch malformed-choice guards self-spin; choice0 CMP20 testsA2; distance scan starts at opposite actor index. This worker31/32 reviewed17sections1075Code+232Data. Cumulative529/803; pending274=13079Code+4517Data;22affected notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. Resume104078 CPU967E, then12/13/14/15. Exact commentary-batch32-handoff.md; SAME phase, not success.

## Round003 commentary batch33 — incomplete

Reviewed27sections782Code+395Data: complete pair-control family,14handlers, guards/target/direction helpers and connected response/threshold data. Reconciled5stale notes. Parameterbands0..2; distanceFF reads following opcodeA5 and reachesband4 beyond the three-distance directory domain. Both moving/still draws clearage. Cumulative556/803; pending247=12297Code+4122Data;17affected notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. Resume105678 CPU9CBE, then12/13/14/15. Exact commentary-batch33-handoff.md; SAME phase, not success.

## Round003 commentary batch34 — bank12 complete, phase incomplete

Reviewed4sections628Code+80Data: event actor-range clear/skip and all layout initializers. Correct physical roles:03F1depth,0461graphics set. State24handler word crosses physicalbank boundary into13/CPUA000. This worker33/34 reviewed31sections1410Code+475Data; cumulative560/803, pending243=11669Code+4042Data;17affected prose notes pending. Banks0/2/3/6/7/8/9/11/12complete. Fresh byte-identical verify/read refreshed and inspected. Resume106540 CPUA01C, then13/14/15. Exact commentary-batch34-handoff.md; SAME phase, not success.

## Round003 commentary batch35 — incomplete

Reviewed10sections101Code+5Data: first bank13 scripted states, event-pose frames and shared terminal/counter tails. Counter64 overwritten, old-pair frame on expiry, FF terminal preserves frame; physical-bank13 directory alias replaces stale bank9 name. Reconciled2stale notes. Cumulative570/803; pending233=11568Code+4037Data;15affected prose notes pending. Fresh byte-identical verify and refreshed/inspected reading copy. Resume106736 CPUA0E0, then13/14/15. Exact commentary-batch35-handoff.md; SAME phase, not success.

## Round003 commentary batch36 — incomplete

Reviewed12sections327Code+30Data: coupled placements, low-byte distance gates, alternate event frames/state offsets and finish-phase selection; signed-step sign-extension branches. Height high/fractions preserved by placement, depth high also retained by three-back copy. First verification caught misplaced second motion label; repaired and fresh byte-identical verify/read passed and inspected. Cumulative582/803; pending221=11241Code+4007Data;15affected prose notes pending. Resume107158 CPUA286, then13/14/15. Exact commentary-batch36-handoff.md; SAME phase, not success.

## Round003 commentary batch37 — incomplete

Reviewed12sections222Code+171Data: numeric digit rendering, selector/event pair, previous-actor clone/pending copy, unfinished-player phase and complete first-family duration directory/streams/frame table. Decimal value100..255 is unclamped; adjacent frame writes follow enqueue. Added descriptive first-family state/tick names. This worker35..37 reviewed34sections650Code+206Data. Cumulative594/803; pending209=11019Code+3836Data;15affected prose notes pending. Fresh byte-identical verify/read refreshed and inspected. Resume107752 CPUA4D8, then13/14/15. Exact commentary-batch37-handoff.md; SAME phase, not success.

## Round003 commentary batch38 — incomplete

Reviewed6sections378Code+122Data: complete three-actor result-scene family, all six handlers and duration/frame/motion data. State3 dialogue zero enters random gate; state4 transitions5 after FF; gravity updates heightLOW only and leftward exit subtracts0.75. Cumulative600/803; pending203=10641Code+3714Data;15affected prose pending. Fresh byte-identical verify/read refreshed and inspected after correcting data origins. Resume108252 CPUA6CC, then13/14/15. Exact commentary-batch38-handoff.md; SAME phase incomplete.

## Round003 commentary batch39 — incomplete

Reviewed4sections225Code+341Data: result-board name/caption writer and highlight attribute transfers with all consumers/data. Highlight strict threshold and short-record overread mechanics explained. Corrected batch38 state0 pointerFF (interpreter bypassed). This worker38..39 reviewed10sections603Code+463Data. Cumulative604/803; pending199=10416Code+3373Data;15affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Resume108826 CPUA90A, reconcile108818 affected prose, then13/14/15. Exact commentary-batch39-handoff.md; SAME phase incomplete.

## Round003 commentary batch40 — incomplete

Reviewed3sections30Code+88Data and reconciled108818 stale prose: mode selection and complete connected threshold/response data. Incoming28/29 random-scan contract unresolved (caller loads2A/2B, helper reads28/29); exact mechanics and uncertainty explained in source. This worker38..40 reviewed13sections633Code+551Data,1affected prose repaired. Cumulative607/803; pending196=10386Code+3285Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Resume109152 CPUAA50, then13/14/15. Exact commentary-batch40-handoff.md; SAME phase incomplete.

## Round003 commentary batch41 — incomplete

Reviewed5sections42Code+47Data: camera return, ascending sequence (consumer unresolved), mode camera override/policy, CHR bank/duration tables. Positive policy selects actor position; negative holds target, zero uses midpoint. Index is unchecked. Cumulative612/803; pending191=10344Code+3238Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Resume109667 CPUAC53, then13/14/15. Exact commentary-batch41-handoff.md; SAME phase incomplete.

## Round003 commentary batch42 — incomplete

Reviewed5sections127Code+252Data: projection offsets, interleaved actor parameter loader/five-group records, event3 roster mode lookup and columns. Indices unchecked; callers restore X0/1 after lookup for even/odd destinations. Raw value purposes remain uncertain. Cumulative617/803; pending186=10217Code+2986Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Resume110266 CPUAEAA, then13/14/15. Exact commentary-batch42-handoff.md; SAME phase incomplete.

## Round003 commentary batch43 — incomplete

Reviewed5sections983Code+108Data: complete five-event actor initialization, actor count/graphics/inline directories and raster limits. Persistent roster fields,16-slot resets and all five placement handlers named/explained; raw event4 seeds have no invented16-bit units. This worker41..43 reviewed15sections1152Code+407Data. Cumulative622/803; pending181=9234Code+2878Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Context boundary interruption; resume111403 CPUB31B, then13/14/15. Exact commentary-batch43-handoff.md; SAME phase incomplete.

## Round003 commentary batch44 — incomplete

Reviewed4sections101Code+168Data: alternating-slot camera-page spawner and paired-slot seed continuation, all connected directories/records. Pair completion requires2successful spawns; skipped gates retry. Cumulative626/803; pending177=9133Code+2710Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected after repairing CPU table aliases. Resume111748 CPUB474, then13/14/15. Exact commentary-batch44-handoff.md; SAME phase incomplete.

## Round003 commentary batch45 — incomplete

Reviewed4sections295Code+9Data: roster state/load helpers, graphics/depth seeds and randomized candidate scoring. Candidate return19 is winner ordinal; return18 reads original X+3 independently. Cumulative630/803; pending173=8838Code+2701Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected after repairing graphics alias and unrelated accidental frame replacements. Resume112052 CPUB5A4, then13/14/15. Exact commentary-batch45-handoff.md; SAME phase incomplete.

## Round003 commentary batch46 — incomplete

Reviewed2sections290Code+16Data: roster scene initialization/reset helpers and eight-action inline input directory. Reused existing RAM names for projection/scene transfer/event type. This worker44..46 reviewed10sections686Code+193Data. Cumulative632/803; pending171=8548Code+2685Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected after correcting symbol spellings. Context boundary interruption; resume112358 CPUB6D6, then13/14/15. Exact commentary-batch46-handoff.md; SAME phase incomplete.

## Round003 commentary batch47 — incomplete

Reviewed2sections238Code+8Data: group confirm/automatic fill, cancel, movement and input priority/controller scanner. Cumulative634/803; pending169=8310Code+2677Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected after restoring .org. Resume112604 CPUB7CC then13/14/15; exact batch47 handoff. SAME phase incomplete.

## Round003 commentary batch48 — incomplete

Reviewed6sections286Code+9Data: choices, dialogue continuations and route preview/table families; unexplained boundary bytes remain honest. Repaired adjacent false return-only input-handler claim. Worker47/48 reviewed8sections524Code+17Data. Cumulative640/803; pending163=8024Code+2668Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Resume112899 CPUB8F3 then13/14/15; exact batch48 handoff. SAME phase incomplete.

## Round003 commentary batch49 — incomplete

Reviewed4sections180Code+26Data: group/selection sprite builders and connected frame/depth/X tables. Worker47..49 reviewed12sections704Code+43Data. Cumulative644/803; pending159=7844Code+2642Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Resume113105 CPUB9C1 then13/14/15; exact batch49 handoff. SAME phase incomplete.

## Round003 commentary batch50 — incomplete

Reviewed2sections197Code+65Data: selected-event mode entry, player palette lookup/cache/swap/override and event CHR directory/records. Worker47..50 reviewed14sections901Code+108Data. Cumulative646/803; pending157=7647Code+2577Data;14affected prose pending. Fresh byte-identical verify/read refreshed and inspected. Context boundary: resume113435 raster directory,113798timing/layout data then113884 CPUBCCC; remaining13/14/15. Exact batch50 handoff. SAME phase incomplete.

## Round003 commentary batch51 — incomplete

Reviewed2Data sections100bytes: raster builder/layout/timing directories and seven six-byte timing rows; consumer copies five bytes. Repaired stale unclassified-selector prose and named eventNametable entry. Initial operand relocation range error corrected using explicit CPU aliases; fresh byte-identical verify/read passed and inspected. Cumulative648/803; pending155=7647Code+2477Data;14affected prose pending. Resume113884 CPU BCCC; remaining13/14/15. Exact batch51 handoff. SAME phase incomplete.

## Round003 commentary batch52 — incomplete

Reviewed2sections91Code+58Data: periodic state queues and ranked group name copy/directory/F8 strings; fixed11byte copy includes bytes after short terminators. Fresh byte-identical verify/read passed and inspected. Cumulative650/803; pending153=7556Code+2419Data;14affected prose pending. Resume114033 CPU BD61 and114414 data; then14/15. Exact batch52 handoff. SAME phase incomplete.

## Round003 commentary batch53 — incomplete

Reviewed2sections381Code+32Data: roster summaries, capped persistent value recovery/writeback and four-parameter weighted pair contest/costs. Outcome031E/F count LOSSES; tie favors0. F025 changes packed decimal group counter, returns original groupY. Bank13 complete; worker51..53 reviewed6sections472Code+190Data. Fresh byte-identical verify/read passed and inspected. Cumulative652/803; pending151=7175Code+2387Data;14affected prose pending. Resume115005 CPU C12D bank14 then15. Exact batch53 handoff. SAME phase incomplete.

## Round003 commentary batch54 — incomplete

Reviewed5sections53Code+46Data: ending PPU transfer queues/rows, camera envelope and clipped OAM completion. Prior fill/copy/clipping prose reconciled;13affected prose entries pending. Initial clipped JMP relocation mismatch corrected with explicit CPU alias; fresh byte-identical verify/read passed and inspected. Cumulative657/803; pending146=7122Code+2341Data. Resume115621 CPUC395 data, then14/15. Exact batch54 handoff; SAME phase incomplete.

## Round003 commentary batch55 — incomplete

Reviewed2sections3Code+16Data: fixed actor OAM sort keys and middle-group fixed-key continuation. Clarified render-list position0/1 adjustment and inherited carry. Worker54/55 reviewed7sections56Code+62Data. Fresh byte-identical verify/read passed and inspected. Cumulative659/803; pending144=7119Code+2325Data;13affected prose pending. Resume115944 CPUC4D8 scene descriptors and connected C5AE/C62C consumers; exact batch55 handoff. SAME phase incomplete.

## Round003 commentary batch56 — incomplete

Reviewed6sections429Code+314Data: 26 scene descriptors, four-command PPU/CPU stream decoder and event source directory/payload. Mode bit7 selects CPU source; zero reads PPU memory with buffered-read discard. Final background selector is a palette index. Two stale initializer comments reconciled. Fresh byte-identical verify/read passed and reading inspected. Cumulative665/803; pending138=6690Code+2011Data;11affected prose pending. Resume116709 CPUC7D5 palette fade continuation, then116750 CPUC7FE; exact batch56 handoff. SAME phase incomplete.

## Round003 commentary batch57 — incomplete

Reviewed3sections71Code: palette transfer commit and timed fade continuations. Renamed0616 as frame delay, explained four built thresholds and final unused update, and corrected shared-return prose. Fresh byte-identical verify/read passed and reading inspected. Cumulative668/803; pending135=6619Code+2011Data;11affected prose pending. Resume117050 CPUC92A descriptor entry,117124 CPUC974 copy tail and117140 data. SAME phase incomplete.

## Round003 commentary batch58 — incomplete

Reviewed4sections40Code+110Data: summary/player sprite tile remap loaders, five groups of five four-tile records and queued collision-directory continuation. Connected sprite consumer independently confirms four replacement tile rows; table domains are caller-owned. Stale unclassified descriptor-copy prose reconciled. Worker56..58 reviewed13sections540Code+424Data. Fresh byte-identical verify/read passed and reading inspected. Cumulative672/803; pending131=6579Code+1901Data;10affected prose pending. Resume118737 CPUCFC1 data and118775 CPUCFE7 helper, then118918 CPUD076. SAME phase incomplete.

## Round003 commentary batch59 — incomplete

Reviewed4sections514Code+38Data: choice coordinate tables, group decimal total sort/tied ranks and paired result name/emblem/total rows, stable rank-order helper. Reconciled stale setup continuation prose. Fresh byte-identical verify/read passed and reading inspected. Cumulative676/803; pending127=6065Code+1863Data;9affected prose pending. Resume119295 CPUD1EF, then14/15. SAME phase incomplete.

## Round003 commentary batch60 — incomplete

Reviewed2sections421Code+47Data: direct PPU card rectangle copy, group decimal/selected actor feature queued overlays and connected caption/source/address tables. Reconciled stale setup continuation prose. Worker59/60 reviewed6sections935Code+85Data. Fresh byte-identical verify/read passed and reading inspected. Cumulative678/803; pending125=5644Code+1816Data;8affected prose pending. Resume119777 CPUD3D1,119837 CPUD40D,119856 CPUD420; then14/15. SAME phase incomplete.

## Round003 commentary batch61 — incomplete

Reviewed11sections157Code+2Data: motion tails, scaled parameter cost, packed-decimal group total/identity lookup and input-counter return/table. Decimal decrement00 wrapsF9; increment caps99; cost floors resource0. Worker59..61 reviewed17sections1092Code+87Data. Fresh byte-identical verify/read passed and reading inspected. Cumulative689/803; pending114=5487Code+1814Data;8affected prose pending. Context boundary: resume120608 CPUD710,120621 CPUD71D,120641 CPUD731. SAME phase incomplete.

## Round003 commentary batch62 — incomplete

Reviewed3sections168Code: direction-repeat return tails and startup initialization with physical pair6(12/13) contract, bounded RAM clear, palette/dialogue setup and group totals5. Raster-selector stale queue reconciled against sound current prose. Fresh byte-identical verify/read passed and refreshed bodies inspected. Cumulative692/803; pending111=5319Code+1814Data;7affected prose pending. Resume120882 CPUD822. SAME phase incomplete.

## Round003 commentary batch63 — incomplete

Reviewed4sections40Code+18Data: main mode stubs, spin-only mode3 and roster inline state dispatcher/table. Mode7 bank12 ending call retains physical pair6(12/13) contract. Fresh byte-identical verify/read passed and refreshed bodies inspected. Cumulative696/803; pending107=5279Code+1796Data;7affected prose pending. Resume120974 CPUD87E. SAME phase incomplete.

## Round003 commentary batch64 — incomplete

Reviewed5sections156Code+12Data: roster trampolines, group0 attributes, background palette and eight-tile group copy/destination arrays. Corrected directory state6/7roles against connected bodies. Fresh byte-identical verify/read passed; refreshed source inspected. Cumulative701/803; pending102=5123Code+1784Data;7affected prose pending. Resume121143 CPUD927. SAME phase incomplete.

## Round003 commentary batch65 — incomplete

Reviewed4sections426Code+223Data: five-column tile strips and four numeric rows with leading-zero blanking; connected arrays/directories/records named. Bank13 parameter input retains physical pair6contract. Fresh byte-identical verify/read passed; refreshed source inspected. Cumulative705/803; pending98=4697Code+1561Data;7affected prose pending. Resume121792 CPUDBB0. SAME phase incomplete.

## Round003 commentary batch66 — incomplete

Reviewed6sections659Code+37Data: screen builder/fade mode handoff, dialogue/selection/confirm/commit, cursor and automatic inactive choices, inline action directories. Documented initial automatic slot bound and bit7 handling; retained bank12/13 contracts. Fresh byte-identical verify/read passed; refreshed source inspected. Cumulative711/803; pending92=4038Code+1524Data;7affected prose pending. Resume122488 CPUDE68. SAME phase incomplete.

## Round003 commentary batch67 — incomplete

Reviewed7sections401Code+35Data: route/count/event-choice handlers, unique selection/undo/skip loops and directories. Named supported B673 interior clear; corrected DEB0 refresh versus DEB3 setup. Reconciled two stale bank14 prose records. Fresh byte-identical verify/read passed; refreshed bodies inspected. Cumulative718/803; pending85=3637Code+1489Data;5affected prose pending. Bank14 exhausted; resume122924 CPUE01C then bank15. SAME phase incomplete.

## Round003 commentary batch68 — incomplete

Reviewed3sections225Code+68Data: roster highlight spans/overlays, five-index event remap and connected records. Read PPU single-write consumer and accepted roster caller; documented count3 versus fourth staged attribute and index bounds. Fresh byte-identical verify/read passed; refreshed bodies/tables inspected. Cumulative721/803; pending82=3412Code+1421Data;5affected prose pending. Resume123217CPUE141 roster dispatcher and inline handler directory. SAME phase incomplete.

## Round003 commentary batch69 — incomplete

Reviewed4sections75Code+44Data: roster inline dispatcher,22 handler words/wrappers and supported B4A9 completion-dialogue entry. Read bank13 primary consumers and preserved pair6 contracts. Fresh byte-identical verify/read passed; refreshed source inspected. Cumulative725/803; pending78=3337Code+1377Data;5affected prose pending. Resume123490CPUE252 event initialization/update family. SAME phase incomplete.

## Round003 commentary batch70 — incomplete

Reviewed3sections93Code: shared palette/state commit, event0 intro initialization/update and pipeline A fade/actor tails. E2C7 skips path1 AND pair decision, joining E2D0 banked stages; supported interior label added. Fresh byte-identical verify/read passed; refreshed bodies inspected. Cumulative728/803; pending75=3244Code+1377Data;5affected prose pending. Resume123648CPUE2F0 event1/init family. SAME phase incomplete.

## Round003 commentary batch71 — incomplete

Reviewed4sections159Code: event1 init/intro, shared state4 frame finishes, event2 init and pipeline B tails. E372 skips path6/slot-zero decision at E37B; named shared entry. Fresh byte-identical verify/read passed; refreshed bodies inspected. Cumulative732/803; pending71=3085Code+1377Data;5affected prose pending. Resume123909CPUE3F5. SAME phase incomplete.

## Round003 commentary batches72–73 — incomplete

Reviewed42sections1737Code+5Data; cumulative774/803, pending29=1348Code+1372Data. Event completion, result roster/pair selection, display setup and ranked announcements now explained. Primary bytes establish E6E6 as a sound-silencing frame wait ending RTS; E6F4 separately dispatches result state. Corrected earlier E6E6 interpretation and affected current-source prose. Fresh byte-identical verify/read passed. Continue physical126333 CPUED6D;2affected prose pending. SAME phase incomplete.

## Round003 commentary batches74–75 — readability COMPLETE

Current-source readability finished:803/803 frontier sections,2113/2113 scaffold entries and2199/2199 units reviewed;0pending ranges,0affected prose pending. Newly completed29sections1348Code+1372Data cover ranking/decimal awards, palette containers, platform helpers, partial NMI, startup and fixed-bank data tail. Fresh final byte-identical verify passed; reading-after.asm refreshed and key bodies inspected. Final source hashes and unresolved meanings are recorded in analysis/round-003-commentary-handoff.md. Frozen baseline matches current map/state;18unknown structural bytes remain. Final editorial audit is pending and was not run.

## Round004 commentary — readability COMPLETE

Input/output pass-004:262145 classified/15 unknown. Preserved complete prior commentary at analysis/round-004/commentary-prior before supported fresh preparation; carried all valid names, prose and review by exact physical range/kind. All2113 scaffold entries and2200 units reviewed;803 prior frontier reviews retained, one new3-byte fixed-bank unit at130390/$FD46 explained. The fallback latch write now explicitly joins FD1E handler selection/reload while skipping positive-duration scroll writes. No natural execution claim. Full inventory has zero pending ranges or affected prose; remaining structural unknowns retain boundary notes. Fresh byte-identical verification passed, reading copy refreshed and fallback/target/reset boundaries inspected. New baseline/current map and state match. Final editorial audit remains pending and was not run. See round-004/commentary-assessment.json for hashes and scope.

## Final editorial acceptance — complete

Checkpoint pass-004:262145/262160classified;15unknown in six physical intervals:
53502/1,76321/1,96524/3,121004/1,123281/3,124471/6.
Current-source readability and final editorial acceptance complete:2113/2113scaffold,
2200/2200units,zero backlog. Reused valid prior reviews; targeted FD46/FD1E/reset
and E6E6/E6F4 changed dependencies, symbol/boundary/certainty checks and all six
residual source notes. No mandatory whole-source reread or structural research.
Fixed six Unknown inventory source locations previously pointing to game.asm:1;
added a current-scope preface to uncertainties.md while preserving history.
Assembly/symbols/ROM/map/state unchanged. Semantic unknowns remain explained.

Supported final audit passed:full inventory/reference validation, fresh byte-identical
rebuild and refreshed reading-after.asm. Configured binary store/map validations
both ok. Frozen baseline map/state match current. Detailed scope/findings:
commentary/editorial-audit.md. Evidence:commentary/audit.json,
analysis/final-editorial-audit-command.json,analysis/final-editorial-evidence.json,
analysis/final-editorial-store-validation.json,analysis/final-editorial-map-validation.json.
No toolkit issues found;analysis/toolkit-issues.md preserved. No toolkit edits,
cleanup/deletion,archive or publication. Classification and natural execution remain
separate; terminal stopping rationale was accepted by coordinator, not reopened here.
Coordinator retains final terminal handoff/document-selection inventory responsibility.
