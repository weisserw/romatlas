# Disassembly progress

Workspace initialized. Baseline and classification have not run.

Round 001 disassembly active. Verified raw baseline: maps/baseline.json,
generated/baseline, analysis/baseline-verification.json (byte_identical true).
Initial internal state restored; configured binary used. Persistent phase RPC
server is session 84053; file request bridge analysis/round-001/call.py.
Trace enabled with zero detail capacity; no classification annotations yet.
Resolving NES discovery context syntax, then reset/interrupt static paths and
bounded gameplay. Input unchanged. Disk: 27 GiB available.

Runtime startup reached copyright screen (analysis/round-001/startup.ppm/png),
frame 90, natural context [0,1,14,15]. Durable startup snapshot title.snapshot
saved. First trace: 1461 unique physical instruction starts, no aggregate drops;
detail capacity zero intentionally drops detail. Reset is CPU $F7C1, physical
128977; inspected SEI/CLD/PPUCTRL/stack setup, static discovery stops conservatively
at mapper $A001 write after 8 instructions. NES roots require top-level cpu_address,
context.prg_banks and max_instructions (not GB cpu_context shape).
File bridge non-PTY session terminated (143); replaced with persistent PTY session
69191 and restored durable snapshot. No ROM modification. This is environment
process-lifetime handling, not a toolkit defect. Startup coverage will be recollected
if needed; original direct PTY trace still available in session 36681.

Initial classified checkpoint pass-001-initial verified byte-identical. Includes
header, CHR pattern ROM, hardware vectors and 649 natural traced contexts decoded
into 49 code intervals. maps/current.json and analysis/state.json saved/validated.
Toolkit mapping insert syntax resolved: id=0 allocates; omitted id is rejected,
nonzero ID edits an existing record. Earlier rejected edits changed no map.
Bridge requests/responses now use atomic replacement to avoid local polling races.
Copyright trace from direct server retrieved durably as direct-contexts-replies.json
(1659 contexts), allowing startup coverage reuse without replay.

NES input API mismatch discovered (NES-001): button/pressed silently ignored;
correct full held set is buttons:[...]. Previous button routes were empty-input
runs. Combined 2707 natural startup/title contexts saved in combined-contexts.json
and combined-decodes.json. Corrected debug shortcut attempted with 2-frame holds
and releases; title remained. Normal Start experiment now active. Scenarios saved.

ROM classification: 66.99% (263424 / 393232 bytes classified; 129808 bytes unknown).
Initial checkpoint count (later coverage not yet merged). Debug mode accepted;
Nohit selector snapshot retained, Right increments index. Stage00 house-yard
visited with movement/jump/weapon/switch mechanics (31 traced frames). Taking
representative later stage05 through supported built-in selector; no RAM edits.

Broad gameplay sample completed: selector00 opening,05 surfing,09 story,
60 purple cave and77 quarry visited, each22-frame representative mechanics;
40 malformed scene retained as unsuccessful attempt. Last slot77 and late60 do
not show ending/boss. Scenarios ledger records concrete missing selector/progression
contract for redirect; no arbitrary RAM brute force. Combining natural and debug
fetch contexts now, followed by bounded static connected discovery. This is an
easy-gain handoff, not terminal gameplay exhaustion.

## Round 001 final disassembly checkpoint

ROM classification: 85.38% (335747 / 393232 bytes classified; 57485 bytes unknown).

Incomplete. Code/data separation remains unknown for the residual PRG bytes.

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| header 0 | 0 | 16 | 0 |
| PRG 0 | 2138 | 0 | 6054 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 2417 | 14 | 5761 |
| PRG 9 | 2318 | 0 | 5874 |
| PRG 10 | 1181 | 0 | 7011 |
| PRG 11 | 0 | 0 | 8192 |
| PRG 12 | 155 | 0 | 8037 |
| PRG 13 | 417 | 98 | 7677 |
| PRG 14 | 3313 | 213 | 4666 |
| PRG 15 | 3871 | 108 | 4213 |
| CHR 0–31 (each) | 0 | 8192 | 0 |

Full per-bank including CHR counts: round-001/counts.json.

Verification: map.validate succeeds; maps/current.json exported from internal
analysis/state.json. Fresh checkpoint pass-001-final generates source in
 generated/pass-001-final and verifies byte_identical:true; exact report
analysis/pass-001-final-verification.json. Historical baseline, initial and
intermediate checkpoints retained. ROM SHA256 unchanged. Annotation coverage:
all classified regions include structural evidence; current-source commentary
review has not run. Execution is separate:11775 code bytes Observed;4035 Static.
RAM-space context at offset509 was excluded from ROM acceptance; numerical offset
identity alone never proves uploaded ROM origin.

Final easy-gain data batch: PRG banks1–7 classified generic Data from positive
repeated event/coordinate/grid/control-stream patterns, boundaries and32 spaced
256-byte block samples per bank. Consumers/references and conflicting accepted
code checked; report asset-bank-inspection.json. Fine schemas unresolved. Five
maximal uniform runs inspected; bank4 run superseded by bank data; others retained.
Debug input FF-terminated14-byte sequence classified with local comparison consumer.

Leads consumed: none (initial list empty). Produced5 concrete redirect questions
in leads.json. No failed existing leads retried. Gameplay/static batch exhausted
for this bounded pass; indirect contracts and real boss/ending selectors need
redirect rather than repeated early gameplay. Not terminal exhaustion.
Toolkit:1 confirmed bug (NES-001 documentation/input contract),0 suspected bugs,
0 missing features; workaround available, no blockers. See toolkit-issues.md.
Disk at handoff27GiB free; scratch188KiB reusable response only. No assets shared,
no toolkit changes, no publication. Internal state and traces remain local.

## Round 001 commentary accepted; redirect active
Coordinator independently checked fresh verification hashes and reading-copy freshness. Current-source readability complete:932 entries reviewed,265 semantic entry units,1224 labels; byte-identical rebuild. Final editorial audit pending.
Redirect r001-a starts from maps/pass-001-final.json,335747/393232 classified (85.38%),57485 unknown. Exact residual ledger analysis/round-001/unknown.json. Research only; map/state/source unchanged. Frontier: seven lead consumers/dispatchers, then connected and independent follow-ups under evidence-policy.md.

Redirect r001-a checkpoint: inspected seven source indirect consumers and immutable table bytes. Display FCC9..FCDD increments prior output for low3bits+2 repeats; FBA8..FBB3 restores Y/source pointer after indirect upload. Supported code proposals pending independent review. Action dispatch excludes zero before jump; candidate domain1..4 from selector source. Script command table26 entriesE0..F9 ends at first handler8F2A; broader byte domain not automatically supported. Ordinary split table94 valid entries types02..5F in observed12/13 view; dummy0/1 overlap preceding operands/table ends. Extended44 pointer pairsF0A1..F0F9 require first12 view8/9 (explicit38 push), later inherited actor view12/13; FF wraps double index to31. Saved probe scripts/primary decodes and table targets in analysis/redirect/r001-a. Graph validation active; pointers not classification. Sound88B9 period values then8979 sequence pointers then8A3D envelope pointers; extent/stream inspection next independent avenue. Progression stage config8A7C identified but chronological/boss/ending still unresolved. Live bridge verified emulator.state; no mutations yet.

