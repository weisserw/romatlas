# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 01 — disassembly in progress
Baseline established with `python3 run.py inspect` and `baseline`; maps/baseline.json and generated/baseline rebuild byte-identically (analysis/baseline-verification.json). ROM: mapper 1, PRG 131072 bytes, CHR 131072, header 16; T=262160. No baseline bytes count as classification.
Startup traced for 90 frames from reset. Actual reset CPU $FFF1 maps physical 131073 with effective banks [0,1,14,15]; first mapper reset switches subsequent startup to [12,13,14,15]. Frame 90 shows GHOUL SCHOOL copyright/licensing screen. Evidence: analysis/evidence/round01/rpc.jsonl, title.png, analysis.contexts.json and analysis.coverage.json; persistent snapshot current.snapshot. Frontier: classify observed instruction slices with exact contexts, validated vectors and CHR/header; then pass startup delay and inspect title/gameplay. No ready leads initially. Toolkit not changed.

Startup closure accepted 1093 additional static code bytes via validated direct JSR entries and mapper-safe RAM indexed-store continuations; 47 maximal uniform non-code runs (34944 bytes) classified generic Static Data after boundary/neighbor and code-conflict inspection. Exact records in uniform-data.json; no fill semantics asserted. Current map has 3181 code bytes, 166038 data/image/header bytes. Long logo/title demo sequence still being crossed with Start pressed/released at bounded intervals; snapshot advance.snapshot frame1940. Attempted Start pulses at frames390/1012/1334/1636/1938 did not yet demonstrate gameplay; screenshots retained. This is a progression obstacle, not evidence of dead code.

Corrected controller API reached natural Room001 entrance (correct1.png/correct3.png), persistent corrected.snapshot frame2740. Correct input scenario from advance.snapshot frame1940: four repetitions of buttons=[start]100frames / buttons=[]100frames. Start inventory confirmed (action2.png) after movement/jump/weapon sampling. Current bounded route holds right+B for three200frame segments with intermediate snapshots/RAM captures; then short traced sample. Source controls/routes recorded gameplay.md. Toolkit NES-001 documented mismatch retained; earlier ineffective presses are superseded rather than evidence gameplay inaccessible.

Natural gameplay route traced 3766 contextual /3174 physical instruction roots (route-contexts.json), no aggregate drops. Accepted static connected closure added7653 code bytes; total current code10834. Corridor enemy obstructs progress. Source/RAM inspection identifies actor position $04DA/$04EA (low/high); room width $077B=8 pages. Testing supported east-edge transition shortcut from clean route.snapshot by RAM[$04DA]=$F0, RAM[$04EA]=$07, right+B30frames. Edits and observations artificial; room selector not yet established.

Transition request accepted: active room045E became3, desired0460=3, width3, X0015 (transition screenshot20frames still blank/fading). Bounded run_until from clean route.snapshot after045F=1,0465=4 matched main PC$c0c2 in9910operations, frame3411, stack$FF, effective banks[0,1,14,15]; saved preinit.snapshot. This is an understood initializer entry reached through existing stack/control flow, no register injection. Changing desired0460 at this point then advancing normally supports arbitrary-room experiment; current batch branches room4,92(lockers),94(weights),98(office/Reaper),104(library),91(rooftop),129(final) separately from this snapshot, preserving exact patches and captures. All are artificial-state experiments; source room meanings hypotheses until frame confirmation.

Broad progression results: frame-confirmed artificial Room004 hall,092 lockers,094 weight room,098 office/Reaper,104 library and129 boiler room/final boss/Samantha. Jump/bat movement exercised in each through normal initialization. Room091 rooftop attempted but fell into lives/death screen by final capture; no sustained roof visit claim. Special scene$D0 initialized from same preinit entry produces ending couple outside school/fireworks (ending1.png). This is an artificial ending-screen visit, not proof of boss defeat, rescue flags or natural win. scenarios.json now records exact branch recipes and every milestone. New contexts undergo bounded connected static closure before final checkpoint; no other phase started.

## Round01 disassembly completed — incomplete ROM

ROM classification: 68.87% (180561 / 262160 bytes classified; 81599 bytes unknown).

| Bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 0 | 0 |
| PRG00 | 0 | 104 | 0 | 8088 |
| PRG01 | 0 | 2425 | 0 | 5767 |
| PRG02 | 0 | 5548 | 0 | 2644 |
| PRG03 | 0 | 8177 | 0 | 15 |
| PRG04 | 1331 | 34 | 0 | 6827 |
| PRG05 | 0 | 2178 | 0 | 6014 |
| PRG06 | 2349 | 41 | 0 | 5802 |
| PRG07 | 2346 | 490 | 0 | 5356 |
| PRG08 | 919 | 0 | 0 | 7273 |
| PRG09 | 0 | 5258 | 0 | 2934 |
| PRG10 | 0 | 257 | 0 | 7935 |
| PRG11 | 0 | 760 | 0 | 7432 |
| PRG12 | 0 | 1637 | 0 | 6555 |
| PRG13 | 0 | 4883 | 0 | 3309 |
| PRG14 | 5011 | 0 | 0 | 3181 |
| PRG15 | 1494 | 4231 | 0 | 2467 |
| CHR00 | 0 | 0 | 8192 | 0 |
| CHR01 | 0 | 0 | 8192 | 0 |
| CHR02 | 0 | 0 | 8192 | 0 |
| CHR03 | 0 | 0 | 8192 | 0 |
| CHR04 | 0 | 0 | 8192 | 0 |
| CHR05 | 0 | 0 | 8192 | 0 |
| CHR06 | 0 | 0 | 8192 | 0 |
| CHR07 | 0 | 0 | 8192 | 0 |
| CHR08 | 0 | 0 | 8192 | 0 |
| CHR09 | 0 | 0 | 8192 | 0 |
| CHR10 | 0 | 0 | 8192 | 0 |
| CHR11 | 0 | 0 | 8192 | 0 |
| CHR12 | 0 | 0 | 8192 | 0 |
| CHR13 | 0 | 0 | 8192 | 0 |
| CHR14 | 0 | 0 | 8192 | 0 |
| CHR15 | 0 | 0 | 8192 | 0 |

Final structural totals: code13450, data36039, image131072. All180561 classified bytes have evidence metadata; remaining81599 are genuine unknown gaps. Runtime union5157 distinct physical opcode starts /11194 bank-context roots across natural and artificial scenarios; this is not byte-classification percentage. Static code does not assert natural reachability.

Saved analysis/state.json; exported maps/current.json; map.validate passed; new maps/pass-001.json and generated/pass-001 rebuild byte-identically. Verification analysis/pass-001-verification.json, mapSHA256 96c47494208a419fe19fafb7c7c5b73fd051b62031fc1ff612d9c195665cb4b9. Header/CHR physical identities preserved, input unchanged.

Handoff: analysis/handoffs/round01-disassembly.md. Evidence/counts and exact unknown complement: analysis/evidence/round01/counts.json. Connected static batches exhausted their supported direct-call/RAM-store roots without budget truncation; further table layouts, indirect selector/mapper contracts and room-specific progression need redirect research. This is ordinary easy-gain handoff, not terminal exhaustion. No full-ROM compatibility/readability/completion claim. Toolkit: one confirmed documentation/API mismatch NES-001, nonblocking workaround; analysis/toolkit-issues.md preserved. Scratch200KiB scale, evidence below200MiB, free22GiB at handoff; no cleanup/delete performed.

## Round01 commentary phase start

Input frozen maps/pass-001.json and generated/pass-001, verified by analysis/pass-001-verification.json; 180561 classified / 81599 unknown bytes. No prior commentary directory exists. Preparing first baseline, then reviewing ALL currently classified source, including every code fragment, data/image/header region and unknown-gap explanation. No classification edits or final editorial audit in this phase. Frontier: preparation and full initial inventory.

### Round01 commentary persisted source batch

Full current code inventory read: 6169 accepted instruction regions, 13450 code bytes, 110 contiguous physical islands. Persisted 310 routine/block units in analysis/commentary/units.txt and commentary/review.json, shared RAM/hardware symbols and bank-context-resolved transfers in commentary/source/game.asm. Added local boundary/uncertainty notes to all binary ranges. Classified map and internal state unchanged. First post-edit commentary verification passed byte-identically; report commentary/verification.json. Frontier: refine branch symbols, cross-check prose and aliases, finish data metadata and uncertainty notes, then fresh verification/reading refresh. No final audit performed.

### Round01 commentary completed current-source scope

All 180561 classified bytes and 150 unknown gaps have source role/uncertainty explanations. Reviewed all 6169 accepted instructions; 311 meaningful units, symbolic routine/branch/hardware/RAM/field/table operands. Covered sprite renderer, signed fixed-point actor motion/contact, room/layout/transition and column streaming, PPU/HUD/NMI/raster work, music/SFX, scene scripts, inventory and artificial celebration. No remaining current-source readability ranges. Structural unknown remains81599 bytes; no classification edits. Final editorial audit remains pending.

Fresh commentary/verification.json: ok=true, byte_identical=true, original SHA256 unchanged; source game.asm SHA2568d670e949391d29780abad65923e532ee3f3309906d93ab96bb80c9e5b9285e4. Refreshed commentary/reading-after.asm after final edits. Frozen before/map/state retained. Review-scaffold integrity and source references checked in analysis/commentary/round01-review-check.json.

Next frontier: redirect from analysis/handoffs/round01-commentary.md and commentary/uncertainties.md, including room/layout/exit consumers, actor/scene stream contracts and reset-template structure. Correct actor behavior pointer byte order (high then low); CHR source corrects tile count to8192 without overwriting historical16384 evidence wording. No new toolkit findings; existing NES-001 nonblocking. No archive/publication/audit/deletion/toolkit/ROM edits.

## Round01 redirect phase start

Attempt analysis/redirect/round01-a01; input pass-001 180561 classified /81599 unknown. Full current-source commentary gate met; final editorial audit pending. Investigating layout geometry, actor/scene contracts and replicated resets as combined batch; map/state/source unchanged. Available disk22GiB; scratch228KiB.

### Round01 redirect intermediate structural constraints

