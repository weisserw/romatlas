# Disassembly progress

Workspace initialized. Baseline and classification have not run.

Round 1 disassembly active. Baseline verified byte-identical (analysis/baseline-verification.json). Vectors and six reset-path candidates captured in analysis/round01; first 180-frame traced step exceeded its 20s budget, retrying bounded short frame batches. No annotations yet.

Physical header, CHR pattern section and hardware vector annotations saved to state/current map. Startup title identified Conquest of the Crystal Palace. Initial controller schema corrected after read-only adapter inspection: NES uses buttons arrays; earlier button/pressed scripts produced attract-mode coverage and are superseded as gameplay routes. Corrected experiment game.py is live from durable title.snapshot. All evidence remains local. No toolkit modification.

Current easy-gain batch: 2,309 observed code bytes; 131,094 header/CHR/vector bytes; 5,632 bytes in 79 maximal uniform PRG runs classified Static generic data after boundary/pattern inspection and conflict checks. Uniform evidence at analysis/round01/uniform-inspection.json; meanings remain unresolved. Corrected Start at frame120 initiates long crystal introduction: frame404 screenshot shows moving colored crystals. No stage reached yet; natural route continues. Next bounded frontier: skip idle introduction with trace disabled, trace accepted stage/menu execution, then stage $2B consumer verification and shortcut attempts.

Confirmed artificial stage1 visit: analysis/round01/stage1-loaded.png and ram-stage1-loaded.json show mountain terrain, normal HUD, stage$2B=1, main mode$3F=5/substate$40=5, player health14. Recipe: intro1126 snapshot + documented mode5 initializer patch; initial140 frames were loading only, another600 untraced frames completed loading. Contracts and exact patches are in investigation.md and shortcut.py/loadstage.py. Current bounded frontier: milestones.py branches from clean stage1-loaded snapshot into stages2..5 via mode5/substate0 initializer and terminal mode6/stage6,400+60 initialization frames and40 traced action frames each. It saves result/contexts/snapshot after each. Boss/shop/ending coverage will be assessed from actual framebuffer and registers, not stage-number writes alone.

Static connected contract batch added206 code bytes (expand-contracts.json). First two progression milestones now captured and normal gameplay state verified: mode5/substate5 for stage1 and stage2. Stage2 screenshot pending visual review at write time; exact branch recipe and contexts persist incrementally in milestone-results.json / contexts-milestones-all.json. Disk check:3.3GiB free, analysis/round01 ~89MiB; no cleanup performed.

Broad gameplay final capture outcomes: stage1 active mountain; stage2 active columned temple with dog; stage3 active gold cavern; stage4 active cavern attack animation; stage5 active palace sword animation. Later-action4/5 completed using short2-frame action chunks after previous20-frame capture timeout. Terminal300.png shows CONGRATULATIONS / THANK YOU / FOR PLAYING, mode6/state4/stage6. Terminal entry10frames and loop2frames capture succeeded. These are explicitly artificial-state visits via initializer contracts, not natural boss completion. Boss/shop transitions remain concrete ready redirect leads R1-006; all live exploration scripts ended. Final state/count/checkpoint consolidation underway.

## Round 1 disassembly — phase complete, ROM incomplete

ROM classification: 55.96% (146710 / 262160 bytes classified; 115450 bytes unknown).

Classified code 9750 bytes; non-code data/image 136960 bytes. Counts use unique physical file bytes from internal state, including16-byte header. Exact340 unknown intervals: analysis/round01/unknown-ranges.json. Per-bank evidence/counts: analysis/round01/classification-counts.json.

| Bank (8 KiB) | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG0 | 0 | 402 | 7790 |
| PRG1 | 200 | 1675 | 6317 |
| PRG2 | 0 | 1326 | 6866 |
| PRG3 | 0 | 461 | 7731 |
| PRG4 | 0 | 268 | 7924 |
| PRG5 | 0 | 880 | 7312 |
| PRG6 | 0 | 0 | 8192 |
| PRG7 | 1096 | 643 | 6453 |
| PRG8 | 2034 | 0 | 6158 |
| PRG9 | 0 | 0 | 8192 |
| PRG10 | 453 | 14 | 7725 |
| PRG11 | 0 | 0 | 8192 |
| PRG12 | 9 | 0 | 8183 |
| PRG13 | 72 | 89 | 8031 |
| PRG14 | 4381 | 14 | 3797 |
| PRG15 | 1505 | 100 | 6587 |
| CHR0–CHR15, each | 0 | 8192 | 0 |


Annotation evidence: 4799/4799 classified regions have structural evidence. Only15 regions have labels; full current-source commentary/readability remains next phase, not complete. Execution is separate: 4659 unique actual fetched opcode starts spanning9651 instruction bytes (7.36% of PRG; 3.68% of whole ROM). Context evidence distinguishes natural startup/intro and artificial stage/terminal branches; captures intentionally omit detail(capacity0), cited summaries report aggregate_dropped0. Partial first-page startup contexts provide a lower bound, not full claimed startup coverage.

Evidence: header/CHR/vector metadata; exact uniform-run inspection; decoded actual fetched starts with effective physical PRG slots; connected static JSR/MMC3 contracts; bounded inline-word dispatch tables. Structural Data assertions do not imply all data semantics recovered. LiveLevelStateTargets8-byte guarded slice classified before final checkpoint; remaining R1-005 asks other domains/connected handlers. No observed-data conflict found.

Progression checklist complete for representative stage1..5 and terminal screen, with direct RAM initializer shortcuts. Active player, attacks/jumps/dog and distinct terrain checked in frames, not just RAM labels. Boss/shop systems deferred with concrete actor/position-stream contract question R1-006. Repeated shared gameplay loops now yield diminishing returns; unsupported boss spawning and unresolved mixed code/data boundaries need redirect investigation, not longer intro replay or whole-bank generic assumptions. This is an ordinary easy-gain phase handoff, not a terminal exhaustion claim.

Verified final checkpoint: maps/pass-001-final.json, generated/pass-001-final/game.asm, analysis/pass-001-final-verification.json (ok=true, byte_identical=true). Earlier baseline and pass-001 checkpoints preserved. Current map maps/current.json and internal analysis/state.json match final checkpoint. ROM SHA256 unchanged 01f1b54b6e483ccf72c4aca752cdb6de6e0ba4497164be7c705a5292d1e15ba4.

Toolkit: no toolkit issues found; see analysis/toolkit-issues.md. No toolkit edits, publication, archive, commits or cleanup. All owned experiments ended; new emulator session must map.load/emulator.start and import same-build snapshots, then explicitly reassert buttons. Storage:3.2GiB free, round01 evidence157MiB, generated11MiB. Full RGB framebuffer data stays in local files.

## Round 1 commentary — active

Prepared frozen commentary baseline and byte-identical initial source using the supported commentary workflow. Full scope: 9750 code bytes,136960 classified data/image bytes,115450 unknown bytes. Compact physical-bank listings inspected across PRG1,7,8,10,12,13,14,15; source remains independently maintained. Working on coherent functional annotations and operand symbols for all code, data and unknown boundaries. No classification changes, toolkit changes, cleanup or final editorial audit. Exact pending frontier: all commentary/review.json entries until the source annotation batch is applied and verified.

## Round 1 commentary — current-source readability complete

Full current-source scope complete: all9750 classified code bytes/4705 instruction slices,5888 data bytes and131072 CHR bytes. All340 unknown intervals/115450 bytes have honest local notes and remain unknown. Preserved/reviewed5139 inventory records and added328 functional code units, descriptive branch/routine labels, RAM/actor/audio/hardware fields and established immediate constants. Source algorithms and data formats explained; no gaps remain in current-source readability. Full scope check: analysis/round01-commentary/scope-check.json.

Fresh final source verification passed byte-identical (commentary/verification.json) and supported read command refreshed commentary/reading-after.asm. All classification state/maps/frozen baseline preserved; ROM classification remains55.96%. Final editorial acceptance/audit is pending and was not run. Semantic limits and concrete next questions persist in commentary/uncertainties.md, including other selector domains, stage trigger/actor contracts and bounded audio/animation data consumers. Compact handoff: analysis/handoffs/round01-commentary.md. No cleanup/deletion, publication, archive or toolkit edits;3.1GiB free.

## Round 1 redirect — active round01-20261127a

Read current-source commentary handoff and evidence policy; input maps/pass-001-final.json,146710 classified/115450 unknown bytes unchanged. Research-only attempt analysis/redirect/round01-20261127a; primary evidence and exact frontier in frontier.md, bounded RPC records retained. Corrected inherited R1-006 premise: D9B3/BCD5 loads collision tile-id interval, not stage pointers. Actual trigger EAxx pointer/record semantics being reconciled; FA80 guard also dispatches>=9, so8-entry domain cannot be inferred. Fresh current-source context walk, scene/palette/metatile contracts, inline handler continuations and independent audio consumers underway. No classification, source, toolkit, archival, publication or cleanup changes.