Redirect r001-a second checkpoint: graph proposals (pre-contract extension) ~3.4KiB unknown code candidates: action158,candidate133,effect109,commands202,motion48,ordinary1684,extended1035 (overlaps/context duplication not summed as accepted). All individually decoded without BRK/unofficial anomalies; pointer-root structural contracts require independent disassembly review. New justified method contracts.py crosses only stores whose possible absolute-index addresses avoid mapper space and requires balanced-stack bank-preserving call summaries before return continuation; running bounded150 graph iterations, cache/frontier will be durable. Toolkit source inspected read-only: current conservative JSR/indexed-store stops documented, no defect claim.
Sound sound-structure.json:96 period entries88B9..8979;98 sequence pointers8979..8A3D;128 envelope pointers8A3D..8B3D,all targets8B3D..8DC4 terminate as timing/delta pairs.98 counted sequence descriptor targets8DC4..8FB4. Independent exact anchors and consumer layouts support specific subclaims; remainder music command vocabulary inspected128-byte samples for generic data decision, no generator premise.
Progression critical correction: bank10 $8139 stores $8881[05FB] into StageId0303.78-entry stage slot table has IDs00..24; slot35 maps23 and36 maps24, both have special initialization gates. Old60→19 and77→09, not endgame. Primary stage-init-bank10.json and stage-load-bank14.json. Next runtime experiment: restore selector; patch03CE35/36; Start initializes dependent state; inspect RAM/actual traces/frame and exercise representative mechanics. No arbitrary RAM sweep.
Redirect r001-a ongoing: traversal cache now~14k contextual instruction nodes, crossing only proven memory-store successors; pure call stage will follow closure. No arbitrary code annotation. Corrected dispatch table offsets against primary opcodes: action high base9A04 is last JMP operand, actual table indices1..10 occupies9A05..9A19, index10 duplicatesA7DA; candidate base9E49 likewise overlaps JMP operands, actual indices1..4 data9E4B..9E53. dispatch-findings.md preserves exact distinctions. Sound descriptor count union ends8FB4, not tentative8FB1; envelopes include one legitimate shared suffix8BD0/8BDC..8BE1. sound-findings.md records proposed5959-byte data batch with specific128 envelope pointer finite domain and generic command-stream remainder; accepted0. Gameplay research appended targeted final-boss hypotheses; local slot35/36 runtime pending exclusive bridge availability after traversal.
Redirect r001-a third checkpoint: exact residual-ledger.json has215 bank-split pieces summing57485; each has CPU alias, neighbors and evidence-linked avenue disposition. New secondary ordinary dispatch $807B/type23..29 follows primary shared805E; seven split pointers807E..808C resolve80D0/80CF/80D0/808C/808D/8153/808D, saved ordinary-secondary-targets.json. contract traversal remains live; its bounded150-iteration first batch writes cache/frontier at end; terminal assessment is not being made. Current graph extraction artifacts remain durable, dynamic progression35/36 waits exclusive bridge access.

Redirect r001-a fourth checkpoint: first bounded contract graph batch stopped at150 iterations while productive, not exhausted. Durable contract-cache.json4.4MiB; contract-candidates.json/asm proposes12340 distinct unknown instruction bytes (5432 physical starts),149 balanced bank-preserving call contracts in contract-pure.json; exact unresolved calls contract-frontier.json. Accepted bytes0. Immediately resumed same research via contracts-resume.py, same semantic rules with cached interval checks and16-instruction decode lookahead; intermediate lookahead decodes are not candidates unless reached. Includes supported seven secondary-dispatch roots. Optimized session67171; live progress/cache checkpoints prevent lost work. Sound lead marked ready, RAM trampoline verified in leads.json; all history retained. Runtime remains exclusive-bridge pending this graph batch.

Redirect r001-a fifth checkpoint: contract2 graph reached true fixed point18346 nodes/245 balanced pure summaries,16890 distinct unknown code bytes. Explicit paired bank-stack/CPU-stack wrapper return contractsFE9C andF50A reviewed against source and stored wrapper-contracts.md; never treat Push/Pop individually as bank preserving. contracts-wrappers.py then reached19369 nodes/347 summaries and18871 distinct unknown candidate bytes, no accepted changes. These are consumer/control-flow proposals; no-anomaly/no-overlap checks are consistency only. Bank-changing body paths still stop conservatively. Exact contract3-frontier pending review.
Runtime: RAM03CE decimal35 (hex23) initializes StageId35/mode5, observed hockey challenger text (slot-35-arrival.png). Initial traced180frame call timed out after46actualframes; saved partial state/trace/context then continued180untraced without replay to real screen.36(decimal/hex24) initializes basketball/sport scenario,14..32 traced mechanicsframes by saved recipe; result/context/snapshot retained.34(decimal/hex22) initializes purple star-collection bonus screen, not finalboss. Its first mechanics call timed out; exact live-log/partial-state/context retained, no invented completed budget. Slot31(decimal/hex1F) selected next from last ordinary stage configuration0D and dedicated stage1F source branches; slots32..34 have configuration0 and are bonus-family,35/36 sports. No numeric ordering alone claimed. Current experiment live, no bridge competition.
Next concrete static avenue: scheduler34-record address-minus-one split tableF8AF/F8D1/F8F3/F915; finite17-slot alternate scheduler profiles and independently adjacent34-entry tables. Extract immutable targets/context before supported-handler graph continuation. Sound proposal5959data bytes remains ready. No terminal exhaustion claim; maps/state/source/binary/ROM preserved.

Redirect r001-a sixth checkpoint: scheduler graph reached20006 contexts/363 summaries,18980 proposed unknown code bytes. Connected Momma second-phase state dispatcherB7CE uses6 pairsB7E0..B7EC→BA15/B91D/B8C9/B88D/B823/B836; source state5 sets ending gate032B and text13. Added its handlers coherently: contract5 fixed point20274 nodes/364 summaries,19601 distinct unknown code bytes, accepted0. data-proposals.json adds1004? bytes of specific dispatch/scheduler/stage parallel arrays; exact aggregate pending, every interval within unknown/no candidate conflict. Contexts and table extents documented independently of selection.
Runtime boss route:31decimal(1Fhex) reaches dragon arena; A2/release90 x5 clears text, active actor3 type58hex, damage counter03E3=24. Patch03E3=0 then2traced frames/300untraced advances phase033D128→0,033E128 and defeated-dragon Momma text. Further dialogue spawns actor5 type85hex (Momma), initializes03E5=80. Saved pre-second-phase snapshot. Targeted artificial state/contact shortcut patched03C3=1,03D4=0,03E5=1,046D|=1,04B8=0 from understoodB749/BAC5/E806 contracts; after2traced+300untraced actor state5/endinggate1/text13. Health remained1, so do NOT claim verified ordinary combat depletion or natural defeat; this demonstrates artificial initialized handler transition only. Screen shows beaten Momma and text. A2/release120 x6 advances endinggate2/GameFlags40.600frame10sec wait timed out afterpartial execution but transitioned GameMode1/PresentationMode6/config0E, observed volcano ending cutscene (ending-wait-partial.png/json/snapshot). Continuing bounded300frames30sec for representative ending continuation. No ROM/regPC edits, all patches/snapshots/artifacts local. This is successful ending-state visit, not full-game compatibility or natural reachability claim.