Durable findings analysis/redirect/round01-a01/findings.md, layout-constraints.json, streams.json and target-decodes.json. Counted layout blocks, bounded celebration script and actor stream/handler contracts yield combined supported candidates; map/state unchanged. Set5 record36 overlap localized. Frontier: special-scene entries/ticks and remaining script setter calls, then static auxiliary/streaming continuations and unknown ledger/proposal packaging. Research active, not exhaustion.

### Round01 redirect connected closure

Saved scene-streams.json:3 caller-stack roots fully parse physical1DF28..1E2FB979bytes, two finite zero-ended scripts and celebration loop. Actor investigation corrected biased stream row0 overlap (documented findings.md);16 actual records plus terminator, additional actor30 two-record stream and carry handlers, known spawn type4F downstream body and velocity tables supported. Scene handler/auxiliary/camera continuation code proposals inspected statically. Exit pointers bound physical495C..4FCA with6+4*k record grammar and uniform-data endpoint. Frontier now combined proposal/ledger/recipes; no map edits.

### Round01 redirect completed combined proposal

Ready R1-L01..R1-L06 in analysis/leads.json; proposed42796 currently unknown bytes, accepted0. Exact unchanged complement81599/150ranges in analysis/redirect/round01-a01/unknown-ledger.json, proposed intervals/contexts in proposals.json. Handoff analysis/handoffs/round01-redirect.md. Layout/exit arithmetic and record constraints,3 scene scripts+handlers/screens, actor biased-stream/spawn paths, replicated resets and room/camera continuations investigated. Boundary audit removed prior RTS at biased animation origin8B06 and excluded logical stream row0 overlaps; history retained. All map/state/pass hashes unchanged96c47494208a419fe19fafb7c7c5b73fd051b62031fc1ff612d9c195665cb4b9; source/ROM unchanged checks.json. No classification/readability completion or natural reachability claim; next independent disassembly. No new toolkit findings; NES-001 persists. No archive/publication/deletion/toolkit edits.

## Round02 disassembly phase start

Restoring pass-001 internal state:180561 classified /81599 unknown. Independent review of ready R1-L01..R1-L06 combined42796-byte proposal against primary bytes/consumer contracts is active; accepted new0 at phase start. Frozen commentary remains unchanged. Frontier: verify layout, actor biased origins, scene ABI/copy lengths, mapper-reset contexts and connected static closure; then new pass-002 validation/rebuild. Existing broad artificial progression recipes and captures will be reused rather than replayed unchanged.

### Round02 supported combined batch accepted

Independent primary validation accepted42796 previously unknown bytes: R1-L01 35279, L02 575, L03 108, L04 1205, L05 5552, L06 77. Saved analysis/state.json and maps/current.json; map.validate passed. Current223357 classified/38803 unknown (85.20%). All additions Static; no new observed/natural reachability claim. Findings/validation/annotation records analysis/evidence/round02/. Frontier: bounded supported return/mapper continuations and direct-call closure, then pass-002 verification. CHR evidence appends correction8192 tiles; historical wording retained. Frozen commentary untouched.

## Round02 disassembly completed — incomplete ROM

ROM classification: 85.69% (224652 / 262160 bytes classified; 37508 bytes unknown).

| Bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 0 | 0 |
| PRG00 | 0 | 8192 | 0 | 0 |
| PRG01 | 9 | 8183 | 0 | 0 |
| PRG02 | 0 | 8192 | 0 | 0 |
| PRG03 | 9 | 8183 | 0 | 0 |
| PRG04 | 1331 | 34 | 0 | 6827 |
| PRG05 | 9 | 2184 | 0 | 5999 |
| PRG06 | 2839 | 174 | 0 | 5179 |
| PRG07 | 2355 | 496 | 0 | 5341 |
| PRG08 | 919 | 0 | 0 | 7273 |
| PRG09 | 9 | 5264 | 0 | 2919 |
| PRG10 | 0 | 8192 | 0 | 0 |
| PRG11 | 9 | 8183 | 0 | 0 |
| PRG12 | 0 | 8192 | 0 | 0 |
| PRG13 | 9 | 8183 | 0 | 0 |
| PRG14 | 5313 | 384 | 0 | 2495 |
| PRG15 | 1693 | 5024 | 0 | 1475 |
| CHR00 | 0 | 0 | 8192 | 0 |
| CHR01 | 0 | 0 | 8192 | 0 |
| CHR02 | 0 | 0 | 8192 | 0 |
| CHR03 | 0 | 0 | 8192 | 0 |
| CHR04 | 0 | 0 | 8192 | 0 |
| CHR05 | 0 | 0 | 8192 | 0 |
| CHR06 | 0 | 0 | 8192 | 0 |
| CHR07 | 0 | 0 | 8192 | 0 |
| CHR08 | 0 | 0 | 8192 | 0 |
| CHR09 | 0 | 0 | 8192 | 0 |
| CHR10 | 0 | 0 | 8192 | 0 |
| CHR11 | 0 | 0 | 8192 | 0 |
| CHR12 | 0 | 0 | 8192 | 0 |
| CHR13 | 0 | 0 | 8192 | 0 |
| CHR14 | 0 | 0 | 8192 | 0 |
| CHR15 | 0 | 0 | 8192 | 0 |

