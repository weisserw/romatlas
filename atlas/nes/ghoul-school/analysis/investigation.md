# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round01 intermediate structural findings
Startup + direct-call/static RAM-store closure: current 10834 Code bytes, map state saved. Static reachability intentionally distinct from natural fetch coverage. Uniform data 34944 bytes over47 exact spans, boundary bytes and exclusions retained uniform-data.json. CHR131072 image allocation + header16 + vectors6 independently structural.
Gameplay entry confirmed after correcting NES-001; room1 enemy blocks corridor. Actor X low/high at $04DA/$04EA corroborated source boundary/camera comparisons and RAM progression from $0380 to $043B. Initial patch to $07F0 near roomwidth $077B=8 did not transition (image shortcut.png); this is an exact-boundary/collision obstacle, not rejected position role. New concrete supported recipe: room transition request $045F=1, direction $0465=4 (east), consumed by main c0e7→c659; initialization c51e copies desired room $0460 to active $045E. Testing now. Full arbitrary room shortcut could use understood main-loop entry but avoid register injection until stack contract established.

## Round01 final pass result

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

Structural evidence/provenance and unknown complement: counts.json, uniform-data.json, table-data.json, accepted discovery and expanded batches under analysis/evidence/round01. No initial leads; X-shortcut superseded by successful transition-request/preinit recipe. Natural and artificial routes/checklist scenarios.json. Supported direct-call/static continuation closure reached no-new-byte frontier; further consumer/bank/dispatch contracts handed to redirect (R1-L01..03), no terminal exhaustion claim. Current checkpoint pass-001 validated and byte-identical rebuilt; full source commentary remains next phase. Toolkit NES-001 nonblocking controller documentation mismatch; report analysis/toolkit-issues.md.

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


## Round03 redirect round03-a01

Inspected decisive residual primary source/bytes and independently combined finite indirect target domains, actual return/stack producers, adjacent boundaries and bank context. No natural caller prerequisite; no generic-data inference from missing edges. Exact complement remains CE09/DEEB (2 bytes), no ready leads; map/source/ROM unchanged. Completed review proposes terminal incomplete pending coordinator independent assessment, with strongest orphan-return versus scalar interpretation and precise test scopes in analysis/redirect/round03-a01/findings.md. Exact frontier complete; no unchanged runtime replay. Full current-source readability remains complete; final editorial audit pending. Existing NES-001 confirmed nonblocking documentation/API mismatch; no new toolkit issues. Unchanged pass003/commentary verification retained.


## Round03 redirect correction round03-a02

Coordinator found a01 region-start inventory missed internal E443 scene-call trampoline. Completed a01 preserved unchanged; terminal rationale superseded. Corrected full decoder walk10119 instruction views yields20 indirect JMPs/257 stack ops/no JSR-next residual landing. Inspected actual three bounded scene scripts61/158/70 commands: none opcode10, writes do not rewrite script/stack, roots/jump closure retained. Reviewed20 missed PHA/PLA operations: paired saves/arguments, no return rewrite. No ready leads; exactCE09/DEEB unknown unchanged, map/source/ROM unchanged. Updated compact rejection review and primary artifacts analysis/redirect/round03-a02/findings.md await independent coordinator assessment. Current readability complete/final editorial pending. No new toolkit issues; existing NES-001 nonblocking.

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