Redirect r001-a seventh checkpoint: observed ending volcano then cavern/lava animation; ending-contexts.json records actual artificial fetches. No credits/terminal screen claim yet; ending cutscene visited. contract6 combined actual runtime roots (675+ contexts) and8 supported presentation handlers into closure:22921 contextual nodes/437 summaries,25445 distinct unknown candidate code bytes. Existing structural/code claims retain consumer/control-flow premises and explicit return contracts; no annotation here.
Display full bounded decoder display-streams.py parsed10 compressed descriptor references consistently across independently known bank6/7 resources and unknown bank10/11 resources, each960nametable+64attribute bytes plus record headers/termination. Unknown encoded containers:95962..96291 (329),96505..96754 (249),96755..96959 (204). Normal mode5 consumer-defined direct row stream97100..97133 (33), parsed display-normal.py. Every compressed stream has explicit presets, no uninitialized source reads; endpoints are actual encoded consumption through destinationFF.11 descriptors8300..8358 followed8 address-minus-one handlers8358..8368 (not11handlers); supported resource-only indices8..10 are distinct from dispatch domain0..7. Potential specific data815+descriptor104 bytes.
Reviewed all newly reached indirect-jump producers in remaining-indirects.json, rather than stopping at graph entry: mask03 state table8D39/8D3D; shared type dispatch tables8EF8/8F02; shifted actor-type table934C/9353; sports form/global/actor/state tables968B/968E,9F83/9F86,A444/A447,AA6E/AA78. Exact local pointer blocks and finite/shifted domains produce coherent handlers; secondary-state-tables.json. Following all7 supported sets in same coherent contract7 batch, not reserving actor types for arbitrary later rounds. RemainingEB85 text-prepared pointer lacks concrete selected script target/bounded opcode domain, recorded as true pointer-origin barrier. Sound/RAM/assets independent avenues already inspected; final map/data/code proposal audit after current closure.

## Round 001 redirect complete: coherent ready batch
Final contract8 closure24850 contextual nodes/513 summaries;29844 raw candidate bytes with one localized BRK94123 rejected, final29843 code proposals. Explicit primary D124 proves AF9B metadata role and restored-bank94-byte initial-field table. Final flat data11426bytes (specific arrays/tables/containers plus justified generic sound/bank11 tails); total41269 unique unknown proposed,accepted0. Final audit no code overlap/code-data conflict/outside-unknown bytes. Actual current unknown57485/85.38% unchanged; hypothetical16216 only if whole batch later accepted. Exact ledger215 bank-split pieces carries proposals/dispositions. Source/ROM/map/state identities preserved. Six ready leads+RAM verified, persistent histories complete. Full results, barriers and recipes: redirect/r001-a/results.md; compact handoff handoffs/round-001-redirect.md. Independent disassembly next; no terminal exhaustion assessment. Current-source commentary stillcomplete unchanged; final editorial auditpending. Toolkit unchanged1 confirmedNES-001,0suspected,0missing,no blockers. Endingcutscene and distinctsports/bonus/bossmilestones recorded artificial with exactpatches, actualfetches and honest health/credits limits. Hockey mechanics additionally sampled8tracedframes after source-supporteddialogue route; no publication/cleanup/archive/toolkit edits.

## Round 002 disassembly active
Independent review of primary/secondary consumers, paired mapper wrappers, stack/index preconditions and exact sound/display/data bounds saved round-002/review.md. Fresh configured-binary decode audit checks all14178 execution views in430 runs, no overlaps/conflicts. Accepted29843 Code+11426 Data from redirect and1231 connected generic Data after full positive-pattern/boundary/reference review. Current378247/393232 classified96.19%,14985 unknown. Saved/validated state and exported current map; fresh checkpoint pass-002-final verifies byte_identical:true (analysis/pass-002-final-verification.json). This is an intermediate checkpoint while bounded complement review continues; commentary/source preserved. Additional clear data candidates (script streams, animation/shape/scheduler records, stage resource patterns) under independent review; mixed routines remain unknown. No gameplay replay; durable broad progression evidence reused. Toolkit unchangedNES-001.


## Round 002 disassembly complete — bounded easy-gain pass
ROM classification: 97.29% (382569 / 393232 bytes classified; 10663 bytes unknown).

Accepted29843 Code+11426 Data from independently reviewed redirect proposal; connected5553 additional generic Data bytes supported by positive full-interval patterns and consumer/boundary inspection. Total gain46822bytes; code total45653; data/other336916. Exact physical complement and per-bank counts: round-002/unknown.json and counts.json.

| Bank | Classified | Unknown |
|---|---:|---:|
| PRG 0 | 8117 | 75 |
| PRG 1 | 8192 | 0 |
| PRG 2 | 8192 | 0 |
| PRG 3 | 8192 | 0 |
| PRG 4 | 8192 | 0 |
| PRG 5 | 8192 | 0 |
| PRG 6 | 8192 | 0 |
| PRG 7 | 8192 | 0 |
| PRG 8 | 5559 | 2633 |
| PRG 9 | 7106 | 1086 |
| PRG 10 | 7684 | 508 |
| PRG 11 | 7679 | 513 |
| PRG 12 | 7393 | 799 |
| PRG 13 | 5765 | 2427 |
| PRG 14 | 7041 | 1151 |
| PRG 15 | 6721 | 1471 |
| Header | 16 | 0 |
| CHR0–31 each | 8192 | 0 |

Evidence: round-002/review.md independently reviews dispatch domains, stack/bank preconditions, metadata exclusion and sound/display roles; audit.json checks all14178 code views with fresh configured-binary decoding in430 runs, independent sound union coverage, physical identities and zero conflicts. easy-data-review.md details each connected fallback and competing lookahead interpretation. Six ready leads verified/accepted, RAM trampoline remains verified; histories preserved in leads.json. Two open research leads target local indirect-store/return/mapper and EB85/text/ending contracts; no unchanged failed replay.

Validated internal store saved analysis/state.json; exported maps/current.json. Fresh final checkpoint pass-002-accepted (earlier pass-002-final/pass-002-reviewed retained as intermediates) generates generated/pass-002-accepted and verifies byte_identical:true, exact report analysis/pass-002-accepted-verification.json. Source/ROM unchanged; full updated-current-source readability now pending commentary, old maintained commentary/source preserved.

Broad progression reviewed from durable scenarios: later systems, sports, bonus, dragon/Momma, volcano/cavern ending artificially visited. Natural boss health depletion and credits/final terminal screen remain unproved; further experiment needs a new source-supported condition. No unchanged gameplay replay. Remaining mixed gaps need specific returned mapper, indirect pointer/store or stack/inline-data contracts; accepted code does not require every selector naturally observed. This pass stops incomplete at bounded easy gains, not terminal methodological exhaustion.