Accepted44091 new bytes:42796 from independently verified R1-L01..R1-L06 and1295 connected static closure. Totals code14504, data79076, image131072. All additions Static; existing Observed metadata preserved. Exact accepted records, byte validations, code decodes, unknown complement and checks analysis/evidence/round02/. Current unknown complement90 ranges/37508 bytes. Lead outcomes verified; no proposal remains accepted merely on redirect authority. Local exceptions preserved for layout set5 selector36, biased actor row0/animation RTS and mapper-reset post-store bank context.

Connected closure completed secondary-screen setup and return, room initializer/spawn parser/free-slot helper, exit/camera returns, actor4B and actor-facing velocity continuation, finite frame/velocity/mask arrays and bank1 room spawn records. Primary caller/stack/index/extent evidence summarized closure-findings.md. Clear repeated unselected33-byte record structure accepted independently from natural selection. No unchanged runtime experiments: scenarios.json already documents representative later rooms/final boss and artificial ending, failed rooftop and natural rescue remain explicitly unresolved. Further broad actor/sprite/audio/indirect dispatch and residual data contracts need redirect research; ordinary easy-gain handoff, not terminal exhaustion.

map.validate passed; state saved/exported; new maps/pass-002.json and generated/pass-002 verified byte-identically, analysis/pass-002-verification.json. Map/state/checkpoint SHA256e481bc94375e26ffc471404e3f7be616c164090e5255c684f106192683e148be; ROM unchanged. Frozen commentary source SHA256 remains8d670e949391d29780abad65923e532ee3f3309906d93ab96bb80c9e5b9285e4; next commentary worker must rebase/preserve its readable symbols/prose against pass002. Current generated new source does not claim completed commentary. CHR evidence correction8192 tiles appended while historical wording/pass001 retained. No new toolkit issues; existing NES-001 nonblocking controller API mismatch retained in analysis/toolkit-issues.md. Disk23GB free; no deletion/archive/publication/ROM/toolkit edits.

Handoff: analysis/handoffs/round02-disassembly.md.

## Round02 commentary in progress

Preserved complete pass001 commentary under analysis/round-02/commentary-before. Rebased only former unknown spans against pass002, retaining all311 prior units and drafting164 new code/data records for44091 accepted bytes. Coherent source rebuild byte-identical (hash1e9cb67f550f17f23e9e965ad4c9efd88044468b5060fdee991fe5f92473c8b7). Remaining dependency prose, specific data/branch naming, review locations and handoff verification/reading refresh; final editorial audit stays pending.

Round02 commentary complete:6481 reviewed current scaffold entries,502 units, all classified source readable;37508 unknown bytes retain honest boundaries. Final source verified byte-identically SHA256 703fa301de61c95c581772a6fcb6a0e091728a45ae2ea48ec2b54b487c098743; reading-after refreshed. Handoff analysis/handoffs/round02-commentary.md. Final editorial audit remains pending.

## Round02 redirect active

Attempt analysis/redirect/round02-a01 reads verified pass002 e481bc94375e26ffc471404e3f7be616c164090e5255c684f106192683e148be after full current-source commentary gate. Exact complement saved unknown-ledger.json:90 ranges37508 bytes; proposed findings only, accepted0. Primary decodes establish direct C45E CHR/OAM helper28 bytes, DrawActors missing two-slot drawing10 bytes, sound group remaining two actions20 bytes. Sprite descriptor15x17 and15-word table plus repeated pointer/grid objects provide independent extent route. Geometry pointers have actor6/7 context while sprite anchors/payload use4/5; set1 uses shared geometry/anchors, so16-byte geometry stride cannot bound its frame table (first payload9146 instead suggests43 entries). Earlier exploratory same-bank and set1-count premises corrected before proposal. Primary decodes and sprites.json persist; investigate actor/audio dispatch continuations next, then combine structural proposals. No classification/source/ROM edits or repeated gameplay.

Round02 redirect updated: analysis/redirect/round02-a01/findings.md records static actor120-row/finite audio dispatch closure, sprite15-set packing validation and music12-song bounded parse. graph-candidates.json now holds >5KB proposed static code; no map acceptance. Sprite anchor versus collision bank correction persisted; set1 independently43frame words while geometry16subset. Music parser48sequences/48patterns/347streams now zero errors after primary-source3-byte noise stride/8-bit doubled pattern-index correction. Frontier: union validation, actor secondary dispatchACAD/ACB3, fixed menu/text data and packaging; no repeated gameplay. Accepted0, unknown37508 unchanged.

Round02 redirect named avenues now researched in one connected batch: graph6778 candidate code bytes (3068 instructions), no overlap/invalid stops; independent sprite15-set/data packing, actor120dispatch and5 secondary nonnull handlers, all10 fixed-scene entry/update pairs, four-mode menu, SFX11immediate/26sequenced descriptors, and12song audio. Music pointer/event union continuous; response storage109x9 vectors corrects failed FF-stream premise. Fixed ASCII text and65 pointers validated mechanically. Accepted0; preparing exact proposal union/residual ledger and combined leads. Full details and corrected bank contexts in round02-a01/findings.md; unchanged37508 unknown until independent disassembly.