Round1 redirect checkpoint refresh: fresh static walk completed1810 unknown candidate bytes;854 physical slices independently decoded, two infeasible fallthroughs flagged for exclusion. Trigger4-byte layout reconciled and37 terminated lists/57 records recovered; four kind handlers include nested dispatch requiring follow-through. Scene29 pointers/19 nine-byte descriptors and palettes reconciled; naïve map global-limit hypothesis rejected locally, replacement encoded-origin/adjacent-row method yields8 bounded layouts/67 asset intervals pending boundary/conflict audit. All primary artifacts and exact current frontier are durable in analysis/redirect/round01-20261127a/frontier.md. Research is productive, no blocked tool/process, no structural edits.

Round1 redirect final research checkpoint: combined54925 proposed new bytes (Code7715, Data47210), no current/proposed code-data conflicts or overlapping instruction claims. All14 scene maps, bounded audio, selected animation structures, finite dispatch/return contracts and actual artificial stage1 actors60/61 encounter/actions are evidenced. Final graph has25 uncovered local frontier records (20 unknown lower-slot bank facts,5 specific callee-return/selector contracts). Both emulator sessions ended; no pending process. Exact340 accepted unknown intervals115450 remain unchanged; ledger refreshed. Final handoff/lead-total administrative consolidation now active; durable current details at analysis/redirect/round01-20261127a/frontier.md.

## Round 1 redirect — ready combined batch

Completed research attempt analysis/redirect/round01-20261127a; compact handoff analysis/handoffs/round01-redirect.md. Final proposals54925 unique new bytes:7715 Code and47210 Data. Accepted classification remains146710/262160 (55.96%), unknown115450 across340 exact ranges; if all proposals later accepted residual60525. Identity check confirms ROM SHA and state/current/final checkpoint equality; source unchanged. Data/code conflicts and overlapping instruction claims absent.

Combined work covers14 scene containers/maps/attributes/palettes/metatiles, bounded audio streams/headers/envelopes, selected animation records, finite dispatch/control/return/bank contracts, reset/wrappers and actual artificial stage1 actors60/61 encounter initialization/actions. Complete2267-context follow-up capture includes154 PRG10 roots and685 formerly unknown fetched bytes (overlaps proposed Code); partly stale coordinate-warp frame limits rendering/victory claims. Scene12 variant is not a shop visit. Main corrected premises and local rejections preserved in outcomes.json, exact remaining graph contracts in remaining-contract-review.json and accepted residual dispositions in unknown-complement-ledger.json. Ready leads R1-005/006/008/009/010/011, all history retained. Next independent disassembly reviews the whole batch plus listed local continuation recipes; no terminal exhaustion claim. Both emulator sessions ended. No toolkit/source/classification/archive/publication/cleanup/deletion changes.

## Round 2 disassembly — active

Input maps/pass-001-final.json and analysis/state.json restored conceptually at146710 classified/115450 unknown. Independently auditing combined54925-byte redirect proposal against consumer semantics, exact bank/return contracts and physical boundaries. Current frontier: fresh decode audit, data reparse/conflict review, CD89 finite-overlay continuation. Existing source/history preserved; no new gameplay repetition needed for already evidenced stages1..5/ending and actor60/61 encounter. Durable pass evidence: analysis/round02/.

Round2 review checkpoint: all4440 code-context slices /7715 unique proposed bytes freshly decoded and matched immutable ROM; no overlapping instruction or existing/proposed Data conflict. Scene14 containers/204 fixed assets,72 effects,6507 music token starts and selected animation domains independently reparsed with encoded endpoints. Corrected an audit-only assumption: scene descriptors also select pair6 (presentation maps), not just0/2/4; proposal itself already had correct pair6 context. CD89 continuation currently45 additional Code bytes; next C204 helper contract under review. No annotations yet; evidence analysis/round02/audit-summary.json.

Round2 data batch saved/validated:47210 new Data bytes from independent scene/trigger/audio/animation consumer and endpoint audits. Classification193920/262160; unknown68240. Existing regions unchanged. Internal state/current map saved; code acceptance next. CD89 connected continuation completed69 additional code bytes and no unresolved continuation frontier.

Round2 connected wrapper supplement saved/validated:513 Static Code bytes (244 instruction slices), grounded by independently decoded FEA8->pair10/FDED->12/FE5B->6 contracts and exact wrapper call sites. Previously discarded lower-slot contexts localized and reused without arbitrary entries; coherent paths stop at known code/inline dispatch or unresolved return ABI. New total202217 classified/59943 unknown. Evidence wrapper-frontier-roots/code/stops.json and wrapper-acceptance-summary.json. Final state/count/checkpoint consolidation next.

## Round 2 disassembly — classification saved, checkpoint verification pending

ROM classification: 77.13% (202217 / 262160 bytes classified; 59943 bytes unknown).

Accepted55507 new bytes:8297 Code (redirect7715 plus69 CD89 continuation plus513 explicit-wrapper supplement) and47210 Data. All prior regions preserved exactly; internal state/current map equal. Exact per-bank counts analysis/round02/classification-counts.json; unknown complement analysis/round02/unknown-ranges.json. Independent consumer/ABI review analysis/round02/consumer-review.md; immutable decode/parsers audit-summary.json and additional-data-audit.json. No unsupported CD89 downstream stop remains; other localized bank/selector contracts remain unknown for redirect. Fresh checkpoint verification next.

## Round 2 disassembly — phase complete, ROM incomplete

ROM classification: 77.13% (202217 / 262160 bytes classified; 59943 bytes unknown).

Added55507 bytes:8297 Code and47210 Data. New Code comprises7715 redirect-proposed bytes,69 CD89 continuation bytes and513 fixed-wrapper bank-summary bytes.685 new Code bytes carry Observed provenance from actual artificial actor60/61 opcode fetches; remaining7612 new Code and all new Data are Static. Structural classification does not assert natural selection. Existing4799 regions preserved exactly. Final total Code18047, non-code Data/Image184170;442 exact unknown intervals. Evidence-backed count and all33 physical bank rows: analysis/round02/classification-counts.json; exact complement analysis/round02/unknown-ranges.json.

| Bank (8 KiB) | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG0 | 0 | 7759 | 433 |
| PRG1 | 200 | 5407 | 2585 |
| PRG2 | 0 | 7823 | 369 |
| PRG3 | 0 | 530 | 7662 |
| PRG4 | 0 | 7351 | 841 |
| PRG5 | 6 | 7695 | 491 |
| PRG6 | 0 | 2031 | 6161 |
| PRG7 | 1985 | 643 | 5564 |
| PRG8 | 2253 | 5938 | 1 |
| PRG9 | 429 | 6444 | 1319 |
| PRG10 | 1956 | 14 | 6222 |
| PRG11 | 6 | 0 | 8186 |
| PRG12 | 134 | 2 | 8056 |
| PRG13 | 298 | 382 | 7512 |
| PRG14 | 6070 | 289 | 1833 |
| PRG15 | 4710 | 774 | 2708 |
| CHR0–CHR15, each | 0 | 8192 | 0 |

All combined ready leads R1-005/006/008/009/010/011 structurally verified; acceptance, negative-history limits and retry guidance in analysis/round02/lead-outcomes.json and analysis/leads.json. Independent review analysis/round02/consumer-review.md; fresh opcode audit independent-code-decode.json; scene/audio/animation audit-summary.json; trigger/envelope additional-data-audit.json. Prior world-limit inference and three-byte trigger premise were not reused; type5D null animation cell remains excluded. MusicB87F/headerB880 boundary uncertainty stays explicit. No data conflicts or overlapping instruction starts.

Broad progression checklist reviewed and successful stage1..5/ending plus actor60/61 encounters reused; no unchanged startup or gameplay replay. Artificial encounter fetches establish code only in that scenario, not natural boss entry, victory, shop identity or full rendering. Fresh explicit wrapper contracts FEA8->10,FDED->12,FE5B->6 resolve thirteen prior dropped-bank roots (three already classified);513 connected bytes accepted. CD89 continuation fully closed through inspected C204. Remaining local recipe/frontier: wrapper-frontier-stops.json (D954,DA0F,B3BE,9378,C548,E0B6 returns and903D inline selector), plus inherited9814/BADB/FD33 return/normal-pair/selector facts and mixed unlinked residual data. These are questions for redirect, not evidence of dead code or terminal exhaustion. No arbitrary actor/coordinate sweeps needed.

Fresh checkpoint maps/pass-002-final.json, generated/pass-002-final/game.asm, analysis/pass-002-final-verification.json passed map validation and byte_identical=true. State/current/checkpoint map equality and unchanged ROM/maintained source confirmed by analysis/round02/final-identity-check.json. Current maintained commentary/source still represents pass1 classifications; full current-source commentary for expanded scope is next. Historical commentary/source remains intact; no editorial acceptance or terminal exhaustion declared.