Toolkit:1 confirmed NES-001,0 suspected,0 missing features,no blocker; see [toolkit-issues.md](toolkit-issues.md). No toolkit/input/source edits, publication/archive/cleanup. Compact handoff handoffs/round-002-disassembly.md.

## Round 002 commentary — in progress

Preserved the entire pass001 commentary at `analysis/round-002/commentary-history-pass001/` before preparing the changed 97.29% baseline. Fresh baseline prepare verified byte identity. Previous 265 named units and source explanations are reusable by physical instruction boundaries; current source adds 29843 code bytes and changes opaque/data boundaries. Carry-forward and complete current-source readability remain pending. Exact frontier initially: all new classified code regions and affected old dependencies; old reviewed source retained in full. Final editorial audit remains pending. No cleanup or deletion.

### Round002 carry checkpoint

Current-source adapted symbol carry rebuilt byte-identically. All 265 historical semantic boundaries are present. New bank8 code has been read in full against the prior code inventory; presentation initializers, menu wrapping/unlock, all 26 script command entries, player tile/actor alignment, form geometry, meter charging and damage/death continuations now have drafted mechanical names/descriptions. 335 semantic descriptions drafted total. Exact remaining new-code physical ranges: `analysis/round-002/commentary/frontier.json`; banks9–15, bank0 small sound fills, data notes and old dependencies remain pending. Scaffold remains pending while carry reconciliation is unfinished; no success claim.

### Round002 sports/player checkpoint

Read all newly classified instructions in banks8–11. Maintained source now has 489 semantic entry descriptions: new player recovery/projectile/support mechanics, stage initialization, sports participants/ball/goal control, score/timer and packed movement helpers. The mode index is explicitly StageId minus $23; no third-mode code inference from metadata pointer. Fresh current-source rebuild byte-identical. Exact pending physical frontier updated in commentary/frontier.json under analysis/round-002. Banks12–15 and tiny sound fills, data notes, old dependency/numeric gaps and review reconciliation remain.

### Round002 actor-family reading checkpoint

Read all new banks12/13 instructions. Bank12 descriptions added for actor families, four-state wander dispatcher, collectible effects and remapped types, camera target family, linked projectiles and scene controllers. Bank13 mechanical descriptions are next; these new instructions have been read but are not yet accepted. Remaining new physical frontier is banks14/15 plus tiny sound fills; data notes and concrete old dependency gaps still pending. See analysis/round-002/commentary/frontier.json.

### Round002 complete new-code reading checkpoint

All newly classified instructions read, including fixed-bank raster, map/mutable-cell, resource reference, sports overlap, contact/defeat, script/scheduler, text/UI and display-return paths. Maintained source has 741 semantic descriptions. Exact frontier now has no unread new code ranges; remaining work is source data-role notes, old stale-summary/numeric-alias fixes, review credit reconciliation and final verification/reading refresh. Final editorial audit remains pending.

## Round 002 commentary — current-source readability complete

Map/state unchanged at 96792a8f7b3c7f4223f44985bdc2c0b1ac2b2e7f95cd83c2b3c80adca843e38d: 97.29%, 382569/393232 classified, 10663 unknown, 45653 code bytes. Entire prior commentary preserved before preparation at analysis/round-002/commentary-history-pass001/. All 265 prior semantic boundaries survive; prior useful prose was preserved (six wrapping-only differences), with affected summaries/dependencies revised rather than discarded. Read every newly classified instruction in physical banks0/8–15 and inspected the full current inventory for concrete gaps.

Maintained source has 741 semantic entries, 3194 scoped routine/branch labels, 32583 lines; 1433 scaffold records and 784 meaningful units are reviewed with current source locations. Added 476 routine descriptions, all new data-container notes, scoped sports storage aliases and concrete older RAM/field names. Covered actor families/projectiles/supports, script command handlers, scene controllers, sports participant/ball/goal controls, timer/score, stage/mutable-cell resources, metadata, raster/stack/bank wrappers, text/UI, motion rectangles and sound/display schemas. Corrected stale opaque-continuation claims where code now exists. Boundaries, actual biased table bases, effective bank contexts and ordinary versus RTS pointers remain distinct.

No pending current-source readability gaps. Specific actor identities, shared flag meanings, some resource segmentation and natural ending/text terminal progression remain unresolved with ordinary tentative prose; these are not unread source. Existing R001 sound/display/dispatch results incorporated. No new lead needed; R002-LOCAL-CONTRACTS and R002-TEXT-TERMINAL remain open with their existing evidence. Commentary/uncertainties.md records the retained limits. Final editorial audit remains pending; no audit run, no whole-ROM or natural-completion claim.

Fresh final commentary verify passed byte_identical:true; reading-after.asm refreshed after final source edits. Final source SHA256 game.asm33c7bd2d51339ccdc749c617a55a7a4d9a7ddad99df78ab0940a1d887bb3fcca and symbols.incf49305d374021c5c9f38f4c794e90485a5537de7d24fa279e3039d018d9e55a2. Evidence: analysis/round-002/commentary/coverage.json, final-checkpoint.json, final-unknown-counts.json and frontier.json. Toolkit/input unchanged; no live emulation, archive, publication, cleanup or deletion. Disk27GiB free; scratch8KiB.

## Round 002 redirect — in progress

Attempt analysis/redirect/r002-a started from pass-002-accepted (10663 unknown); current-source readability gate complete, editorial pending. Map/source/input unchanged. Trace local contracts against maintained commentary and cached primary decodes; independent prepared text/terminal avenue follows. Prior attempt immutable; no terminal assessment yet. Disk27GiB free/scratch8KiB.

### Redirect r002-a concrete-contract checkpoint

Finite bank13 scene RTS domains0..4 and0..7 are supported by initializers, state writers, stacked destination-minus-one consumers and adjacent boundaries. Their connected handler/parameter paths are saved in analysis/redirect/r002-a/decode-*.json and findings.md. New paired metadata D187/D1B4 and palette D7D9 returned-bank contracts are being tested through bounded cached static closure; current proposals are provisional/unaccepted. Normal initialized game/mapper/actor and nonoverlapping hardware-stack preconditions remain explicit. No natural selector claim.

Independent text source E9F2 now resolved to effective6/7 with paired restoration. Selected presentation anchors plus recursive dictionary tokens contain noF5; this is a scoped negative, not a rejection of local EB8A structure. EB88 pointer, coherent bounded choice-menu semantics, accepted shared helpers and adjacent EBBD boundary jointly support a narrower handler0 claim for independent review. Actual source-call bytes at bank8 88C0 root the624-byte8BC9 menu/grid family (selected index0356). Caller setup/loop and text8806 A6EF are now under inspection; no first-graph phase stop. Maintained map/state/source unchanged;10663 actual unknown.

### Redirect r002-a fixed-point checkpoint