Round02 redirect complete, ready for round03 disassembly: R2-L01..R2-L04 propose37506 unique unknown bytes (7610code/29896data), accepted0. Map remains224652classified/37508unknown. Exact hypothetical residualCE09/DEEB singleRTS bytes2; no independent entry contracts, no terminal/completion claim. Final artifact checks preserve ROM/map/state/source hashes; all named productive sprite/actor/audio/fixed avenues researched, no pending graph continuation. Handoff analysis/handoffs/round02-redirect.md. Correction:65HUD pointers includeRAM048A+64ROMstrings endingCE64; alternate BIT/LDY entry overlaps2physicalbytes and requires careful source/map representation. See findings.md final boundary corrections and checks.json.

## Round03 disassembly active

Independent review of R2-L01..R2-L04 started from pass002. Frontier saved analysis/evidence/round03/phase.json. Preserve frozen current commentary and all prior evidence. Review primary consumers, physical identities, exact boundaries and finite structures before accepting proposals; single physical BIT/LDY overlap and unsupported singleton RTS returns require explicit handling. Saved broad later-room/ending scenarios will be reused without unchanged replay.

Round03 pre-annotation review complete: analysis/evidence/round03/findings.md and independent-checks.json support37506 proposed physical bytes7610code/29896data; accepted0 at review checkpoint. All candidate code independently redecoded with exact contexts; sprite/music/SFX/response/text structures independently checked. Single BIT/LDY storage representation selected. Two singleton RTS bytes remain Unknown after adjacent control/extent review. Ready to annotate supported union; no new gameplay execution or terminal assessment claimed.

Round03 accepted R2-L01: 16582 independently supported Static bytes; cumulative new16582. map.validate passed; internal state/export saved. Detailed annotations analysis/evidence/round03/accepted.json.

Round03 accepted R2-L02: 6762 independently supported Static bytes; cumulative new23344. map.validate passed; internal state/export saved. Detailed annotations analysis/evidence/round03/accepted.json.

Round03 accepted R2-L03: 11460 independently supported Static bytes; cumulative new34804. map.validate passed; internal state/export saved. Detailed annotations analysis/evidence/round03/accepted.json.

Round03 accepted R2-L04: 2702 independently supported Static bytes; cumulative new37506. map.validate passed; internal state/export saved. Detailed annotations analysis/evidence/round03/accepted.json.

## Round03 disassembly completed — incomplete ROM

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounded100.00% does not mean complete: exact2 unknown bytes remain.

| Bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 0 | 0 |
| PRG00 | 0 | 8192 | 0 | 0 |
| PRG01 | 9 | 8183 | 0 | 0 |
| PRG02 | 0 | 8192 | 0 | 0 |
| PRG03 | 9 | 8183 | 0 | 0 |
| PRG04 | 1454 | 6738 | 0 | 0 |
| PRG05 | 9 | 8183 | 0 | 0 |
| PRG06 | 7592 | 598 | 0 | 2 |
| PRG07 | 3182 | 5010 | 0 | 0 |
| PRG08 | 1084 | 7108 | 0 | 0 |
| PRG09 | 64 | 8128 | 0 | 0 |
| PRG10 | 0 | 8192 | 0 | 0 |
| PRG11 | 9 | 8183 | 0 | 0 |
| PRG12 | 0 | 8192 | 0 | 0 |
| PRG13 | 9 | 8183 | 0 | 0 |
| PRG14 | 5853 | 2339 | 0 | 0 |
| PRG15 | 2840 | 5352 | 0 | 0 |
| CHR00 | 0 | 0 | 8192 | 0 |
| CHR01 | 0 | 0 | 8192 | 0 |
| CHR02 | 0 | 0 | 8192 | 0 |
| CHR03 | 0 | 0 | 8192 | 0 |
| CHR04 | 0 | 0 | 8192 | 0 |
| CHR05 | 0 | 0 | 8192 | 0 |
| CHR06 | 0 | 0 | 8192 | 0 |
| CHR07 | 0 | 0 | 8192 | 0 |
| CHR08 | 0 | 0 | 8192 | 0 |
| CHR09 | 0 | 0 | 8192 | 0 |
| CHR10 | 0 | 0 | 8192 | 0 |
| CHR11 | 0 | 0 | 8192 | 0 |
| CHR12 | 0 | 0 | 8192 | 0 |
| CHR13 | 0 | 0 | 8192 | 0 |
| CHR14 | 0 | 0 | 8192 | 0 |
| CHR15 | 0 | 0 | 8192 | 0 |

Accepted37506 new unique bytes: R2-L01=16582,L02=6762,L03=11460,L04=2702;7610code/29896data. Totals code22114,data108972,image131072. Every addition Static; prior provenance preserved. Primary-byte,consumer,control/stack,finite-domain and packing review: analysis/evidence/round03/findings.md,independent-checks.json,proposal-decodes.json,accepted.json. All four leads verified independently; no proposal accepted on redirect authority alone. BIT100EA..100ED retains one physical region and explicit alternate LDY entry80DB contract in evidence; code decode interpretations retained separately. Mapper callbacksCC0D/E994 use4/5,EA48 uses6/7.