Toolkit: no toolkit issues found; analysis/toolkit-issues.md preserved. No toolkit edits, publication, archive, commits, deletion or cleanup. All owned servers ended. Storage inspection at handoff: free bytes3174842368. Compact handoff analysis/handoffs/round02-disassembly.md.

## Round 2 redirect active — round02-20261127b

Current-source commentary complete, confirmed by analysis/handoffs/round02-commentary.md and commentary/verification.json; final editorial audit remains pending. Unique immutable-history research directory analysis/redirect/round02-20261127b starts from maps/pass-002-final.json:202217 accepted bytes,59943 unknown in442 intervals. No classification/source/state/toolkit changes. Active plan plan.json reopens missing ordinary-return summaries using newly completed mechanical source explanations and direct CFG/stack validation, then connected downstream consumers. D954 andDA0F are visibly bounded leaf loops, C548 a two-store leaf; these missing summaries are promising corrected premises rather than failed execution. Current source/artifacts retained. Storage ~2.9GiB free; no cleanup authorized or performed.

Round2 redirect intermediate findings (attempt round02-20261127b): accepted checkpoint unchanged202217/59943. return-proofs.json independently closes six wrapper leaf/CFG contracts D954,DA0F,B3BE,9378,C548,E0B6. symbolic-stack-proofs.json closes enclosing E57F/9814/BADB under explicit saved-bank wrapper contracts: intentional E7FA unwind consumes only nested E5C1 frame; enclosing root frame survives. FEA8/C379 establishes NormalPrgPair=10; FD33/FD40 and animation helpers use temporary12 and restore normal, permitting bank10 successor94E4 and allocation loop through96A3. 903D/F980 six selected inline words and B999/F980 eight selected words have coherent bounded handler entries, now being followed. Current candidate Code1247 bytes/554 instructions (continuation-nodes.json, not accepted); Data2108 bytes/221 exact unknown scene-metatile interior islands (metatile-interior-proposals.json). Generic Data proposals use bracketed selected-record origins, C241 consumer, local repeated tile/FF patterns and code-conflict checks; no unsupported full table extent/domain claim. New current-source boundary audit is running to identify concrete omitted branch/direct/fallthrough successors; mapper/indirect and unproved-call continuations excluded. DDE4 temporary scene sampler/restoration is newly summarized from accepted source and previous exact primary contracts; connected graph extension active. No map/source edits, no gameplay replay, no cleanup.

Round2 redirect further concrete avenues: current accepted-boundary audit finds45 direct/conditional/ordinary-fallthrough roots into unknown (accepted-boundary-roots.json). Connected Code currently4933 unique physical bytes/2390 contexts; no overlapping instruction starts after explicitly preserving complementary-branch flags (CC2C BPL/CC2E BMI cannot fall through into CC30 data). Prior intermediate speculative fallthrough removed from active proposal; no annotation occurred. New independent structural avenue DB83 metasprite consumer: FC50 selects physical pair2/3, A199 type pointer table, selected graphic pointers, DAAD nibble dimensions and tile/attribute pairs. metasprite-audit.json parses61 pointer-table origins and355 nonoverlapping records;7662 newly proposed Data bytes cover all residual PRG3 unknown intervals, including292 supplementary orphan/placeholder bytes mechanically inspected in metasprite-supplement-audit.json. A281's pointer word remains generic Data: its referent A6EB is itself a pointer table, so no safe rendered type2/graphic0 claim. Unindexed BCED16-word block points to matching records;34 consecutive dimensioned records BD0D..BEC7 close exactly at independently selected table. Scene-metatile generic interior proposals2108 remain separate. Accepted checkpoint unchanged. Current continuation: nested high-type actor graphic substates, finite DFDC16-way movement dispatch (AND0F provides complete selector domain), E5C1 exact nested-return summary, and companion graphic dispatch; no unchanged gameplay tests.

Redirect successor batch now11048 context-summed candidate Code bytes (unique physical total in active frontier.json) after following existing accepted F980 dispatch entries through intro, companion, overlay, high-actor/effect and trigger state handlers. Nested contact contracts extended: E5C1 ordinary return82 exact stack states; E5A6 188; E6C8 142; E5ED687. All are fixed-bank CFGs, so lower-bank context generalizes only where bank-visible save/restore preconditions hold; no natural selector-domain claim. DFDC16-way movement domain exactly AND0F and32-byte independently bounded inline words. Direct table extents checked against accepted Code: initial speculative F27E12-cell seed failed at known F28A code, corrected to6 cells/12bytes; invalid branch targets pruned before proposal/annotation. New precise distinction in progress: C54D returns ordinarily while leaving scene-data PRG pair, so fixed caller may continue with unknown lower banks; do not require bank preservation for fixed identity. Explicit FDBF/FDCD/FDDF/FE98 preserve the ROM-visible pair using PHA/PLA; source mechanics and inner returns being proved. Data9770 unique proposed bytes remain independent. No accepted/map/source/state edits, cleanup or gameplay repetition.