V3 reached3103 proposed code bytes; corrected direct JMP tail-call proof inherits already-supported pure summary at local stack depth0 and V4 reached3586. Data companions237bytes proposed, including scene RTS/position arrays, bounded menu animation/coordinates, generic positive mask-grid remainder and single EB88 text pointer. Initial audits find no conflicting candidate lengths; full audit pending. Concrete independent collision-wrapper DA20/D978/D8DE contracts now being tested against primary fixed-code consumerCDEE/DA5A and explicit paired stage-map push/pop. No annotations;10663 actual unknown. Frontier/artifacts remain analysis/redirect/r002-a; no terminal assessment.

### Redirect r002-a collision/sprite and terminal checkpoint

V5 paired collision wrappers fixed point4114 proposed code bytes; V6 adds DB89/DBBF material-response pairing and finite valid-list inductive D41E metasprite stack contract, reaching5163 proposed code bytes. Shared fixed-code all-value read contracts lift contexts only where instructions/control remain fixed; finite valid lists/bounded nesting/initialized actor and mapper state/nonoverlapping stack remain explicit. Data proposals379bytes include collision selector prefix/generic low-valued remainder after consumer/boundary inspection. All unaccepted; map/state/source unchanged and10663 actual unknown. Full overlap/context audit and ledger packaging remain pending.

New ending test justified by recovered8769/877F wait on first ScriptMotionMode0698: restored prior ending-cutscene snapshot (PresentationMode6,0698=1,cursor92C4), cleared0698 only, reasserted released buttons. First40 traced frames/10second call timed out; retained log, reduced tracing to2frames then disabled and used20-frame bounded calls. File-exists retry rejected before execution, separately retained. Successful terminal-advance-b experiment advanced82frames into previously unvisited children-reunion dialogue (“Kids!”), capture terminal-gate-b-3.png and durable terminal-gate-b-after.snapshot. This is an artificial gate bypass, not ordinary script completion or natural boss depletion. Bounded A/release dialogue progression now underway using the new snapshot; no unchanged ending replay. Primary records/findings and reproducible scripts in analysis/redirect/r002-a.

### Redirect r002-a combined-family checkpoint

V7 fixed point5470 proposed Static code bytes,410 data bytes. Added complete ten-handler sports animation family from accepted9B81 dispatcher, finite0..9 selector/table boundary and four/four/three bounded frame arrays. Added E9F2 conditional paired text-return contract: initialized valid text and finite sprite lists, preparedF5 opcode0 when present; no global operand-domain/natural selection claim. All-value fixed-code lifts remain separately documented from finite-list/text conditions in findings.md. Exact independent review/audit/ledger packaging still pending; accepted map remains10663 unknown.

Terminal gate continuation is productive: children-reunion dialogue followed by new volcano family scene and final joke (“The kids were going to roast those...”), terminal-fast-7.png atframe5565. Source-informed patch0730=C0 switches current128-frame pauses toward press-based mode;0733/0734=0 reduces glyph delay; a later text-entry resets these fields, confirmed in RAM. All debug edits/artificial; final credits/reset not yet asserted. A bounded continuation on this new late dialogue state is justified; no unchanged stalled replay. Additional positive data opportunities from exact residual ledger:204-byte world-path coordinate/velocity patterns,202-byte D0..FF repeated mutable/display index patterns,174-byte low/flag/CHR configuration metadata. Inspecting consumers/bank context and boundaries before generic fallback; not treating absence of fetch as data evidence.

### Redirect r002-a review packaging checkpoint

V8 audit passed3248 fresh configured-decoder views /2974 physical instruction starts:6730 Code+1226 Data=7956 proposed, accepted0; exact actual unknown10663 and hypothetical2707 remaining. No overlap/context/boundary/code-data conflicts. Paired metadata/material/text proof packaging exposed omitted callee bodies after conservative FEDC stops; explicit supported transient roots10/11 (raw3A) and6/7 (raw36), with original-context continuations afterFF04, brought V9 to6944 Code. Completing the same text/finite-sprite inner summaries in V10, then final audit/ledger/lead handoff. No new broad avenue selected.

Credits now visually visited: credits-0.png “Programmers”; credits-9.png “Presented by”, artificial initialized route through reunion/volcano dialogue and source-guided wait/delay shortcuts. Detailed credits.json/credits-after.snapshot preserve route. Final reset/title return and natural boss/script completion remain unproved; no further unchanged replay needed for this batch. Corrected fixed text origin E88A=FE; all20 presentation anchors parse with noF5 and no barriers (2345 records plus acyclic dictionary constraints). Added146 generic Data bytes from80-byte low-flag lookup continuation and66-byte final bank tail (fortyFF,eleven spaces,FLINT,metadata) after full boundary/reference inspection. No fill purpose or schema fabricated.

## Round 002 redirect — complete ready batch

Final r002-a V11 closure and audit:7195 proposed Code+1418 proposed Data=8613 unique unknown bytes; accepted0. Current accepted map/source/state remain pass-002-accepted hash96792a8f7b3c7f4223f44985bdc2c0b1ac2b2e7f95cd83c2b3c80adca843e38d,382569/393232 classified97.29%,10663 actual unknown. Hypothetical2050 unproposed bytes in112 exact slices if the entire batch is accepted. Final3490 fresh configured-decoder views/3200 physical starts passed boundary/context/opcode/overlap/code-data/exact-complement checks. Input and maintained game.asm/symbols.inc hashes verified unchanged; prior byte-identical commentary verification remains valid. Current readability complete for unchanged accepted map; editorial audit pending.

Ready R002-LOCAL-CONTRACTS/R002-TEXT-TERMINAL and new R002-STRUCTURAL-DATA; histories/pass outcomes preserved in leads.json. Fully packaged primary findings, reviewable code/data, recipes, ledgers and actual residual reasons in redirect/r002-a; compact handoff handoffs/round-002-redirect.md. Explicit transient metadata/material/text bodies included, fixed all-value context lifts separate from finite valid script/text/metasprite and no-Start normal-return preconditions. No natural selector/universal X/SP claim. Credits now visited artificially through new source-guided gate/delay shortcut; natural depletion/script completion/final reset unproved, exact scenarios/captures/snapshots retained. No terminal exhaustion claim.

Final authoritative bridge session53393 (analysis/redirect/r002-a/server.py) loads accepted state on startup, server-init.json and bridge-final-validation.json confirm successful load/validation; emulator not started there. Prior43574 exited143. Private probes/closure processes finished; no competing writer. Toolkit1confirmed NES-001,0suspected,0missing,no blockers; toolkit-issues.md. Disk27GiB free/scratch8KiB. No ROM/toolkit/source/map edits, archive/publication/cleanup/deletion.


## Round 003 disassembly — independent review started
Combined r002-a batch under review against primary consumer/control/stack/bank evidence and exact bounds. Accepted state remains382569/393232;10663unknown. Bridge session53393 is unavailable to this worker and no configured server was found; restarting the configured binary via existing local bridge. Maintained commentary/source preserved.