Exact residualsCE09/DEEB (CPU8DF9/9EDB,6/7) remain Unknown; narrowed adjacency and10119 instruction-view direct-edge audit found no supported incoming edge. Opcode60 alone does not discriminate return versus scalar separator. See residual-review.json and findings.md; no forced completion, unused/dead claim or terminal exhaustion assessment. Supported connected graph closure now reaches only already classified code or finite accepted structures; no concrete remaining direct-edge opportunity. Separate indirect/return contract research belongs to subsequent redirect after full current-source commentary.

Reviewed/reused deterministic saved progression through gym94,office98,library104,final boss129 and artificial endingD0, with representative jump/weapon inputs and accepted fetches in prior records. No unchanged replay or new execution claim. Rooftop unsuccessful and natural victory unresolved, unchanged; no productive changed shortcut tied to remaining bytes. scenarios.json now cross-links this review.

map.validate/save/export passed incrementally. New maps/pass-003.json and generated/pass-003 verified byte-identically; analysis/pass-003-verification.json. Map/state/checkpoint SHA2565b9357525e35ae6f54f0f3193d3b221b67b45ad64779a668df91b96d612020cd. ROM unchanged. Frozen complete pass002 commentary SHA256703fa301de61c95c581772a6fcb6a0e091728a45ae2ea48ec2b54b487c098743 remains untouched; additions require next full current-source commentary rebase/review. Final editorial audit pending. Existing NES-001 confirmed controller documentation/API mismatch nonblocking; no new toolkit issues or missing features, see analysis/toolkit-issues.md. Disk21GiB free; scratch228KiB. No ROM/toolkit edits, deletion/archive/publication.

Handoff: analysis/handoffs/round03-disassembly.md.

## Round03 commentary in progress

Full prior commentary preserved at analysis/round-03/commentary-before. Rebased all37506 newly classified bytes into independently maintained source, retaining502 prior units and adding140 coalesced physical-run units. All new instructions/data inspected against bounded structural evidence; source names and mechanical explanations saved. Review remains pending during verification, semantic anchor refinement and old dependency correction. Initial assembler check exposed one duplicate existing control label; renamed the new continuation without changing bytes. Final editorial audit pending.

Round03 commentary refinement batch:138 internal entry explanations and1625 physical anchors saved, including sprite grids/set descriptors, bounded music lists/events, SFX descriptors and all64 ROM strings. Corrected stale older unknown-gap claims and explicit history-shift wrap behavior; prior sound prose retained. Byte-identical rebuild passes with source9a9e01810eb07c0876475c39e59c8c10bcc18300bd804a60193d462c23df1e3a. Remaining: cross-reference symbols/context corrections, source inventory and review-location refresh, final verify/read.

Round03 commentary complete across all current classified source:37506 new bytes plus changed dependencies/older defects reviewed;9905 scaffold records/1849 units reviewed,502 prior units retained. Full physical source walk262160bytes; no classified readability gaps. Fresh byte-identical verification source36fa4083c9ac213e3d2f595859446e2693726b52d4c85b6bdf5e5247dccf3a10; reading-after refreshed and pass003 reading-before frozen. Exact2unknownCE09/DEEB remain unclassified; classification incomplete despite rounded100.00%. Final editorial audit pending. Handoff analysis/handoffs/round03-commentary.md; next coordinator phase redirect. Original ROM/map/state/toolkit unchanged.


## Round03 redirect round03-a01

Inspected decisive residual primary source/bytes and independently combined finite indirect target domains, actual return/stack producers, adjacent boundaries and bank context. No natural caller prerequisite; no generic-data inference from missing edges. Exact complement remains CE09/DEEB (2 bytes), no ready leads; map/source/ROM unchanged. Completed review proposes terminal incomplete pending coordinator independent assessment, with strongest orphan-return versus scalar interpretation and precise test scopes in analysis/redirect/round03-a01/findings.md. Exact frontier complete; no unchanged runtime replay. Full current-source readability remains complete; final editorial audit pending. Existing NES-001 confirmed nonblocking documentation/API mismatch; no new toolkit issues. Unchanged pass003/commentary verification retained.


## Round03 redirect correction round03-a02

Coordinator found a01 region-start inventory missed internal E443 scene-call trampoline. Completed a01 preserved unchanged; terminal rationale superseded. Corrected full decoder walk10119 instruction views yields20 indirect JMPs/257 stack ops/no JSR-next residual landing. Inspected actual three bounded scene scripts61/158/70 commands: none opcode10, writes do not rewrite script/stack, roots/jump closure retained. Reviewed20 missed PHA/PLA operations: paired saves/arguments, no return rewrite. No ready leads; exactCE09/DEEB unknown unchanged, map/source/ROM unchanged. Updated compact rejection review and primary artifacts analysis/redirect/round03-a02/findings.md await independent coordinator assessment. Current readability complete/final editorial pending. No new toolkit issues; existing NES-001 nonblocking.

## Coordinator terminal assessment and final acceptance