Latest bounded redirect checkpoint:13251 unique physical candidate Code bytes (6548 instruction contexts; independent overlap audit pending refreshed batch),11722 proposed Data bytes before inline-word packaging. New animation consumer audit animation-full-audit.json:57 complete sequence-pointer tables,204 terminated FF/FE streams, no FE selector violations, no table/stream overlap or token-start conflict, no accepted/candidate code conflict;1733 new Data bytes.116 type words bounded independently by BC67 null cursor + exact BC69 palette and matching sprite-root domain, with null/safe-use semantics explicitly separated.13 more small scene-container residuals (212 bytes) inspected for tile/palette/FF patterns between accepted Data; seven ROM-visible CPU8000 pair bytes0,2,..12 proved by save/restore wrappers, total219 additional bytes. Accepted checkpoint still202217/59943; no source/map edits. Newly proved wrapper/stack identities close C54D ordinary-return341 states with changed scene bank, C40332,C3AE77,CB7793,D96111,FDF278, and enclosing B769117 states around intentional B7B9 unwind. Remaining concrete actor/main-state fronts include forced LDY20/BNE in94C2 (generic proof's false double-PHA path), health055D helper normal-versus-unwind branches A14B/AFF2, selected substate dispatches and conditional main actor-scan restoration. No arbitrary actor enumeration: newly literal InitializeActor types0/1/40/5D/5E have exact selected cells tracked in actor-producer-cells.json.

Further connected frontier resolution:94C2 rejection localized to an impossible LDY20/BNE-not-taken path that double-pushed attributes; true forced branch skips94CB, and both documented entries balance one PHA/PLA. Reusing solved CD89/ABA7 contract (not reopening it) closes companion overlay continuation. A14B/AFF2 normal return requires health055D nonzero; zero-health arms intentionally pop the caller and enter defeat phase. These conditional paths now remain distinct in node source evidence. Additional scene/high-actor substates bounded by actual inline consumers and first coherent handler/known-code boundaries followed; only newly exposed F9809BD8 three-handler platform substate remains in active extension. Fixed mapper calls now discard unresolved lower banks on ordinary fixed-slot continuation, preserving physical identity rather than requiring preservation. Scoped concrete normal-return paths used for remaining callers: FD8E gate nonzero bypass,9453 slots9..30 allFF (D954 supplies that state),B923 visibility zero,8001 type0->80C7 RTS,9218 type8D->9248 RTS. These are static entry preconditions, not assertions that each actual caller naturally supplies them or universal return summaries. No arbitrary state sweeps or exhaustive actor enumeration. Exact latest unique candidate count refreshed in frontier.json; accepted totals unchanged.

Latest complete walk16963 unique candidate Code bytes/8273 instruction contexts. Exact finite-dispatch stack model now consumes the F980 return frame and branches through already bounded selected cells; 9C00/9B9A platform contracts close247/56 states, B04D80,80B9540 andB84C136, retaining local selector-prefix preconditions. Root summaries are not allowed to justify themselves: each tested root expands its own body; normal wrappers may summarize only nested callees. Atomic mapper calls taint lower-bank identity and withhold banked execution, so F6B5/F735 whole-return proofs correctly remain unresolved rather than executing mismatched banks. Their already-supported constituent handler bodies stay in the proposal. FE09 camera/normal-restoring wrapper has2432 fixed-bank stack states; no banked instruction depends on unknown mapper effects. New materially grounded path FA6C->FA72 LDA0/JMP C379 ->FA6F JMP BA7A establishes pair0/1 and normalized InnerState8..10 ->BA82 three handlers. This exposes the final connected intro tableBB26(12 cells), boss/ending tableB9F5(2 cells), B5F6(5 cells) and nestedB606(4 cells); exact endpoints are coherent handler origins or independently identified helper code, not guessed from first pointer alone. These few concrete continuations are being closed before combined packaging; other residual fronts are whole-return/state/bank contracts rather than a requested exhaustive actor walk. Data11722 before inline packaging; maps/source unchanged.

Latest completed walk18351 unique candidate Code bytes (8887 contexts), Data11722 before inline packaging. One additional independent, bounded structural question was tested under presentation-contract-plan.json: bank0 B6B5's four-state StagePresentationGate0788 dispatcher. Its RAM field is independently consumed by accepted bank6 AEBE; fourth inline target is validated resetF7E8; handlers have coherent presentation/audio/PPU contracts. This supplies structural evidence beyond legal decoding without inventing a natural caller, and no whole-gap classification was attempted. The pass has now followed pair0 BA82/BB26 intro states and high-type B9F5/B5F6/B606 controller substates. Last newly exposed inline questions are BA62 three phase handlers and8E44 four geometry handlers; these remain connected to known actor/controller consumers and are being closed. Primary negative/positive return evidence now separates deliberate unwind, selected-dispatch stack frames, and bank effects; A1C5(645 states),ADE5(3399),B2D0(280) close ordinary selected-domain returns. Remaining small caller suffixes involve BB20,8E23,B432/B3A2,B5DC/B578 or explicit bank-changing wrappers; exact bounded contract checks are preferable to another global actor walk. Code/Data conflict and exact-complement packaging is prepared next; no terminal exhaustion implied.

Immediate status checkpoint: no command pending. Last completed walk19930 unique physical candidate Code bytes; last packaged Data12362 bytes including inline cells (total last packaged union30873 before latest code extension). New concrete phase subtable A7B8 has3 coherent handler words; remaining normal-return rejection ABB2 localized to LDY2/STY0E/BNE atABC3, whose impossible not-taken path double-pops scratch. A970's failed proof is a tail-propagation limitation at its JMP FD77 cache/restore wrapper, not a banked JSR that resumes in the wrong ROM. Two real operand-entry idioms were found by conflict audit: B085 LDA#88 skips alternate DEY B086; B204 LDYabs01A9 skips alternate LDA#1 B205. Both are Code; disjoint primary ownership plus alternate-entry evidence is documented in overlap-review.md. Final bounded checks and final packaging remain; no map/source/ROM edits or cleanup.

Redirect research settled as a supported combined batch:20500 proposed Code bytes +12394 proposed Data =32894 unique bytes, all Static; none accepted yet. Current accepted totals remain202217/59943 unknown in442 intervals. If independently accepted in full,27049 bytes would remain unknown. Final proposal-audit.json confirms0 primary instruction-owner overlaps,0 Code/Data conflicts,0 existing-region overlap; source, ROM, current/checkpoint/commentary maps and frozen state identity unchanged. Two intentional operand entries are preserved separately with disjoint primary ownership. All43 raw frontier records now resolve to covered Code/Data or accepted bytes;0 uncovered actionable frontiers (frontier-review.json). Universal mixed-bank return closure and natural B6B5 caller remain separate non-classification questions; no terminal exhaustion claim. Exact current-complement ledger now refreshed with all442 bank/CPU/neighbors/evidence-linked dispositions and proposed/residual counts. Leads and compact combined handoff are being finalized; no command pending, no map/source edits, no cleanup.

Same redirect resumed on a concrete constructor producer missed by literal-D9C1 tracking: AA32 random mask/bit/shift/add31 produces Scratch02 exactly31 or35; AA40 stores02, AA4A tail FD77 selects12/13 and B4B2 reads02 into ActorType before initialization. Global8001 dispatch words8069/8071 (physical18079/18081) both name shared80E4 (physical180F4), still unknown. This is a supported connected actor continuation, not an arbitrary type sweep. Coordinator requires resolving it before combined handoff. Existing32894-byte clean batch retained in pre-constructor31-35 concise snapshot; no classifications changed. Current lead records are provisional until this refinement; R1-003 stays verified/no-new-bytes because its inspected zero suffix was already accepted.

Constructor31/35 continuation completed structurally: shared80E4 contact-response controller now followed through seven ActorType&7 responses and three ActorGraphic states. Types30..36 independently share global80E4 target; actual AA32 constructor selects31/35. Responses preserve contact Y across queued effect3B then converge on ActorTypeFF deletion; state0 initializes attributes/state1 and motion countdown, state1 handles landing or B22D motion, state2 expires/flickers visibility. Constructor state0 and explicit writes1/2 close the local state domain. Matching animation/metasprite containers are already in this batch. The global8007..80C7 nonoverlapping96-word prefix is Data from its exact F980 consumer, consistent pointers and independently established80C7 Code endpoint; no unselected handler enumeration or full global domain safety claim. constructor31-35-audit.json records the route and limits. Fresh combined package:20694 Code +12596 Data =33290 unique Static proposed bytes;0 owner overlaps/conflicts/existing overlaps, unchanged identities. Exact current ledger still59943/442; projected residual26653 only if accepted. Final independent exact-stack validation of80E4 is running in exec session94109; no new gameplay or classification changes.

Round2 redirect COMPLETE as a supported combined proposal, not terminal exhaustion. Constructor80E4 final exact-stack validation passed607 states; no pending command/server. Final20694 Code +12596 Data =33290 Static proposed bytes,0 conflicts/primary-owner/existing overlaps; accepted202217 remains unchanged with59943 unknown/442 intervals. Projection only:26653 unknown after full independent acceptance. All45 raw stops covered;0 uncovered actionable frontier. Exact ledger, current identities and method/overlap reviews preserved under analysis/redirect/round02-20261127b. Persistent ready leads R1-005/008/010/011 andR2-001 updated with constructor refinement; R1-003 verified/no-new-bytes. Compact handoff analysis/handoffs/round02-redirect.md. Next independent disassembly, then full current-source commentary and redirect. Final editorial audit still pending; no archive/publication/cleanup/deletion/toolkit changes or classification/source edits.

## Round 3 disassembly active

Input maps/pass-002-final.json:202217 classified/59943 unknown. Reviewing round02-20261127b's33290-byte Static proposal independently: exact fresh decoding in each explicit bank view, root/stack/bank evidence, consumer bounds and operand-entry preservation. Current frontier is proposal review; no annotations yet. Existing broad stages1..5/ending and artificial actor60/61 evidence will be reused. No cleanup/deletion/toolkit or maintained-commentary changes authorized.

Round3 independently reviewed Data batch saved/validated:12596 new Static Data bytes; accepted214813/262160, unknown47347. Fresh355+35 sprite dimensional records,57 animation prefixes/204 streams,65 inline prefixes and generic scene/bank-byte constraints pass. Code20694 bytes freshly decoded in10016 primary views plus2 alternate entries; structural contracts reviewed, acceptance next.

Round3 live Code acceptance batch: command `python3 analysis/round03/accept.py`, execution session8085. Last successful durable response: Data map.validate/save/export,12596 Data bytes accepted; saved state/current214813 classified/47347 unknown. Code insertions are still running in that same bounded9520-record loop; no error response/stderr and no restart. The script does not log individual replies, so live inserted count is unavailable without interrupting; do not infer zero insertions from the saved checkpoint. It saves/validates the entire Code batch at completion. Known implementation cost: supported annotation performs full-map clone/validate per instruction. Next concrete steps: check saved map reload size, supported metadata compaction if cap actually fails while preserving original/new evidence, checkpoint pass-003-final, source interior-entry inspection, exact counts/handoff.

## Round 3 disassembly — phase complete, ROM incomplete

ROM classification: 89.83% (235507 / 262160 bytes classified; 26653 bytes unknown).

Accepted33290 new Static bytes:20694 Code +12596 Data. Prior10450 regions unchanged. Totals Code38741, non-code Data/Image196766;174 exact unknown intervals. Full per-bank counts and exact complement: analysis/round03/classification-counts.json and unknown-ranges.json.

| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG0 | 0 | 8192 | 0 |
| PRG1 | 693 | 5977 | 1522 |
| PRG2 | 0 | 8192 | 0 |
| PRG3 | 0 | 8192 | 0 |
| PRG4 | 0 | 8192 | 0 |
| PRG5 | 437 | 7705 | 50 |
| PRG6 | 0 | 2180 | 6012 |
| PRG7 | 4452 | 701 | 3039 |
| PRG8 | 2253 | 5939 | 0 |
| PRG9 | 1516 | 6482 | 194 |
| PRG10 | 6840 | 181 | 1171 |
| PRG11 | 6728 | 104 | 1360 |
| PRG12 | 1599 | 309 | 6284 |
| PRG13 | 1212 | 2135 | 4845 |
| PRG14 | 6853 | 343 | 996 |
| PRG15 | 6158 | 854 | 1180 |
| CHR0–CHR15, each | 0 | 8192 | 0 |


Independent roots/conditional stack/bank/consumer review: analysis/round03/structural-review.md; fresh9520 primary instructions in10016 explicit views plus2 operand entries in independent-code-decode.json/alternate-entry-review.json; independent-data-audit.json reparses sprite/animation/inline bounds. All five ready leads R1-005/008/010/011,R2-001 verified; prior histories retained, detailed outcomes lead-outcomes.json. B085/B086 andB204/B205 retain disjoint primary owners, exact branch addresses and explanatory operand-entry evidence in map and generated source. Source export/rebuild passed byte identity. No unsupported overlapping annotations.

Checkpoint maps/pass-003-final.json, generated/pass-003-final/game.asm and analysis/pass-003-final-verification.json. State/current/checkpoint equality, previous region preservation and unchanged ROM/maintained commentary source confirmed by analysis/round03/final-identity-check.json. Maintained commentary is intentionally unchanged and must cover new scope next; D954 initializes X internally, so its caller-supplied-X comment remains queued for correction. No editorial completion claimed.

Broad stages1..5/ending and artificial actor60/61 evidence reused; no unchanged replay. All45 primary raw stops are structurally covered; this independent review exposed no new unclassified ordinary connected continuation. Redirect should examine remaining unlinked residuals, natural B6B5 entry, universal mixed-bank F6B5/F735 return safety and already-classified musicB87F/headerB880 exit safety without conflating those stronger safety/reachability claims with accepted structural roles. Current phase frontier: full current-source commentary, then redirect; no terminal exhaustion claim.

Toolkit issue NES-MAP-001: verbose saved map exceeded16MiB reload cap; new Code evidence shortened to durable links, prior records/full evidence preserved. Supported reload and checkpoint verified; see analysis/toolkit-issues.md and analysis/round03/map-load-check.json. No toolkit edits, cleanup, deletion, archive, publication or commits. Owned servers ended. Compact handoff analysis/handoffs/round03-disassembly.md.
# Round3 commentary active
Preserved entire prior commentary at analysis/round-03/prior-commentary. Fresh baseline prepared; carry exact physical source/review in progress. New scope20694 Code,12596 Data; changed old dependencies pending. Full source readability remains incomplete. Next: annotate all new functional units by bank, new sprite/animation/inline/generic data structures, reconcile stack/bank/constructor and D954 dependencies; verify coherent batches and handoff, refresh reading copy. Final editorial audit stays pending. No redirect/classification/toolkit/cleanup authorized.
# Round3 commentary active
Complete prior commentary preserved at analysis/round-03/prior-commentary. Fresh baseline matches current map/state. Carry COMPLETE:10450 exact classified regions/202217 bytes retain source and valid review credit; all174 current unknown intervals have boundary notes. Fresh carry verification passed byte_identical=true (record will be superseded by subsequent batches).
All10 new Code bank listings inspected (PRG1/5/7/9/10/11/12/13/14/15;20694 bytes9520 primary instructions). Functional anchor plan analysis/round-03/code-anchors.tsv covers constructors, controllers, geometry, contacts, platform/riders, effects, intro and wrappers. Source/review application running in exec session40429; not yet verified. No new Code readability completion claim until its successful application/verification.
Remaining:12596 new Data structure explanations; changed prior dependency review (D954 caller-X correction, stack/normal/ROM-visible bank contracts, closed successor uncertainty, expanded animation/sprite domains); new symbol/branch audit, source-location/inventory scope, fresh byte-identical verify and refreshed reading copy. Final editorial audit pending. No classification/redirect/toolkit/cleanup/deletion/publication work.
# Round3 commentary active
Complete prior commentary preserved at analysis/round-03/prior-commentary. Fresh baseline matches current map/state. Carry COMPLETE:10450 exact classified regions/202217 bytes retain source and valid review credit; all174 current unknown intervals have boundary notes. Fresh carry verification passed byte_identical=true (record will be superseded by subsequent batches).
All10 new Code bank listings inspected (PRG1/5/7/9/10/11/12/13/14/15;20694 bytes9520 primary instructions). Functional anchor plan analysis/round-03/code-anchors.tsv covers constructors, controllers, geometry, contacts, platform/riders, effects, intro and wrappers. Source/review application running in exec session40429; not yet verified. No new Code readability completion claim until its successful application/verification.
Remaining:12596 new Data structure explanations; changed prior dependency review (D954 caller-X correction, stack/normal/ROM-visible bank contracts, closed successor uncertainty, expanded animation/sprite domains); new symbol/branch audit, source-location/inventory scope, fresh byte-identical verify and refreshed reading copy. Final editorial audit pending. No classification/redirect/toolkit/cleanup/deletion/publication work.

Code application COMPLETE: all20694 new Code bytes carry568 functional unit summaries/names and descriptive branch targets; no pending Code scaffold records. New Data annotation running in session10120. Remaining verification/polish: field-derived branch labels containing plus need legal identifier normalization before rebuild; reconcile old dependency prose and map known target aliases. New source not yet verified. Exact unresolved classified readability work: all943 new Data records/12596 bytes plus changed prior dependencies; after data application no remaining new-code bank is skipped.
# Round3 commentary active
Complete prior commentary preserved at analysis/round-03/prior-commentary. Fresh baseline matches current map/state. Carry COMPLETE:10450 exact classified regions/202217 bytes retain source and valid review credit; all174 current unknown intervals have boundary notes. Fresh carry verification passed byte_identical=true (record will be superseded by subsequent batches).
All10 new Code bank listings inspected (PRG1/5/7/9/10/11/12/13/14/15;20694 bytes9520 primary instructions). Functional anchor plan analysis/round-03/code-anchors.tsv covers constructors, controllers, geometry, contacts, platform/riders, effects, intro and wrappers. Source/review application running in exec session40429; not yet verified. No new Code readability completion claim until its successful application/verification.
Remaining:12596 new Data structure explanations; changed prior dependency review (D954 caller-X correction, stack/normal/ROM-visible bank contracts, closed successor uncertainty, expanded animation/sprite domains); new symbol/branch audit, source-location/inventory scope, fresh byte-identical verify and refreshed reading copy. Final editorial audit pending. No classification/redirect/toolkit/cleanup/deletion/publication work.

Code application COMPLETE: all20694 new Code bytes carry568 functional unit summaries/names and descriptive branch targets; no pending Code scaffold records. New Data annotation running in session10120. Remaining verification/polish: field-derived branch labels containing plus need legal identifier normalization before rebuild; reconcile old dependency prose and map known target aliases. New source not yet verified. Exact unresolved classified readability work: all943 new Data records/12596 bytes plus changed prior dependencies; after data application no remaining new-code bank is skipped.

Data application COMPLETE:943 current Data records/12596 bytes now have local role/boundary notes and meaningful units; no pending scaffold records remain. Added21 exact old-entry bank/stack/consumer corrections and15 closed-dependency explanations. Resolved109 operands to established physical target symbols; corrected four velocity-scaling descriptions after reviewing adjacent fixed-bank entries. Final identifier/legal-operand polish in session45523; new-data format repetition compacting next, then fresh byte-identical verification. Current-source readability edits are complete in scope but not yet a verified handoff. Final source-location/scope checks, refreshed reading copy and uncertainties/handoff remain; final editorial audit pending.
# Round 3 commentary — current-source readability complete

Covered all235507 currently classified bytes:38741 Code and196766 Data/Image. All26653 unknown bytes in174 exact intervals remain unknown with local boundary/context notes. No remaining current-source readability ranges. The21087-record full-ROM scaffold is intact and reviewed;7079 meaningful units have reviewed summaries and valid local source locations. Final editorial_audit remains pending.

The entire prior commentary is preserved at analysis/round-03/prior-commentary. Fresh preparation matches maps/pass-003-final.json and current state. Carried all10450 exact unchanged classified regions/202217 bytes and valid prior review credit by physical identity, without copying stale unknown intervals or regenerating over maintained source. Fresh carry verification passed before new annotations.

Added568 functional code units for20694 new Code bytes and943 structure units for12596 Data bytes. Source names/comments explain scene controllers and timed phases, player effects, companion contact/action logic, deliberate nested stack exits, geometry/aim/velocity arithmetic, platform coordinate wrap and riders, intro/recorded presentation, and explicit normal/saved-visible bank contracts. Data covers sprite type/graphic words and dimensioned records, animation type/sequence prefixes and delay/graphic/control streams, finite inline handler words, ROM-visible pair bytes and practically inspected generic scene/resource islands. Shared RAM and fixed actor slots use meaningful exact-value symbols; repeated format prose was compacted without losing object identities or boundaries.

Corrected D954's caller-X wording: it initializes X=1E and clears slots9..30 itself. Reconciled21 exact old-entry contracts plus18 other closed-dependency explanations. Selected normal-return/health-unwind paths, forced LDY/BNE skips, E7FA nested frames and normal-versus-ROM-visible restores are distinct. Constructor AA32 produces exactly31/35 and reaches shared80E4 through FD77/B4B2. Genuine interior B086/B205 entries retain exact branches and disjoint primary instructions. C54D's ordinary return leaves scene-data banks selected; universal F6B5/F735 safety is not inferred. Four arithmetic descriptions were corrected by checking adjacent fixed-bank entries. Existing sound prose/review credit remains reused.

Fresh final verification PASSED after all source/symbol edits: commentary/verification.json has ok=true and byte_identical=true, original SHA25601f1b54b6e483ccf72c4aca752cdb6de6e0ba4497164be7c705a5292d1e15ba4. Supported read refreshed commentary/reading-after.asm. analysis/round-03/commentary-scope-check.json confirms current verified hashes, full partition/status/source/unit checks,174 unknown notes, unchanged map/state/checkpoint/ROM and no readability gaps. Final source SHA256 game.asm30c20bc409a4a5f8d8aeff0d6a4c1042bc920435aa850d055516e94825475a90; symbols.incd1d2b8295699b9d4a5ef4716faca0558f93bc16565a66e0521bbf3115f1ee8de.

Classification remains89.83%; readability does not establish whole-ROM classification, natural reachability, universal safe selectors, full hardware/game compatibility or final editorial acceptance. Current unresolved meanings/contracts and bounded follow-up questions are in uncertainties.md: natural B6B5 entry, universal mixed-bank F6B5/F735 returns, musicB87F/headerB880 exit and remaining unlinked unknown intervals. No current-source ranges are deferred. No pending command/server. No classification changes, redirect run, final audit, toolkit edits, archive, publication, commits, cleanup or deletion occurred.

## Round03 redirect active — round03-20261127c
Checkpoint maps/pass-003-final.json (235507 classified;26653 unknown;174 intervals). Current-source commentary gate complete and hashes inherited/rechecked by coordinator. New attempt: analysis/redirect/round03-20261127c/plan.json. Exact residual ledger with canonical physical-bank context, neighbors, full local immutable bytes and accepted indexed-memory references: residual-ledger.json. Current direct control-target scan finds no accepted direct branch/JSR/JMP into the unknown complement (direct-target-scan.json); this excludes one code-root method, not static code or data inference. Current source neighborhoods saved neighborhoods.txt. No map/state/source/toolkit mutation or cleanup.

Active method: localize patterned indexed-data islands and split mixed intervals. Prior generic fallback restricted to Data-bracketed scene islands; corrected premise permits Code-bracketed data after practical consumer/boundary/conflict inspection. Major clear candidate connected containers: pair6/7 presentation/text gap8884..A49A; pair12/13 world-stream originsA0DB..AE42; pair0/1 recording/credit containersB772..BA7A andBD94..BF96. Short indexed actor/motion/graphics/palette islands remain independently promising. Mixed actor-code gaps81B7..9218,9558..9A05,9D2B..9F6A and pair10/11BB31..BE0D require splits, not whole-gap Data. This is an active research frontier, no exhaustion or ready-batch handoff yet.

Round03 redirect update: strict connected decoding now5301 candidate Code bytes/2323 instructions (not accepted) in analysis/redirect/round03-20261127c/continuation-nodes.json. Concrete root fixedFEBD selects physical6/7; FEC8 seven-phase table includesFF94 gate ->8A35 initializer and8AF5 update. Initializer scene8 independently resolves to descriptorCB12/pair6 (prior primary scene-all-descriptors.json), so C54D/C7FC scene-bank preservation can be stated locally rather than universal mixed-bank. New exact symbolic-stack checks prove C7FC433 states and C54D341 states, and pair10 presentation BCBF587 states/BCD7555 states/BDCE36 states. Shop0799 dispatch17 words and connected nested079A/079B states followed. Inline-return918D consumes exact2-byte header (8A92..8A94), preventing false opcode decoding. All8 strict frontier stops currently have supported conditional continuation roots; universal return safety is not claimed. New high actor producer5F resolves to already accepted80C7. Type7 coherent initializer/state roots inspected; spawnedC7/C8 finite literals resolve through masked high-actor cells922E/9230 to already accepted92FD; no arbitrary actor sweep.

Durable iteration01..04 snapshots preserve intermediate findings. Further independent patterned-data inspection remains underway; exact post-code residual split saved post-code-residuals.json. Large pair6 gap is mixed: Code8A35..9BA7 (with inline/data islands), independently encoded text/pointers9BA7..A49A; do not propose whole7190-byte gap as Data. Pair12 world-streamA0DB..AE42 remains a strong independent non-code container candidate. No classification changes, live process, cleanup or terminal claim.

Round03 redirect latest: candidate Code5525 bytes/2424 exact disjoint official instructions; candidate Data14062 bytes/149 reviewed intervals, total19587 proposed versus235507 already accepted. Current expected residual7066 if accepted, not an acceptance/completion claim (candidate-interval-audit.json). All8 strict return-frontier stops have explicit independently supported conditional continuations; the graph has no unhandled productive selected dispatch. Direct indexed memory references are instruction aligned: all accepted Code regions length1/2/3. Candidate Code/Data/current-map overlap and direct control-target checks pass.

Independent accepted-inline-table review supplies stronger roots: MainModeTargets physical1F982 is bounded by F95F CMP7. Slot2->FA51 selects10 then BB74 presentation graph; slot3->FA59 calls FA72 then JMP B6B5, supplying the previously missing static main-mode caller (actual natural execution of mode3 remains unobserved). Slot0->F9CF is the stage initializer. LiveLevelStateTargets physical1FBEC is bounded by FBCD CMP4; slot3->FEBD selects6 then FEC8 seven-phase shop-entry graph. Pair0 BBB5 presentation slots5..8 now close BCED/BC6B/BCCC/BCD7 and their transfer/palette data, without asserting natural selection of every state.

NEW shop visit succeeded. Durable shop-visit.py imports stage1-loaded snapshot, clears input, patches ONLY RAM0041=3 and0790=0; ordinary supported FBCD/FBDC transition executes, phase2 countdown then phase5/scene8, selected scene-pair6. Actual frame shop-visit.png shows shopkeeper/herb item and text; no PC injection. shop-actions.py imports saved shop checkpoint, reasserts buttons:80 neutral,A2,neutral30,Right8,neutral8,A2,neutral40,B2,neutral20. Dialogue states6->7->9->10->11->5; final shop-actions.png visibly gives 'SORRY, YOU DON'T HAVE...' insufficient-money feedback. This exercises text/confirmation/transaction-rejection mechanics. No successful purchase, natural shop route, victory or full hardware/fidelity claim. Runtime aggregate_dropped0; detail capacity0 intentionally retains no raw events. Saved context queries are first1000 roots only (visit total3253, actions2344), supporting their actual fetched subset only; no exhaustive observed coverage claim. No candidate Data conflicts or new missing Code roots in those queried contexts. Both helpers restored original snapshot/input and terminated. NO live process/session.

Independent Data investigation complete across reviewed indexed-parameter/graphic/palette/animation fragments, recorded-input/credit containers, shop text/pointers and3431-byte world-stream container. Exact source/bytes/consumer evidence in data-proposals.json; semantics/global selected domains explicitly separate. Packaging combined proposals and residual dispositions. Narrow zero+ASCII title suffix being split from10 materially ambiguous binary bytes before hardware vectors; whole48-byte tail is not proposed wholesale. No terminal exhaustion claim, map/state/source/toolkit edit, deletion or cleanup.

## Round03 redirect ready combined handoff
analysis/handoffs/round03-redirect.md; attempt analysis/redirect/round03-20261127c. Final proposed19731 bytes=5525 Code+14206 Data; accepted stays235507/262160 with26653 unknown/174 intervals. If accepted residual6922/53 exact intervals (post-proposal-unknown.json). R3-001/R3-002 ready in preserved leads history. Additional localized mixed-gap Data144 bytes split from ambiguous prefixes and trailer; no whole-gap/bank label. All8 strict graph frontiers covered conditionally; no terminal exhaustion claim. Shop scene8 actual entry/dialogue/confirmation/insufficient-money feedback visited and appended scenarios; queried-context and natural-route limitations explicit. ROM/checkpoint/state/source hashes unchanged; no live process, map/source/toolkit mutation, cleanup/deletion/archive/publication/commit. Ready independent disassembly review, then full commentary/redirect.

## Round4 disassembly active
Input pass-003-final/state/current235507 classified;26653 unknown. Independent physical decode/root/conditional stack and scene-bank/inline barrier/data consumer review underway against immutable round03-20261127c proposal. No classifications changed. No gameplay replay: new shop visit/action and prior broad progression evidence reused. Frontier: review19731 candidate bytes, bounded useful continuations only, preflight serialized metadata and supported roundtrip, unique checkpoint pass-004-final. No cleanup authorized or performed.

Round4 data_regions supported annotation/validation complete in active owned server;216 total regions planned. Durable exact plan analysis/round04/annotation-plan.json. Saving roundtrip candidate next; original current state still input until verified reload.

Round4 code_runs supported annotation/validation complete in active owned server;216 total regions planned. Durable exact plan analysis/round04/annotation-plan.json. Saving roundtrip candidate next; original current state still input until verified reload.

Round4 acceptance saved:5525 Code+14206 Data=19731 Static new bytes,255238 classified/6922 unknown. Prior20913 regions intact; new58 contiguous Code runs retain exact2424 instruction views in durable audit. Supported map.load(roundtrip)/validate/save/export passed; serialized16261991 bytes.602 direct candidate control targets checked, no unknown target or Data conflict; all8 conditional frontier continuation physical roots covered (independent-frontier-audit.json). Unique checkpoint pass-004-final generation/rebuild active; final counts/identities/handoff pending.

## Round4 disassembly — phase complete, ROM incomplete

ROM classification: 97.36% (255238 / 262160 bytes classified; 6922 bytes unknown).

Accepted19731 Static bytes:5525 Code+14206 Data. Prior20913 regions preserved exactly. Code44266, Data/Image210972.53 exact unknown intervals. Detailed counts and complements analysis/round04/classification-counts.json and unknown-ranges.json.

| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG0 | 0 | 8192 | 0 |
| PRG1 | 873 | 7319 | 0 |
| PRG2 | 0 | 8192 | 0 |
| PRG3 | 0 | 8192 | 0 |
| PRG4 | 0 | 8192 | 0 |
| PRG5 | 437 | 7755 | 0 |
| PRG6 | 4064 | 3842 | 286 |
| PRG7 | 4581 | 3252 | 359 |
| PRG8 | 2253 | 5939 | 0 |
| PRG9 | 1516 | 6676 | 0 |
| PRG10 | 6840 | 1345 | 7 |
| PRG11 | 7307 | 845 | 40 |
| PRG12 | 1787 | 636 | 5769 |
| PRG13 | 1302 | 6549 | 341 |
| PRG14 | 6886 | 1258 | 48 |
| PRG15 | 6420 | 1700 | 72 |
| CHR0–CHR15, each | 0 | 8192 | 0 |


Fresh2424 instructions/explicit views match physical bytes and bank mapping.158 Data claims match full immutable bytes and instruction-aligned indexed consumers.602 direct control targets have no unknown/Data conflict; all8 conditional frontier roots physically covered. Independent review analysis/round04/structural-review.md, independent-code-decode.json, independent-data-audit.json and independent-frontier-audit.json. Main-mode3 static B6B5 caller resolved; natural execution remains unobserved. Scene8/9 pair6 local preservation, conditional negative-A0/stage1 BC64/EA6B continuations and918D exact two-inline-byte barrier kept distinct from universal safety. No new uncovered useful ordinary continuation found.

Both ready leads R3-001/R3-002 verified with prior histories preserved (lead-outcomes.json). New shop scene8/action evidence and broad prior progression reused, no unchanged replay. Residual actor/platform ownership ambiguity and ten-byte trailer remain localized; no terminal exhaustion claim. No current-source commentary performed; maintained source unchanged and next phase must cover newly accepted scope. Preserve B086/B205 operand-entry idioms.

Supported map.load/validate/save/export roundtrip passed before unique checkpoint maps/pass-004-final.json. generated/pass-004-final source rebuild PASSED byte_identical=true, analysis/pass-004-final-verification.json. Final state/current/checkpoint equality, original ROM hash, maintained-source hashes and preserved prior regions in analysis/round04/final-identity-check.json.

Toolkit issue NES-MAP-001 remains recorded at analysis/toolkit-issues.md; no new toolkit issues found. Kept new evidence concise+durable and grouped only contiguous same-context new instructions into58 Code runs, preserving all2424 exact instruction records. Final map16261991 bytes under16MiB cap. No toolkit/source changes, archive/publication/commit/cleanup/deletion. Owned server terminated. Next: full current-source commentary, then redirect. Compact handoff analysis/handoffs/round04-disassembly.md.

Round4 commentary active: entire prior commentary preserved at analysis/round-04/prior-commentary; preparing changed map baseline. Full readability pending.

Round4 commentary active: exact carry complete,20913 unchanged classified regions/235507 bytes retain prose/review; carry rebuild byte-identical. Functional annotations drafted for all58 new Code runs (5525 bytes); source application and158 Data intervals underway. Remaining frontier: apply new annotations, inspect changed old dependencies/unknown notes, fresh verification, scope/location validation and reading-copy refresh. No phase handoff yet.

Round4 annotation boundary: all58 new Code runs/5525 bytes and158 new Data intervals/14206 bytes reviewed. Added22 internal shop routine explanations and corrected memory operands to canonical RAM symbols; changed B6B5 static caller and conditional bank/return prose reviewed. Fresh coherent rebuild passed byte-identical. Remaining frontier: final operand polish, refresh all review source locations, complete full-source scope scan, fresh final verify/read and handoff. Physical00CAA2..00CAA4 inline header remains Unknown under unchanged map and is locally explained.

Round4 commentary COMPLETE: full current255238 classified bytes readable;53 Unknown intervals/6922 bytes honestly explained;21182 scaffold records/7295 units reviewed. New58 Code runs+158 Data intervals and changed dependencies complete. Fresh final byte-identical verification+supported read+full scope/hash/no-gap checks passed. See analysis/handoffs/round04-commentary.md and analysis/round-04/commentary-scope-check.json. Final editorial audit pending; map/state/ROM unchanged, no active process or cleanup. Next redirect; narrow918D header2 structural reconciliation remains.

## Round04 redirect active — round04-20261127d
Input pass-004-final/current255238 classified,6922 unknown/53 intervals; current-source readability gate complete. Unique research-only attempt analysis/redirect/round04-20261127d. First narrow918D header reconciliation then all concrete promising actor/platform, orphan-fragment and binary-trailer opportunities; structural contracts separate natural reachability. Prior outcomes/evidence preserved. No map/source/state/toolkit edits or cleanup/deletion.

Round04 redirect productive revised inference: primary accepted8007..80C7 dispatch prefix+F980 consumer supplies local structural actor-entry preconditions; natural constructor values are not required for Static structure. Prior producer-only rejection narrowed. Coherent actor-field/state/geometry contracts independently support candidate bodies, nested inline words bounded by distinct global/first-handler entries, and alternate palette/scene/motion/helper siblings. Strict return failures91D1/91D4 are separated from their unchanged-type ordinary continuations. Candidate~5649 decode-view bytes before uniqueness audit, accepted unchanged; exact iteration01/02 and current nodes/proofs persisted. Continuing all connected nested handlers then independent shop parameters/trailer boundary inspection. No live gameplay replay or structural edit.

## Round04 redirect — combined ready handoff
analysis/handoffs/round04-redirect.md; unique attempt analysis/redirect/round04-20261127d. Exact6907 proposed unique bytes=5862 Code+1045 Data;2513 distinct starts/2518 views,86 physical Code intervals,68 Data intervals including29 inline tables/242bytes. Accepted stays255238/262160 (97.36%),6922 Unknown/53 intervals. Candidate byte/control audits pass0conflicts/0uncovered direct targets, all25 strict frontiers conditionally covered. If accepted residual15bytes/6intervals: five isolated60 bytes plus10binary trailer. Exact53-range dispositions+neighbors/contexts and post-proposal complement retained. R4-001/R4-002 ready; all previous lead histories preserved.

Corrected producer-only actor premise with accepted8001/F98096word prefix+coherent local field/stack/phase contracts; followed all productive nested actor/platform handlers and independent palette/scene/motion/contact/geometry/editor helpers. Two-byte918D inline text origin reconciled. Newly accepted shop readers and split-immediate BC01 palette/ECD1 metatile sources resolve missed Data. Full methods/primary comparison/remaining competing claims in research-review.md. No arbitrary gameplay or unchanged replay. Ready independent disassembly then current-source commentary/redirect, not terminal exhaustion. Original ROM/current/state/checkpoint/source hashes unchanged in handoff-identities.json; no live process, toolkit/map/source changes, cleanup/deletion/archive/publication/commit.42MiB attempt,2.5GiB free.

## Round5 disassembly active
Input pass-004-final/current/state255238 classified/6922 unknown. Independent round04-20261127d structural review underway: exact actor96-word prefix contract, nested inline barriers, helper/parameter/source contracts and conditional return frontiers. No accepted changes; broad/shop/ending evidence reused. Frontier: fresh2518 views,68 Data intervals, annotations with map-cap preflight, supported reload/save/export and unique pass-005-final rebuild.

Round5 data_regions supported annotation/validation complete in active owned server;154 total regions planned. Durable exact plan analysis/round05/annotation-plan.json. Saving roundtrip candidate next; original current state still input until verified reload.

Round5 code_runs supported annotation/validation complete in active owned server;154 total regions planned. Durable exact plan analysis/round05/annotation-plan.json. Saving roundtrip candidate next; original current state still input until verified reload.

Round5 accepted supported batch6907 Static bytes=5862 Code+1045 Data;262145 classified/15 unknown. Prior21129 regions preserved exactly;86 new Code runs retain2518 effective views/2513 starts in durable audit. Supported file reload/validate/save/export passed; map16341689bytes,435527 headroom. Unique pass-005-final validation/generation/rebuild next; no maintained commentary edits or terminal exhaustion claim.

## Round5 disassembly — phase complete, ROM incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

Accepted6907 Static bytes:5862 Code+1045 Data. Total Code50128, Data/Image212017. Prior21129 regions preserved exactly.6 exact unknown intervals in analysis/round05/unknown-ranges.json; complete per-bank counts classification-counts.json.

| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| header | 0 | 16 | 0 |
| PRG0 | 0 | 8192 | 0 |
| PRG1 | 873 | 7319 | 0 |
| PRG2 | 0 | 8192 | 0 |
| PRG3 | 0 | 8192 | 0 |
| PRG4 | 0 | 8192 | 0 |
| PRG5 | 437 | 7755 | 0 |
| PRG6 | 4147 | 4044 | 1 |
| PRG7 | 4889 | 3302 | 1 |
| PRG8 | 2253 | 5939 | 0 |
| PRG9 | 1516 | 6676 | 0 |
| PRG10 | 6846 | 1345 | 1 |
| PRG11 | 7309 | 883 | 0 |
| PRG12 | 6829 | 1362 | 1 |
| PRG13 | 1619 | 6573 | 0 |
| PRG14 | 6934 | 1258 | 0 |
| PRG15 | 6476 | 1705 | 11 |
| CHR0–CHR15, each | 0 | 8192 | 0 |


Independent review analysis/round05/structural-review.md:2518 fresh effective instruction views/2513 starts reproduce5862 unique Code bytes;68 Data claims reproduce immutable bytes and80 instruction-aligned readers.813 direct targets have no Unknown/Data conflict. Exact96-word accepted actor prefix and29 nested tables/242bytes audited; all25 strict frontiers covered under their distinct local ordinary-return conditions.91D1/91D4 unchanged-type return versus deliberate changed-type unwind,96C7 phase0,BC75 input condition and Normal bank restoration remain separate from global safety.918D consumes exact2byte9BA7 origin. Split-immediate BC01 palette/ECD1 metatile sources have bounded consumer contracts. No unclassified useful connected continuation exposed in this pass.

R4-001/R4-002 verified with all prior histories preserved; lead-outcomes.json. Broad stages1..5, actors60/61, shop scene8 dialogue/confirmation/insufficient-money and ending evidence reused; no unchanged replay or new natural-reachability claim. Five isolated60 bytes00D8A3/00FCBD/014D38/018FF0/01EA85 and ten binary020000..02000A bytes remain ambiguous. This is a phase handoff, no terminal exhaustion declaration. Full current-source commentary then redirect required; maintained source unchanged. B086/B205 operand-entry idioms preserved.

Supported file map.load/validate/save/export passed, followed by fresh CLI validation/generation and unique maps/pass-005-final.json checkpoint. generated/pass-005-final byte-identical rebuild PASSED; analysis/pass-005-final-verification.json. Final ROM/state/current/checkpoint/prior-region/source identities in analysis/round05/final-identity-check.json. Map16341689 bytes, headroom435527 under16MiB. New86 contiguous Code runs retain complete exact views in local audit;68 new Data regions.

Toolkit issue NES-MAP-001 remains at analysis/toolkit-issues.md; no new toolkit issues found. No toolkit/maintained-source edit, cleanup/deletion, archive/publication or commit. All owned servers terminated. Compact handoff analysis/handoffs/round05-disassembly.md.

## Round 5 commentary active
Entire prior commentary preserved at analysis/round-05/prior-commentary. Fresh preparation and exact physical carry pending; full 86 Code runs/68 Data intervals and dependency review remain. No readability completion claimed.

Round5 commentary:21129 exact regions carried,86 Code runs annotated and verified byte-identically;68 Data intervals annotated. Actual remaining frontier: affected old dependency claims, internal phase labels, full inventory/source-location refresh, final verify/read.

## Round 5 commentary — full current-source readability complete

All262145 classified bytes explained;86 new Code runs/68 Data intervals plus affected prior dependencies reviewed.21289 scaffold records and7450 units reviewed, six exact Unknown intervals locally explained, no readability gaps. Fresh byte-identical verification and refreshed reading copy passed; scope evidence analysis/round-05/commentary-scope-check.json. Classification remains99.99%/15 Unknown bytes; final editorial audit pending. Compact handoff analysis/handoffs/round05-commentary.md.

## Round05 redirect — round05-20261127e

Read full-current-source commentary handoff/scope and primary residual/neighbor evidence. Recomputed exact complement from unchanged pass005 map SHA09916ee4a852ba2aec64006cfd5ccf595f68519817f5db028631589531a23dc0:15 Unknown bytes/6 intervals. Unique research attempt analysis/redirect/round05-20261127e. Tested localized generic-data and redundant-RTS inferences without demanding natural producers or a universal reader; raw PRG word matches distinguish real bank9BCAC table from bank7BCAD, and cross-instruction8D28 coincidence. No ready proposal; no unchanged replay. Compact decisive rejection review saved for mandatory coordinator inspection before terminal incomplete acceptance. All six exact dispositions, primary slices and potential future discriminators retained. Reviewed broad gameplay checklist (later stages and ending already visited); no new useful shortcut. Map/state/source/ROM/toolkit unchanged. NES-MAP-001 persists; no newly found issue.2.3GiB free; no cleanup. Handoff analysis/handoffs/round05-redirect.md.

## Final editorial acceptance — 2026-11-27

Current-source readability and final editorial review complete; no deferred readability ranges. Reused round05 full-scope review and accepted terminal redirect rationale. Corrected106 constant-as-memory operands (including ButtonsPressed and Scratch04),302 misleading generated branch identifiers, and13 small-arm mechanical source notes. Capped91 inherited unit extents at the next primary routine boundary; preserved7450 prior records at corrected extents and added153 shared owning-routine records. Current inventory:21289 reviewed scaffold entries,7603 distinct name/range unit records,20558 per-row associations across18197 Code rows. These association counts do not imply new independent discoveries. All41847 source references validate.

Fresh stock verify passed ok=true/byte_identical=true and stock read refreshed the reading copy. Final unchanged supported commentary.py audit passed with21289 regions/20558 associations, byte-identical rebuild and refreshed reading copy, executed through a source-only immutable read/split runtime cache; zero checks skipped, source hashes before/after and toolkit script hash unchanged. Stock audit attempts were stopped before the final cached run. Method, source hashes and no-gap evidence: commentary/editorial-audit.md and analysis/final-acceptance/editorial-20261127/. Current game.asm SHA6042f3a428c6292c3cdb2b27b3c5ad6db84f73241e32c1a0f70df78c2ef37d8e; symbols.inc SHA7503b160decef87810f31056756df005e8b02a6c074c2c156903618ca4d690e4.

Classification remains INCOMPLETE:262145/262160 classified99.99%,15 Unknown bytes in six explained intervals. Original game meanings and unrestricted selector/bank/reachability assumptions remain qualified in uncertainties.md. ROM/map/state and toolkit unchanged; NES-MAP-001 persists. No archive/publication/commit/cleanup/deletion. No active process/server remains from this phase. Final handoff: analysis/handoffs/final-editorial.md.

## Terminal coordinator acceptance — orchestration complete, ROM incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

Round05 redirect completed with no ready leads. Coordinator inspected its localized rejection review, decisive primary source/ROM neighborhoods, raw matches and effective-bank distinction; accepted sound terminal incomplete rationale in analysis/final-coordinator/rejection-acceptance.md. Final editorial worker then corrected concrete aliases, misleading branch names, small-arm descriptions and overreaching review-unit boundaries; no classification/map/state change. Final supported audit and fresh byte-identical verification/read passed. Audit used unchanged script with local immutable-source read/split cache, zero checks skipped; stock verify/read passed separately. All classified source readable; no pending readability or editorial scope.

Final checkpoint pass-005-final; exact15-byte/six-interval complement unchanged. Full terminal handoff analysis/handoffs/terminal.md separates orchestration completion from incomplete ROM classification, records gameplay/reachability limits, remaining future discriminators and toolkit issue NES-MAP-001. Archive contract inspected, archive-options.json refreshed with all contract-visible Markdown accounted, preserving conclusions/handoffs/history and omitting only identical duplicated instruction copies. No archive execution, cleanup/deletion, publication, commit or toolkit edits. Current-source identities and requirement checks in analysis/final-coordinator/terminal-check.json. No active phase writer/server; workflow terminal on unchanged evidence.