### Round003 review checkpoint
Independent combined-batch review supports7195 Static Code+1418 Static Data, with named finite-input/stack/bank/no-Start limits retained. Fresh3490-view/3200-start decode consistency audit passed192runs, zero conflicts; primary review in round-003/review.md. Additional1314bytes in70 bounded positive non-code fragments reviewed against actual supported references/full patterns/adjacent boundaries, splitting mixed code tails; not yet annotated. Excluded coherent18EE6 code and irregular unsupported short fragments. Proceeding to annotation/save/export/verification; accepted count still382569 until saved.


## Round003 disassembly complete — bounded easy gains

ROM classification: 99.81% (392502 / 393232 bytes classified; 730 bytes unknown).

Accepted7195 Code+1418 Data from complete independently reviewed r002-a batch; connected1320 additional Data bytes (70bounded parameter/pattern fragments1314bytes plus6ASCII bytes), all Static. Total gain9933bytes; total Code52848, Data/other339654. Exact44-range unknown complement: round-003/unknown.json; per-bank counts and unique coverage: round-003/counts.json.

| Bank | Classified | Unknown |
|---|---:|---:|
| PRG 0 | 8117 | 75 |
| PRG 1 | 8192 | 0 |
| PRG 2 | 8192 | 0 |
| PRG 3 | 8192 | 0 |
| PRG 4 | 8192 | 0 |
| PRG 5 | 8192 | 0 |
| PRG 6 | 8192 | 0 |
| PRG 7 | 8192 | 0 |
| PRG 8 | 8053 | 139 |
| PRG 9 | 7978 | 214 |
| PRG 10 | 8163 | 29 |
| PRG 11 | 8191 | 1 |
| PRG 12 | 8143 | 49 |
| PRG 13 | 8185 | 7 |
| PRG 14 | 8145 | 47 |
| PRG 15 | 8023 | 169 |
| Header | 16 | 0 |
| CHR0–31 each | 8192 | 0 |

Primary review round-003/review.md separately establishes finite scene/sports selector and parameter bounds; paired metadata/material/collision/text/sprite returns; effective transient10/11 and6/7 views; fixed all-value control proofs versus finite valid-list/text/stack and no-new-Start83D9 conditions. Every proposal stays Static; natural selection/termination is not asserted. Fresh consistency audit checked3490 execution views/3200physical starts in192runs without conflicts. easy-data-review.md retains exact bounded positive data/reference/neighbor inspection and mixed-tail exclusions. Final localized ASCII misako6-byte fragment has no asserted author/purpose.

All three ready R002 leads verified with histories preserved; new R003-RESIDUAL-CONTRACTS is open with narrowed methods for exact residuals. Remaining sound/inline-stack/returned-bank/display contracts and small mixed fragments go to redirect after commentary. No terminal exhaustion claim. Durable broad progression including reunion/joke/staff credits reused; no unchanged replay/emulator start. Natural boss depletion/final reset unresolved.

Recovery: shared scratch transport exposed two hidden phase servers consuming requests; successful responses initially split the batch. Intermediate pass-003-accepted is explicitly superseded/incomplete despite byte-identical rebuild; retained. Isolated phase-private round-003/rpc restored immutable pass002baseline and deterministically reapplied the batch. Final live map (all pages), saved state and export match exactly; previous classifications and every accepted byte/view preserved, final-audit.json passed. Original53393 and replacement50536 stopped130. See bridge-isolation.md; environmental transport ownership issue, no new toolkit defect. pass-003-final was coherent before final6-byte ASCII gain; final authoritative checkpoint is pass-003-verified, hashbcb907de6f1c15fdc245da5decc63cb22ed81e8be2eeb08ea06a88262f2f21e1, freshly validates/generates and byte_identical:true (analysis/pass-003-verified-verification.json).

Maintained commentary/source hashes unchanged; carry741 semantic entries/3194labels/1433reviewed records to new baseline before full current-source readability review. New code/data readability pending; final editorial audit pending. Input/toolkit unchanged, no publication/archive/cleanup/deletion. Toolkit1confirmed NES-001,0suspected,0missing features,no blocker; [toolkit-issues.md](toolkit-issues.md). Disk26GiB free; scratch checked small. Private server stopped at handoff.

## Round 003 current-source readability complete

Current verified baseline matches pass-003-verified, map SHA256 bcb907de6f1c15fdc245da5decc63cb22ed81e8be2eeb08ea06a88262f2f21e1. Classification remains 392502/393232 (99.8143589534931%), including 52848 code bytes; 730 bytes in44 ranges remain unknown. Readability is complete for all currently classified source; whole-ROM classification and final editorial acceptance remain separate.

Entire prior commentary preserved at analysis/round-003/commentary-history-pass002 before fresh preparation. All741 useful prior semantic entries retained;20541 prior instruction starts exactly match fresh baseline at physical offsets. Prior same-role ranges carry review credit, while changed data/code dependencies and source locations were reconciled. Adapted recipe reads fresh before/game.asm and never copies stale assembly. All7195 new code bytes in banks8–15 and new data/pattern/consumer evidence inspected. Current source has864 semantic entries,3645 code labels,1495 reviewed physical records and1012 meaningful units.87 short continuations have local control/state explanations.

Examples: stage result/restart and progression-grid navigation, scroll-compensated presentation actors and paired row transfers; finite scene/controller phase machines; all ten sports animation handlers and direction/waypoint arrays; actor resource-cache management, material profiles, recursive metasprite stack restoration and prepared text option zero. Corrected inherited metadata aliases: B1CB supplies sprite and B257 vertical velocity, with D129 reads in effective physical10/11. Added cache, grid, component and row-channel symbols without changing addressing widths or bytes.

Source explains finite initialized index/list/text/stack conditions and conditional no-new-Start83D9 return. Unknown meanings remain explicit in source and uncertainties.md: precise actor identities, generic resource splits, shared flags, natural boss depletion/terminal selection and residual contracts. No new structural annotations, no runtime replay and no ROM/toolkit changes. R003-RESIDUAL-CONTRACTS remains open; no new lead or exhaustion claim.

Fresh final verify byte_identical:true after final source edits; reading-after.asm refreshed afterward. Exact hashes, counts, carry checks and completed frontier: analysis/round-003/commentary/final-checkpoint.json, coverage.json, final-unknown-counts.json and frontier.json. Final editorial audit remains pending and was not invoked. Recipes remain local; do not rerun build_source.py after later manual edits without reconciling them because it reconstructs source and resets review statuses. Disk26GiB free; scratch48KiB; no cleanup/deletion/archive/publication.

## Round003 redirect r003-a started
Current-source commentary gate met. Exact pass003verified730bytes/44slices; reviewing localized predecessor/selector/stack/returned-bank contracts and independent small fragments. Durable frontier analysis/redirect/r003-a/frontier.md. No server or map/source edits.