Independently reviewed corrected round03-a02 rejection reasoning and decisive source/decoder/script artifacts after returning the missing E443 internal indirect producer for correction. Accepted justified terminal incomplete structural outcome: physical CE09/DEEB remain Unknown (2 bytes); no ready leads or interrupted useful frontier remain. See analysis/coordinator-review.md. This is not whole-ROM completion or blocked work. Final editorial acceptance is now active in a separate sequential worker; archive selection and final verification must be reconciled before orchestration handoff. No archive execution, deletion, publication or toolkit modification authorized/performed.


## Final editorial acceptance completed

Final current-source quality assessment reused1849sound reviewed units/9905scaffold records and corrected actual music-request naming/prose contradictions,27missing entry/commit names, pressed-control terminology and stale/repeated comments. Preserved previous source/metadata in analysis/final-editorial/before-editorial.tar.gz. Source references remapped and22891independently validated; old11137string-only unit references normalized to the same reviewed inventory records. Final commentary audit passed ok=true/byte_identical=true/editorial_audit=true and refreshed reading-after.asm. Source SHA256 38b707ad682c1d836eba094efc68be1e7f0aa6a4f1a166254aecef249257ecb7. See commentary/editorial-audit.md and analysis/handoffs/final-editorial.md. Structural terminal incomplete CE09/DEEB unchanged; ROM/maps/state/baselines unchanged. No archive/delete/publish/toolkit action; existing NES-001 nonblocking, no new issue.

## Terminal coordinator handoff — justified incomplete

Coordinator workflow complete at documented terminal INCOMPLETE outcome after sequential phase workers through round03 and corrected rejection review round03-a02. No interrupted useful frontier or blocking condition remains. ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown). Rounded percentage is not whole-ROM completion. Exact residual physicalCE09/DEEB remains Unknown under accepted evidence-policy review; reopening conditions preserved.

Final current-source editorial audit passed byte-identically, source38b707ad682c1d836eba094efc68be1e7f0aa6a4f1a166254aecef249257ecb7; all9905 scaffold records/1849 meaningful units reviewed and current reading copy verified. Independent configured release store/map validations passed. Final verification analysis/terminal-verification.json checks exact classified union/evidence, unchanged ROM/checkpoint/baseline identities, current verified source hash, source references and reading copy. Terminal handoff analysis/terminal-handoff.md.

Inspected scripts/archive.py document-selection contract; archive-options.json explicitly selects26 additional final Markdown documents and omits only6 duplicate historical instruction copies. All42 applicable Markdown files accounted, no final result omitted. Contract/accounting rationale analysis/archive-selection.md. Existing NES-001 nonblocking controller documentation/API mismatch; no new toolkit issue. No archive execution, cleanup, publication, workspace deletion, toolkit/ROM edits or broad commit performed. Internal state/source/assets/traces/checkpoints remain local; only supported ROM-free portable mapping is a sharing deliverable. Orchestration completion does not complete ROM classification.

## User-directed batch fallback disassembly — manual-fallback-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized this batch-only exception: independently verify the current physical complement; stop blocked without annotation if more than 10 bytes remain; otherwise annotate the remaining bytes generic Data of unknown meaning with Manual provenance. Independent unique-byte union from the internal map found exactly physical 52745 ($CE09), length 1, and 57067 ($DEEB), length 1. Both immutable bytes are $60, in physical PRG06; CPU aliases $8DF9/$9EDB under effective lower banks 6/7 (recorded context [6,7,14,15]). No additional ranges were annotated.

Prior evidence remains valid and preserved: round03/residual-review.json and redirect/round03-a02/findings.md describe bounded adjacent objects, full accepted-code direct/indirect/stack inventory and finite scene scripts. These checks did not distinguish orphan RTS code from scalar/separator data. The new Data assignments are intentional user-directed Manual fallback, not new Static or Observed proof; unknown meaning and code/data ambiguity remain explicit. No execution or natural reachability claim is added. Confidence 1.0 records confidence in the intentional manual assignment only. Prior terminal incomplete documents remain historical; this batch supersedes their current unknown count under explicit user authorization, not their evidence reasoning.

| Bank | Code | Data | Image | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 0 | 0 |
| PRG00 | 0 | 8192 | 0 | 0 |
| PRG01 | 9 | 8183 | 0 | 0 |
| PRG02 | 0 | 8192 | 0 | 0 |
| PRG03 | 9 | 8183 | 0 | 0 |
| PRG04 | 1454 | 6738 | 0 | 0 |
| PRG05 | 9 | 8183 | 0 | 0 |
| PRG06 | 7592 | 600 | 0 | 0 |
| PRG07 | 3182 | 5010 | 0 | 0 |
| PRG08 | 1084 | 7108 | 0 | 0 |
| PRG09 | 64 | 8128 | 0 | 0 |
| PRG10 | 0 | 8192 | 0 | 0 |
| PRG11 | 9 | 8183 | 0 | 0 |
| PRG12 | 0 | 8192 | 0 | 0 |
| PRG13 | 9 | 8183 | 0 | 0 |
| PRG14 | 5853 | 2339 | 0 | 0 |
| PRG15 | 2840 | 5352 | 0 | 0 |
| CHR00 | 0 | 0 | 8192 | 0 |
| CHR01 | 0 | 0 | 8192 | 0 |
| CHR02 | 0 | 0 | 8192 | 0 |
| CHR03 | 0 | 0 | 8192 | 0 |
| CHR04 | 0 | 0 | 8192 | 0 |
| CHR05 | 0 | 0 | 8192 | 0 |
| CHR06 | 0 | 0 | 8192 | 0 |
| CHR07 | 0 | 0 | 8192 | 0 |
| CHR08 | 0 | 0 | 8192 | 0 |
| CHR09 | 0 | 0 | 8192 | 0 |
| CHR10 | 0 | 0 | 8192 | 0 |
| CHR11 | 0 | 0 | 8192 | 0 |
| CHR12 | 0 | 0 | 8192 | 0 |
| CHR13 | 0 | 0 | 8192 | 0 |
| CHR14 | 0 | 0 | 8192 | 0 |
| CHR15 | 0 | 0 | 8192 | 0 |

Totals: Code 22114, Data 108974, Image 131072; exactly 2 new Manual Data bytes. All previous map regions preserved unchanged. Supported map.annotate, map.validate, map.save and map.export completed; retained RPC evidence analysis/evidence/manual-fallback-001/rpc.json. Fresh unique checkpoint maps/pass-004-manual-fallback.json and generated/pass-004-manual-fallback verified byte-identically: analysis/pass-004-manual-fallback-verification.json. State/current/checkpoint SHA256 072856e61c6f748849d21558b115356feffb90916539e1a7df916c871465990a. ROM SHA256 remains 3a97304139811404f0358fb2fbb904b252658630f56cf32753ddbbcca264b2fb.

Current commentary source remains untouched at SHA256 38b707ad682c1d836eba094efc68be1e7f0aa6a4f1a166254aecef249257ecb7; its previous audit predates these 2 annotations. Next sequential commentary worker must reconcile these bytes, retain the Manual caveat, and refresh full current-source/editorial verification before final acceptance. No redirect research, gameplay replay, archive/delete/publication, or toolkit/ROM edits. Existing NES-001 documentation/API mismatch remains nonblocking; no new toolkit issues found (analysis/toolkit-issues.md). Disk/scratch checks retained in counts.json. Handoff analysis/handoffs/manual-fallback-001-disassembly.md.

## Round04 commentary, final review and coordinator acceptance — complete with Manual fallback

Sequential workers completed disassembly fallback, full current-source commentary, then separate final editorial acceptance. Round04 input pass-003 and source 38b707ad682c1d836eba094efc68be1e7f0aa6a4f1a166254aecef249257ecb7; output pass-004-manual-fallback map/state/checkpoint 072856e61c6f748849d21558b115356feffb90916539e1a7df916c871465990a and final source 6c216b7c70581757a4ab1181b6351729fb5e9fd62ef7b0b6268552d70933cae7. No redirect lead consumed or produced; explicit user exception replaces further residual research. No required phase or useful frontier remains interrupted.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Exactly 262158 bytes retain prior Observed/Static classifications; physical CE09/52745 and DEEB/57067 (length 1 each) are user-directed Manual generic Data with unknown meaning. Prior orphan RTS versus scalar/separator ambiguity is unresolved. This completes coverage under the explicit at-most-10-byte exception, not evidence-backed proof of these two cells' role. Every prior region remains unchanged.

Full previous commentary preserved in analysis/round-04/commentary-before. Current-source inventory reconciled with updated map; all 9905 scaffold entries, 1849 meaningful units and 11137 embedded records reviewed. All 22891 reference occurrences across scaffold/top-level/embedded units resolve. No readability gaps. Handoff analysis/handoffs/manual-fallback-001-commentary.md; findings analysis/round-04/inventory.json. Separate final quality review inspected changed notes and neighboring contracts, reused sound prior review, found no further defect; strict configured audit passed ok=true, byte_identical=true, editorial_audit=true with fresh rebuild and refreshed reading copy. See analysis/handoffs/manual-fallback-001-final-editorial.md and analysis/final-fallback-editorial/.

Coordinator independent final verification passed: exact physical union with zero gaps/overlaps, only two Manual additions, all prior 9903 regions unchanged, current baseline/inventory/source identity, 21042 scaffold/embedded references, audit source hash and actual rebuilt ROM bytes, refreshed reading copy, configured release internal-store and portable-map validation. Fresh structural checkpoint also byte-identical. Evidence analysis/final-fallback/verification.json and reproducible checker verify.py. Original ROM SHA256 remains 3a97304139811404f0358fb2fbb904b252658630f56cf32753ddbbcca264b2fb.

Inspected archive.py contract and reconciled archive-options.json: 36 additional final Markdown documents selected, 9 duplicate historical instruction copies omitted; all 55 applicable Markdown files accounted. Final fallback record, final review and historical conclusions retained. Final handoff analysis/final-fallback/handoff.md; document accounting analysis/final-fallback/archive-selection.md and verification.json. Older terminal-incomplete documents remain historical and are superseded only as current-status conclusions. Disk22GiB free; scratch236KiB. Existing NES-001 nonblocking; no new toolkit issue or other blocker. No archive, deletion, cleanup, publication, toolkit modification or ROM byte change performed. ROM/source/assets/state/traces/checkpoints remain local.