### Round003 redirect localized constraints
Fresh configured decoder inspected all44 exact residual ranges in r003-a/fresh-decodes.json/.asm; read-only server loaded current state and exited normally, no live handles. Corrected biased8B91 single-pointer2bytes and type23..29 shared-family split pointers807E14bytes now independently supported. Sound75-byte fallthroughs require F9 channel RAM invariant rather than prior blanket indirect-write rejection; player133byte tails require finite9DFD normal-return composition. Collectible/sports/camera finite dispatch summaries and E910/E95F paired camera/stack/brightness flow being checked. Durable findings.md holds primary claims; no annotations, no arbitrary entry or natural reachability claim.

### Round003 redirect supported combined proposal (unaccepted)
Current package r003-a proposes651 Static Code+75 Static Data=726bytes of actual730unknown; accepted0, map unchangedbcb907de. Hypothetical residual4 isolatedRTS bytes only if entire batch survives independent disassembly. reviewable-code-proposals.json/reviewable-data-proposals.json contain exact physical boundaries/context; findings.md distinguishes anchored finite-dispatch/callback returns from independently supported unreferenced helper role contracts. No natural caller/selector claims. Fresh44-range decode and summary-audit finite handlers complete; final exact-view audit pending. Remaining isolatedRTS at8624/91DB/A2AA/A55B are not claimed from decoding/pointer absence. Local helper caveats include8A25 code-alias byte source8E76,93E9 unvalidated deferred9389 script, valid bounded palette/queue/actor/strip inputs, soundF9 boundedRAM and scene/map stack pairing. Current readability remains complete for unchanged accepted map; next accepted baseline requires commentary, including localized CBA2 saved source-pointer correction.

### Round003 redirect r003-a complete_ready_batch
Final combined651StaticCode+75StaticData=726unique proposed bytes;0accepted, authoritative map still392502/393232classified99.81%,730unknown44ranges. Fresh configured decode audit299starts/30exactviews plus currentmap.validate passed; input/map/state/maintained-source hashes recorded. Exact full residual ledger and hypothetical4isolatedRTS alternatives preserved. R003-RESIDUAL-CONTRACTS ready/history appended; handoffs/round-003-redirect.md and redirect/r003-a/results.md package coherent primary evidence/recipes. All identified concrete useful connected and independent local methods pursued; no terminal exhaustion, arbitrary roots, natural-selection or observed-execution claim. Next independent disassembly then full new-source commentary/redirect; current unchanged-source readability complete, final editorial pending. All owned read-only subprocesses closed, no live handles/emulator. Toolkit1confirmedNES-001,0suspected,0missing,no blocker,no new issue. No ROM/toolkit/map/state/source edits/regeneration or cleanup/deletion/archive/publication.


## Round004 disassembly complete — supported residual batch

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

Exact percentage99.99898278878626%; rounded100.00% does not mean completion. Accepted651 Code+75 Data=726 unique bytes, all Static, after independent primary consumer/semantic sibling/entry/control/stack/bank/bounds review in round-004/review.md. Total Code53499, Data/other339729. Fresh configured decoder checked299 instruction starts in30 exact views. Prior classifications and every prior/new Code view preserved; live/save/export equal, ROM and maintained source unchanged (round-004/audit.json). Current source commentary must carry864 semantic entries/3645labels/1495reviewed records and cover this new baseline; correction needed: actual CB7D saves source high/low before CBA2 restores them. No source regeneration in this phase.

| Bank | Classified | Unknown |
|---|---:|---:|
| PRG 0 | 8192 | 0 |
| PRG 1 | 8192 | 0 |
| PRG 2 | 8192 | 0 |
| PRG 3 | 8192 | 0 |
| PRG 4 | 8192 | 0 |
| PRG 5 | 8192 | 0 |
| PRG 6 | 8192 | 0 |
| PRG 7 | 8192 | 0 |
| PRG 8 | 8192 | 0 |
| PRG 9 | 8192 | 0 |
| PRG 10 | 8192 | 0 |
| PRG 11 | 8192 | 0 |
| PRG 12 | 8190 | 2 |
| PRG 13 | 8190 | 2 |
| PRG 14 | 8192 | 0 |
| PRG 15 | 8192 | 0 |
| Header | 16 | 0 |
| CHR0–31 each | 8192 | 0 |

R003-RESIDUAL-CONTRACTS verified full supported batch. Sound F9 RAM-record invariant, finite dispatch normal-return families and paired C839/CFD8 bank/source-stack contracts accepted with bounded valid game inputs.8A25 reads code alias8E76 without valid-stage assertion;93E9 stores deferred9389 script pointer without validating stream. Native callback conventional normal return/restored bank, prepared opcode0 only. No observed/natural reachability extension.

Four isolated60 bytes remain unknown: physical99892(bank12:8624),102891(bank12:91DB),107194(bank13:A2AA),107883(bank13:A55B). No supported no-op/data discriminator in bounded current-source/finite-consumer review. Existing alternatives review r003-a/isolated-return-review.md remains sound and localized. No connected easy gain omitted; broad progression checklist including artificially reached reunion/joke/credits reused without unchanged replay. Not terminal exhaustion: commentary then redirect must assess residuals and current evidence.

Saved state/export, map.validate success and unique checkpoint pass-004-verified validate/generate/verify byte_identical:true. Map SHA2565438c777c46cc932e0a18f606b8bfc1a8850db25bad015fe6a795cbcc9059edf; analysis/pass-004-verified-verification.json. Per-bank counts and exact unknowns round-004/counts.json/unknown.json. Incomplete classification and final editorial audit pending. Toolkit1confirmedNES-001,0suspected,0missing,no blocker; no new issues; [toolkit-issues.md](toolkit-issues.md). Configured direct owned subprocess exited0; no live server/emulator handles. Disk26GiB free, scratch48KiB; no cleanup/deletion/archive/publication or ROM/toolkit changes. Handoff handoffs/round-004-disassembly.md.

## Round004 current-source readability complete

Classification remains 393228/393232 (99.99898278878626%, displayed 100.00%): four isolated bytes remain unknown. Entire prior commentary preserved at analysis/round-004/commentary-history-pass003 before fresh preparation. All864 prior semantic entries retained:839 unchanged and25 revised for concrete stale gap/dependency descriptions, including CBA2. All23741 prior instruction starts match the fresh physical baseline;392506 same-kind physical bytes carry prior review (including explained unknowns). Fresh-source recipe preserves useful prose and addressing modes, with no stale assembly copied. Exact40 accepted intervals inspected:651 code and75 data bytes. Current895 semantic entries,3707 labels,1495 reviewed scaffold records,1053 reviewed units,37665 source lines. No pending current-source readability gaps.

New explanations cover bounded RAM sound commands, finite-dispatch tails, stage code-byte alias selection, companion pointer/position setup, controller movement, palette/formatter/script helpers, paired map/source/stack restoration, transition brightness loops and busy delay. Every new data fragment has consumer/format/boundary notes; generic fragments retain precise unresolved selector/schema limits. Source retains 8A25's code alias $8E76 and deferred/unvalidated $9389 script, normal native-return/restored-bank and narrow prepared-opcode-zero contracts, finite valid actor/channel/palette/map/list/queue geometry and stack requirements. All four unknown bytes have honest local boundary notes.

Concrete evidence-summary corrections: CB7D pushes source high then low before D7C0; CBA2 restores low/high and returns, rather than consuming caller return bytes. Special entry without this stack layout remains unsupported. B927 increments $0402 ActorImmunityCounter, not $03CF ActorLocalCounter. 8A4E writes $0310 StagePostInitFlag, not PresentationMode $039B; exact game meaning of $0310 remains unresolved. Classification roles/bounds are unaffected. Removed stale older claims that now-classified continuations remain opaque; preserved substantive mechanics and uncertainty.

Fresh final verify byte_identical:true after final source edits; reading-after refreshed. Exact hashes, carry checks and inventory: analysis/round-004/commentary/final-checkpoint.json and coverage.json. Final editorial audit pending, not invoked. R004-ISOLATED-RETURNS remains open; no terminal exhaustion claim. No runtime/server, ROM/toolkit edits, cleanup/deletion/archive/publication.


## r004-a redirect — terminal incomplete pending coordinator review
Current pass-004-verified393228/393232classified exact99.99898278878626%,4unknown; source readability complete895semantic3707labels1495records1053units, final editorial pending. Fresh bounded primary neighbors/finite consumers and code/data alternatives review in redirect/r004-a/rejection-review.md. Exact residual99892bank12:8624,102891bank12:91DB,107194bank13:A2AA,107883bank13:A55B, all60. Actual controller rawA55B means RTS destinationA55C; isolated return role remains ambiguous. Shared808C/80CF have independent finite family records; caller presence is not universal. No currently useful supported revised test/connected or independent continuation, zero proposed/accepted/ready. Terminal incomplete is workflow outcome, not completion/blocked. Coordinator must inspect primary artifacts and reasoning. Fresh configured map.validate ok, source/map/state/ROM unchanged; subprocess exited0, no runtime. Source stale3122 phrase reserved for coordinator editorial. Existing toolkit1confirmedNES-001,0suspected/0missing,no blocker/no newissue. No source regeneration/ROM/toolkit edits/cleanup/deletion/archive/publication.

## Final editorial accepted; classification terminal incomplete

Configured final audit passed1495 reviewed regions/1828 reviewed unit records,editorial_audit:true,byte_identical:true; reading-after refreshed. Targeted quality fixes and physical inventory reconciliation are in commentary/editorial-audit.md. Current source/map/state/ROM hashes verified; frozen baseline unchanged. Classification393228/393232 with4unknown remains terminal incomplete, not whole-ROM complete. No pending editorial/readability gaps. Handoff:analysis/handoffs/final-editorial-acceptance.md; exact hashes:analysis/round-004/commentary/final-editorial-checkpoint.json. No archive/publication/cleanup/deletion or ROM/toolkit changes.


## Coordinator terminal handoff
Four sequential rounds and final primary rejection review completed. Workflow
terminal incomplete, not ROM classification complete or blocked.
ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).
Final editorial audit accepted1495regions/1828units, fresh byteidentity/read refresh.
Current store/export validated; pass-004-verified remains authoritative.
See final-handoff.md, coordinator-rejection-review.md and final-verification.json.
Archive preparation/document accounting only; no archive or cleanup executed.

## Round 005 user-directed residual fallback — disassembly complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Explicit user override authorized generic Data fallback only if fresh exact residual
complement was at most 10 bytes. Preflight verified exactly 99892, 102891, 107194,
107883, each length 1, all $60 (PRG12:$8624/$91DB; PRG13:$A2AA/$A55B in effective
[12,13,14,15]). Configured map.annotate assigned only these four bytes Data with
Manual provenance, unknown meaning and explicit user-directed/not structurally
proven rationale. Prior code/data ambiguity and all rejection evidence remain valid
and preserved; no structural or reachability proof was invented. Internal-map
classification is now complete by manual convention; evidence-backed prior bytes
remain393228 and manual fallback bytes4. Full evidence-backed structural completion
is not claimed.

Round005 input pass-004-verified; output pass-005-user-fallback-verified. All prior
regions/views/evidence exactly preserved; live/save/export equal. Configured map
validation, fresh generation and byte-identical verification passed. Artifacts:
round-005-fallback/preflight.json, annotations.json, audit.json, counts.json;
pass-005-user-fallback-verified-verification.json. Compact handoff:
handoffs/round-005-fallback-disassembly.md. R004-ISOLATED-RETURNS ambiguity is retained
as historical uncertainty, superseded operationally by the explicit manual override;
no new lead/research or observed execution. Current maintained source unchanged;
commentary must reconcile four local notes and refresh current-baseline editorial
verification. No redirect requested.

Toolkit1confirmed NES-001,0suspected,0missing,no blocker; toolkit-issues.md unchanged.
Owned server exited0; no runtime. Disk26GiB free/scratch48KiB; no cleanup/deletion,
archive/publication, ROM/toolkit edits or external sharing.

## Final coordinator acceptance — explicit batch fallback

The prior turn's terminal incomplete handoff was useful completed work, not a running process. This continuation applied the explicit user exception without reopening residual redirect research. Separate sequential workers completed fallback disassembly then current-source commentary/final editorial acceptance. Exact preflight verified four residual one-byte ranges at physical offsets99892,102891,107194,107883 (all$60); the <=10-byte gate passed. Supported map.annotate assigned generic Data/Manual with unknown meaning and explicit user-directed/not-structurally-proven rationale. No-op entry, redundant return and literal alternatives remain unresolved. Prior reviews and evidence were preserved, not converted into a new proof of Data. Final retention record: round-005-fallback/final-fallback-record.md.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
This includes393228 prior evidence-backed bytes and4Manual fallback bytes; it is not wholly evidence-backed structural completion. Authoritative pass-005-user-fallback-verified state/export/checkpoint agree. Fresh byte-identical checkpoint and strict final commentary audit passed1495physical records/1828unit records. Full current-source readability complete, no pending editorial gaps. Four map records reconciled;12source comment lines changed, prior symbols/instructions/units preserved. Entire prior commentary retained under round-005/commentary-history-pass004; previous terminal conclusions retained under pre-fallback-terminal.

Coordinator independently checked exact full-ROM interval partition, zero unknown complement, exactly four new Manual Data regions, exact preservation of every prior map region, equality of state/export/checkpoint/commentary baseline/state/source mapping, every final-editorial-checkpoint hash and direct equality of freshly rebuilt commentary/source/image.nes with input/game.nes. Configured store/map validation both returned ok:true. Final audit hash/source identity match; reading refreshed. Final handoffs and substantive inventory review inspected. No other blockers or required work remain. No full hardware/game compatibility or resolved natural reachability claim.

Inspected toolkit scripts/archive.py FINAL/document selection contract read-only. archive-options.json includes final fallback record, final conclusions and handoffs;77Markdown paths accounted, no unrecognized documents. Only duplicate historical instruction scaffolds omitted. Final results: final-handoff.md and final-verification.json. Toolkit report unchanged:1confirmedNES-001,0suspected,0missing,no blocker. No ROM/toolkit edits, archive, deletion, cleanup, publication or external sharing performed. Workflow complete under explicit user fallback authorization; retention preparation only.
