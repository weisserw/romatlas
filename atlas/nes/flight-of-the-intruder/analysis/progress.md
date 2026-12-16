# Current authoritative status — terminal handoff

Coordinator workflow complete with **justified terminal structural incomplete**; ROM classification is NOT complete.
ROM classification: 99.98% (131068 / 131088 bytes classified; 20 bytes unknown in seven physical intervals).

Final checkpoint `pass-003-reviewed`; current state/map validated and equal frozen checkpoint. Full current-source readability and final editorial audit passed; fresh configured rebuild byte-identical and reading copy refreshed. All workers/processes finished. No ready lead, productive interrupted research or pending editorial work remains on current evidence. See [terminal handoff](terminal-handoff.md), [coordinator rejection review](coordinator-rejection-review.md), [structural verification](coordinator-structural-verification.json), [final editorial verification](final-editorial-verification.json) and [document-selection audit](archive-selection-audit.json).

`archive-options.json` is ready: all final conclusions/handoffs selected; only duplicate instruction-template snapshots omitted. No archive, cleanup, deletion, publication, input change or toolkit modification performed. Original ROM hash unchanged. Unknowns and artificial-route/incoming-landing limits remain explicit. Reopen only for new evidence or a justified discriminating inference; historical records below are preserved and superseded by this terminal status.

---



## 2026-12-11T03:00:03.202690+00:00 Redirect round1 COMPLETE — ready for independent disassembly
All research and final packet checks complete. Proposal78162 unique bytes (Code11100: fetched4718/Static6382; Data66775; Text287); residual485 if accepted. Baseline52441 classified/78647 unknown unchanged. Ready leads and recipes persisted in analysis/leads.json; authoritative compact handoff analysis/redirect-round1-handoff.md, packet analysis/redirect/round1-20261211/review-index.json. No live operation, failed gate or pending writing. Sequential disassembly may begin after completion marker. No archive/toolkit/source/map mutation.

# Current authoritative status — round1 redirect active

Coordinator accepted full current-source commentary using commentary-round1/scope-assessment.json and batch-016-verification.json. Structural checkpoint pass-001-audited unchanged:52,441 classified /78,647 unknown. Investigating connected resource/upload contracts plus independent static-return and campaign opportunities in analysis/redirect/round1-20261211/. No archive or classification writes authorized in this phase.

# Current authoritative status — round 1 disassembly finished

ROM classification: 40.00% (52441 / 131088 bytes classified; 78647 bytes unknown).

Incomplete ROM classification; phase complete. Checkpoint **pass-001-audited** validated and rebuilt byte-identically. Current internal state and current/frozen maps are identical (SHA-256 `798e42fd1446b5c3926a8e344758ed5d989f01a466a40e41c575eb663f8fa937`). See [verification](pass-001-audited-verification.json), [compact handoff](disassembly-round1-handoff.md), [counts/per-bank](pass-001/counts.json), [unknown complement](pass-001/unknown-ranges.json), [scenario checklist](scenarios.json), [lead ledger](leads.json). No live operation remains. Next phase is commentary, then redirect. No toolkit issues found; [report](toolkit-issues.md).

The chronological records below preserve intermediate state and are superseded by this status and the final round-1 record.

---

# Disassembly progress

Round 1 disassembly in progress. Initial map was empty; verified baseline established via `run.py inspect` and `run.py baseline`. Baseline byte-identical: [baseline verification](baseline-verification.json), [map](../maps/baseline.json). Configured binary `/root/romatlas/target/release/romatlas`; input unchanged.

Current frontier: mapper 2, 128 KiB PRG, no CHR ROM. Vectors NMI C600, reset C000, IRQ C68B. Static vector roots stop conservatively at calls and mapper-affecting stores. Initial startup accepted 414 instruction starts, with switchable bank pair 12/13 reached. ROM-local text identifies Flight of the Intruder. Manual-derived controller/progression hypotheses recorded in [gameplay.md](gameplay.md).

Local artifacts in `analysis/pass-001/`: initial `discover.json`, `static-vectors.json`, licensing frames boot0–boot5, durable `title-snapshot.json` at frame 180 (still licensing). Exploratory `analysis/scratch/play.py` currently advances 600 more frames then captures contexts/coverage/snapshot for each scenario; bounded 100M CPU-tick/300s operation. The 180-frame first probe timed out at 30s and was replaced by smaller successful boot batches. Primary state remains empty until supported annotation batch; raw baseline is not classification.

Prepared annotation recipe `analysis/scratch/annotate.py` consumes durable contexts, static branch/fallthrough closure and conservatively bounded generic uniform data. It has not yet run. Do not trust proposed annotations before validation. Need inspect title/map frame, apply manual controls and identify supported RAM mission/waypoint transitions before broad progression shortcut attempts.

ROM classification: 0.00% (0 / 131088 bytes classified; 131088 bytes unknown).

No toolkit issues found so far; see [toolkit-issues.md](toolkit-issues.md). Phase incomplete and active; no handoff yet.

## Live frontier update
Natural play now reaches F-4 cockpit after carrier launch: `snapshot-cockpit-missile.json`, frame 3398; fire, steering and weapon selection sampled. Correct launch input is Left, after briefing/zoom/takeoff initialization. Large intervals are trace-disabled with the final ten frames traced; scripts record this explicitly.

Source inspection established five mode initialization records at CPU C007–C02E, selectors at C02F, mode dispatch at C49F, RAM $44 requested mode and $35 bit0 transition request. Current mode handlers live in $45–$4A; $44 may already hold the next mode. Source-backed RAM shortcut batch `shortcuts.py` restores clean cockpit snapshot for each experiment: mode1/mode2 transitions through ordinary dispatcher; mission6/mission12 map refresh with $B9 paired text selector, $073C mission index and $074E/$074F/$0724 route flags. These are artificial-state experiments, not natural reachability. Results pending; never infer successful visit from RAM writes alone. Consumer/contract decodes retained under `analysis/pass-001/*contract*.json`, `*transition*.json`, `text-consumer.json`.


## Round 1 disassembly completed — incomplete ROM classification

ROM classification: 40.00% (52441 / 131088 bytes classified; 78647 bytes unknown).

Authoritative checkpoint: [pass-001-audited verification](pass-001-audited-verification.json), [portable current map](../maps/current.json), [frozen map](../maps/pass-001-audited.json), [generated source](../generated/pass-001-audited/game.asm), [internal state](state.json). Validation succeeded; ca65/ld65 rebuild is byte-identical. Earlier pass-001 and pass-001-final checkpoints remain historical; final audit removed 12 unsupported static bytes. Input SHA-256 remains `7ac70d72fbcbf62091bdaf7c465b4fb9e7efb116990b35f26f07a9cba8571348`. No toolkit/input edits, publication, archive or deletion performed.

21,765 Code bytes (15,228 Observed, 6,537 Static); 27,673 Data and 3,003 Text bytes. 1,006 regions all carry structural evidence; code has explicit execution views. Execution coverage is separate: 7,155 distinct fetched physical instruction starts across scenarios, 5,774 in natural scenario sets and 4,092 in artificial sets (overlap allowed). Max aggregate_dropped=0; event detail was intentionally disabled. Static paths are never labeled Observed, and artificial scenarios do not prove natural reachability.

| Physical 8 KiB PRG bank | Code | Data/Text | Unknown |
|---|---:|---:|---:|
| 0 | 2769 | 336 | 5087 |
| 1 | 4316 | 0 | 3876 |
| 2 | 0 | 2002 | 6190 |
| 3 | 0 | 1427 | 6765 |
| 4 | 0 | 5155 | 3037 |
| 5 | 0 | 568 | 7624 |
| 6 | 787 | 49 | 7356 |
| 7 | 2509 | 4058 | 1625 |
| 8 | 5537 | 0 | 2655 |
| 9 | 871 | 3044 | 4277 |
| 10 | 0 | 3937 | 4255 |
| 11 | 0 | 1672 | 6520 |
| 12 | 0 | 2031 | 6161 |
| 13 | 0 | 3088 | 5104 |
| 14 | 3588 | 1340 | 3264 |
| 15 | 1388 | 1953 | 4851 |

The 16-byte header is classified Data separately. Full machine-readable counts and exact unknown complement: [counts](pass-001/counts.json), [unknown ranges](pass-001/unknown-ranges.json). No CHR ROM or trainer.

Static evidence: validated reset/NMI/IRQ vectors, fetched bank-aware roots and bounded branch/fallthrough closure; direct JSR entry contracts were explored in three shrinking batches, without propagating across returns or mapper stores. Specific data includes five eight-byte mode dispatch records, five effective mapper selectors, text pointer data, mission/screen/rank text and hardware vectors/header. [Uniform-data evidence](pass-001/uniform-data.json) documents 27,538 generic data bytes: uniform 00/FF interiors, nearby boundary inspection and conflicting-code check; eight-byte margins retained unknown, purpose unresolved. Generic data is a completed structural classification, with no unsupported fill-purpose claim.

Audit correction: hypothetical NMI branch at C612 calls $81F9. Under bank pairs0/1,6/7,10/11,12/13 the targets produced incoherent KIL/BRK/stack fragments; direct call plus valid decoding was insufficient because flag/bank entry preconditions were not proved. Removed 12 bytes (physical 521..523,49673..49676,82441..82444,98825); these stay unknown. Bank8 $81F9 was actually fetched in cockpit scenarios and remains code. [Call audit](pass-001/call-audit.json), lead R1-NMI-CONTEXT. This is a localized rejection, not a claim that these bytes are dead or generic data.

Gameplay: natural licensing/title, mission-one map/briefing, carrier launch and F-4 combat were visited and exercised. Supported artificial mode initialization visited A-6 sea-target combat. Later mission6/12 map patches, landing variants and ending attempts did not prove their full intended states. [Scenario checklist/recipes](scenarios.json) preserves precise inputs, RAM patches, budgets, captures and obstacles; [gameplay research](gameplay.md) records manual source and unconfirmed routes. Representative easy gains were followed; further progress needs campaign/consumer contracts rather than longer early-game repetition or more arbitrary patches.

Next separate phase: commentary across all current classified source, then redirect. Lead IDs: R1-ASSETS, R1-PROGRESSION, R1-STATIC-CALLS; verified R1-MODES and narrowed rejection R1-NMI-CONTEXT. No terminal exhaustion claim: obvious missing facts and concrete redirect tests are recorded in [leads](leads.json) and [handoff](disassembly-round1-handoff.md). Full readability/editorial audit remains deferred to its assigned phase.

No toolkit issues found. [Persistent toolkit report](toolkit-issues.md). Disk at handoff: approximately 27 GiB free; cited evidence retained and scratch under 1 MiB.

## Round 1 commentary — interrupted, same-phase continuation required

Input and structural output checkpoint: `pass-001-audited`; classification unchanged at 40.00% (52,441/131,088 bytes). Prepared frozen commentary baseline, then reviewed all data/text and unknown boundaries plus classified code fragments physical 23..8193. Added flight mechanics/symbols and common hardware names. Byte-identical verification passed and reading copy refreshed; [partial verification](commentary-round1/batch-001-verification.json). Full current-source readability remains incomplete; final audit pending. No leads consumed/produced, no redirect or disassembly. Resume first pending code at physical 8193; [exact frontier](commentary-round1/frontier.json), [continuation handoff](commentary-round1-handoff.md), [commentary progress](../commentary/progress.md). Do not advance phases until the remaining classified code has full naming/comment assessment and the handoff gate passes.

## Round 1 commentary continuation — batches 002–004, still incomplete

Preserved the prepared baseline and all batch001 review credit. Reviewed another 5,118 code bytes: all remaining bank-pair0/1 classified fragments through physical14755, then bank6 classified screen/queue/coordinate fragments through physical56728. Source now explains scene input/configuration latches, two signed fixed-point motion axes, raster timing and buffers, decimal indicators, paired sprites, screen acceptance/deadlines, queued tile/attribute writes and specialized bounded-coordinate arithmetic. Added 87 routine-family explanations and consistent scoped operand aliases. Unknown bytes retain prior honest boundary notes; no map/state/classification edits.

Current review: all30,676 data/text bytes, all78,647 unknown boundary bytes and7,872 code bytes reviewed. Code backlog:13,893 bytes across603 ranges; first physical57800 CPU$A1B8, banks[6,7,14,15]. [Exact same-phase frontier](commentary-round1/frontier.json); [continuation handoff](commentary-round1-handoff.md). Configuration/event identities, screen identity and fixed-bank transfer/consumer contracts remain tentative where source explains only mechanics. Full current-source readability remains incomplete; no redirect/disassembly/final audit.

Fresh configured-binary verification passed byte-identically; source SHA256 `78c942ee188364b340f5dec1ed652682b7af910088d9d849497393504cd4ed2b`; reading-after.asm refreshed. [Batch004 verification](commentary-round1/batch-004-verification.json). No toolkit issues found. [Toolkit report](toolkit-issues.md) unchanged. Input and frozen structural checkpoint `pass-001-audited` unchanged; 52,441 classified /78,647 unknown bytes. Approximately27GiB free, scratch252KiB; nothing deleted.

## Round 1 commentary continuation — batch005, interrupted/incomplete

Reviewed all2,509 bank7 classified code bytes and added43 briefing/text/selection explanations. Total code reviewed10,381; pending11,384 bytes across511 ranges, first physical65559 CPU$8007 banks[8,9,14,15]. All data/text and unknown-boundary review credit retained. Source explains selection-tree bits, queued glyph/text display, stream pacing/skipping and dynamic status/rank substitutions. Meaning/table-domain uncertainties remain in source and commentary/uncertainties.md.

Corrected a local editor's zero-page indirect length handling after a rejected verification; repaired affected bank6 annotation coordinates. Fresh configured-binary verification then passed byte-identically, digest `4c8f70cceff6cc3f413c3ddb97ffc3fcb524f53086167e3e226fceba87ddc419`; reading copy current. [Batch005 verification](commentary-round1/batch-005-verification.json), [exact frontier](commentary-round1/frontier.json), [compact continuation handoff](commentary-round1-handoff.md). Full readability remains incomplete; same-phase continuation required. No audit/redirect/disassembly/toolkit or input edits. No toolkit issues found.

Batches006–007 continued bank-pair8/9, reviewing 2,432 additional code bytes (37 routine-family explanations) through physical68339 exclusive. Total reviewed code12,813; pending8,952 across421 ranges, first physical68339 CPU$8AE3 banks[8,9,14,15]. Source now explains timed PPU bands/footer DMA, frame cadence, object proximity, signed paired accumulators, bounded controls, OAM instruments and projected/flat raster parameters. Preserve exact delay timing, ones-complement proximity asymmetry and unstored endpoint constants; game units and some helper contracts remain uncertain. A routine crossed a structural region boundary; its whole extent was inspected and split into meaningful units before saving batch007 accounting. Fresh configured verification passed byte-identically; digest28757985b58f888c0015cac40ae079ec05f8e46b2fd0dc5dab9e22b7ee892167. Reading copy refreshed. Full readability remains incomplete; no final audit/redirect/classification/toolkit changes. Disk27GiB free; historical evidence retained.

Batches008–010 reviewed2,300 further classified code bytes through physical71588 exclusive: status/gauge queues, cockpit messages, four transient effect slots, a circular sprite window, repeated coordinate steps, resource depletion/display, target palette/animation/action fragments and automatic steering input synthesis. Added52 routine-family explanations plus bounded-control and automatic-mode symbols. Total reviewed code15,113; pending6,652 across309 ranges, first physical71588 CPU$9794 banks[8,9,14,15]. Message selector values at least$10 preserve the original self-loop; fragment gaps and unknown flag setup remain explicit. Latest batch010 verification passed byte-identically, digest8339c19cf68786500d597d71f184fb76be07d915328b67337bbaae432a8f89cd; reading copy current. No final audit or phase transition.

Batches011–013 reviewed2,548 more code bytes: all remaining switchable bank8 scope/status/mode-loop fragments and fixed-bank reset/mode dispatch/NMI/palette/transfer setup through physical116762. Bank8's main loop now calls descriptive existing bank8 helper symbols. Fixed-bank RAM aliases distinguish callback pointers, NMI gate, queue cursors, mapper selection and display flags. Physical switchable-bank contexts remain separate; the NMI call to$81F9 is explicitly bank-dependent and does not reopen rejected contexts. Current code reviewed17,661; pending4,104 across176 ranges, first physical117327 CPU$CA3F banks[0,1,14,15]. Fresh batch013 verification passed byte-identically, digestc102e31b358b8486d7906256e70f6c67684fd6a39f0197f59c1a776b66a5569d; reading copy refreshed. Scope/readability completion and final audit still pending. No structural/input/toolkit changes.

Batches014–015 reviewed2,716 fixed-bank code bytes: controller sampling, multiplication, resource/pattern uploads, campaign setup, decimal fragments, complete classified sprite ordering/clipping/emission, glyph queueing, direction/scalar integration, relative-view movement and fixed-bank mapper wrappers. Current code20,377 reviewed;1,388 pending across71 ranges, first physical123742 CPU$E34E. New renderer symbols explain composite dimensions, row/column origins, strides, orientation and OAM bounds. Fresh batch015 verification passed byte-identically, digestc0493f45fa58c6e9298dc2dcd1a25f8884b09b8b8a1ea3e5310f42b710e5b686; reading copy refreshed. Remaining work is sound/music code plus whole-current-source scope/dependency assessment. No final audit or phase advance.

Round1 commentary current-source readability is complete (batch016). All21,765 classified code bytes,27,673 data bytes and3,003 text bytes are reviewed; all78,647 unknown bytes retain boundary/uncertainty notes. The1311-entry full-ROM scaffold is preserved, all969 code regions have complete reviewed unit coverage, and409 meaningful code-family names resolve to source labels. No pending classified ranges remain. The scope/dependency assessment reused valid prior credit, corrected the DA10 coordinate-cell wrapper and negative-glyph return contract, and restored an older missing short-animation entry label/split at CPU$9469. Source now names fixed calls consistently across callers, plus renderer/motion/glyph/audio fields. Unclassified request-stub selector bytes remain unknown rather than borrowing adjacent effect IDs.

Fresh configured-binary rebuild passed byte-identically to input/game.nes; final source digest5f53d02dcfe63b46f81e38e068ba9e89bce4fef002840be287f7fafdf2214e51. Reading copy refreshed. Frozen map/state hashes and original ROM identity match the baseline. See commentary-round1/scope-assessment.json, batch-016-verification.json and frontier.json. Classification remains52,441/131,088 bytes (40.00%), with78,647 unknown. Current-source readability completion does not imply whole-ROM classification or final editorial acceptance. editorial_audit stays pending; final audit was not run. No redirect/disassembly/classification/toolkit/input changes, publication, deletion or archive. Disk27GiB free; scratch252KiB retained.

## Round1 redirect active — durable research frontier
Coordinator accepted commentary-round1/scope-assessment.json and batch016 byte-identical gate. Redirect work is in analysis/redirect/round1-20261211/; frontier.md records connected asset/upload contracts, C80A transfer continuation, corrected scripted campaign shortcut and planned conservative fixed-callee return analysis. Checkpoint pass-001-audited remains unchanged (52,441 classified/78,647 unknown). progression.py currently running bounded30-frame calls; evidence saved per step. No classification/commentary/toolkit/input/archive changes. This is active research, not terminal exhaustion or a disassembly handoff.

Round1 redirect checkpoint: conservative fixed-return contracts completed (53 callees,150 roots,484 initial bytes); loader/fixed-mapper continuation expansion reached1281 distinct unknown candidate bytes, with conditional bank contracts recorded. Scripted late-campaign map initialized coherently with C3=11,nodeB048,stage23/route24 and working input; completed mission12 combat remains unproved. Released-choice and corrected ending tests active. Tile survey and complete256-entry bitreverse lookup support connected graphics proposals; checking boundaries/conflicts and newly exposed direct callees. All research and exact frontier in redirect/round1-20261211/; structural checkpoint unchanged.

Redirect latest: corrected ending reached explicit victory text and ordinary Start-driven campaign reset; later-campaign selection reached aircraft/sea scene. scenarios.json preserves artificial recipes and earlier failures. Combined connected static closure now4,478 unknown candidate bytes after following observed campaign roots, direct calls, conservative bank-aware return contracts,14 audio handlers, guarded object types and all3 newly exposed configuration callbacks. Eight complete graphics-bank non-code proposals and fixed/audio table proposals are being boundary/conflict-audited for a combined handoff. No structural changes; no terminal exhaustion claim. Exact active frontier: redirect/round1-20261211/frontier.md.

Redirect closure7 completed and exact packet refreshed:77,424 proposed bytes (10,422 Code /67,002 non-code including287 Text),1,223 residual if accepted; accepted map remains52,441 classified/78,647 unknown. No code/data or safe-store boundary conflicts. Final residual review identified explicit AD35 asynchronous-resume contract and qualified CCEA/effect-dispatch normal continuations; checking these last connected predicates before freezing package. No runtime gameplay operation; source/map/input remain unchanged. Durable frontier redirect/round1-20261211/frontier.md.

Redirect closure8 finished:10,508 static/observed code-candidate bytes after explicit async callback and qualified return review. Final progression checklist review justified one improved landing-focused route: corrected B9=11/pair5, scripted initialization and released selection inputs (old attempt used pair4/ordinary initialization). landing-shortcut.py active in bounded30-frame calls; exact source contract/patches/budgets in landing-shortcut-plan.json. No map/source/input changes; final package/lead/handoff pending this representative result.

Redirect final audit correction: unsupported bank0 object-table entries15..18 enter operands/KIL; their bank8 bodies are valid. Annotation-only wrapper summaries also carried incoming bank0 into selected-bank3 intermediate calls, creating a wrong-context99B0 entry. These are localized proposal defects, not accepted-map changes. Rebuilding from exact observed views + independently validated entry contracts, excluding rejected roots/descendants and correcting intermediate wrapper views. Prior candidate counts are provisional until clean rebuild/audit. Source/map/input remain frozen; redirect active, no handoff yet. Exact frontier redirect/round1-20261211/frontier.md.

Authoritative redirect correction complete: clean graph25 iterations, zero BRK/KIL, only intentional EC12/EC13 overlap, zero data/store conflicts. Current clean proposal77,720 bytes; accepted classification unchanged52,441/78,647. Historical bad bank0 actor entries15..18 and wrapper intermediate-view paths are rejected and excluded; primary artifacts localized-rejection-primary.json and clean-root-evidence.json. Final bounded residual role inspection identified two finite callback tables and explicit uploader/oscillator/volume-save helpers, now being closed before final lead/handoff freeze. No live emulator/server session at this checkpoint; exact frontier persisted.

Redirect finite work COMPLETE: corrected connected-final4 iterations ->11,072 Code candidates, final-leaf2 ->11,100. No live jobs or runtime experiments. Corrected opcode/overlap audit clean (only EC12/EC13), no old rejected entry/context seeds. Final writing/checks only: add16+4+40 new Data/table bytes, regenerate exact packet/ledger/counts, preserve/update ready lead histories, write compact handoff/review index/completion hashes. Accepted source/map/input remain unchanged. No new sweep or terminal-exhaustion decision; sequential independent disassembly follows the frozen ready package.

Final redirect packet/checks complete:78,162 proposed bytes (11,100 Code:4,718 artificial Observed /6,382 Static;66,775 Data +287 Text).485 not-proposed residual bytes if all accepted. Accepted map unchanged52,441/78,647; ROM/current/frozen map/current commented source hashes match. Completion checks pass; only EC12/EC13 intentional overlap, all new aggregate_dropped0, no live tools/failed gate/new research. Writing ready lead/pass history, compact handoff/review index/residual dispositions/completion hashes now, then stop for independent disassembly. Final readable/byte-identical acceptance still future work.

## Round2 disassembly active

Independent acceptance review is recorded in analysis/pass-002/independent-review.md, with all6,002 instruction/context records checked against configured-binary decoding and physical ROM translation, plus critical mapper/async/conditional-return/uploader/oscillator/save-family decodes. The frozen proposal is being annotated only over the existing unknown complement. Existing region metadata and all commentary source/review/history remain intact. Durable scripts: analysis/pass-002/review.py and apply.py; pre-annotation state/map copies: baseline-state.json/baseline-map.json. No replay of unchanged gameplay recipes; no input/toolkit/archive/publication/deletion. Save/export then fresh checkpoint verification pending. This is one active pass, not terminal exhaustion.

## Round2 disassembly completed — incomplete classification

ROM classification: 99.63% (130603 / 131088 bytes classified; 485 bytes unknown).

Accepted all78,162 uniquely new evidence-backed bytes from the independently reviewed connected packet:11,100 Code (4,718 artificial Observed;6,382 Static),66,775 Data and287 Text. Current totals: 32865 Code, 94448 Data, 3290 Text. Every original region survives exactly, including evidence/views/commentary metadata. Optional existing Static-to-Observed upgrades were not applied; they add no classified bytes. Code records preserve per-instruction bank contexts and EC12 canonical BIT plus EC13 alternate-entry evidence. B9B6 remains the JMP operand; non-code startsB9B7. Conditional/asynchronous interfaces retain qualified scope.

Authoritative new checkpoint: maps/pass-002-reviewed.json, generated/pass-002-reviewed/game.asm, analysis/pass-002-reviewed-verification.json. Internal analysis/state.json and maps/current.json saved and validated. Configured release binary generated and reassembled ca65/ld65 source byte-identically; ROM SHA-256 remains 7ac70d72fbcbf62091bdaf7c465b4fb9e7efb116990b35f26f07a9cba8571348. No toolkit/input changes. All prior commentary source/review/history remain untouched; generated new source requires a separate entire-current-source commentary pass. No archive/publication/deletion.

Evidence/independent reasoning: analysis/pass-002/independent-review.md, critical-decodes.json and instruction-review.json. Exact counts/per-bank totals and485-byte unknown complement: counts.json/unknown-ranges.json. Frozen primary packet: analysis/redirect/round1-20261211/review-index.json. R1-ASSETS, R1-PROGRESSION and R1-STATIC-CALLS verified for these structural slices; natural use remains unresolved for static entries and artificial routes. R1-NMI-CONTEXT remains rejected for its original wrong-context entries.

Reused corrected later-flight/victory experiments and representative milestone checklist in analysis/scenarios.json; no unchanged scenario replay. Landing remains unproved, and prior failed shortcuts remain historical. Existing saved fetch/context evidence sufficed for this pass; no new productive gameplay experiment was identified for the remaining mixed islands. This is an easy-gain stopping point, not terminal gameplay/investigation exhaustion. After commentary, redirect should review485 residual bytes and missing entry/stack/bank/indirect contracts using the exact complement; do not simply reinterpret all mixed gaps as Data. No toolkit issues found; preserve analysis/toolkit-issues.md.

| Physical 8 KiB bank | Code | Data/Text | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 5773 | 2401 | 8174 | 18 |
| 1 | 5759 | 2389 | 8148 | 44 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 1264 | 6923 | 8187 | 5 |
| 7 | 3230 | 4941 | 8171 | 21 |
| 8 | 7776 | 24 | 7800 | 392 |
| 9 | 1895 | 6297 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 5440 | 2747 | 8187 | 5 |
| 15 | 1728 | 6464 | 8192 | 0 |

Header16 bytes classified Data separately. Unknown gaps are excluded from totals.

Round2 final identities: completion.json confirms all packet-local redirect manifest files unchanged; its externally referenced analysis/leads.json changed intentionally for the round2 verified history. Existing1,006 baseline region records are preserved; new final map has6,260 regions. Code provenance totals19,946 Observed /12,919 Static bytes. Disk26GiB free; no scratch deletion or live jobs remain. See analysis/pass-002/completion.json.

Round2 commentary active (batch001), incomplete: entire round1 commentary preserved under analysis/round-2/commentary-round1; current source rebased by unchanged physical ranges, retaining 52,441 bytes of valid prior review. Newly classified data/text and 485 Unknown boundary notes reviewed against round2 accepted evidence. Reviewed 614 new Code bytes in flight setup/vector/display families; 10,486 new Code bytes plus explicit changed-dependency assessment remain. Exact frontier analysis/commentary-round2/frontier.json. Fresh configured verification byte-identical, digest f2cb1525f77494612fe5f31966c27aad3f7ea82961d316d37c8912ba1dc41b7f; reading copy refreshed. Full current-source readability gate is not complete; resume commentary, no redirect. Final editorial audit reserved.

Round2 commentary batches002–003: new Code reviewed3,336/11,100, pending7,764 bytes across banks1/6/7/8/9/14/15. Bank0 additions complete; AD35 asynchronous resume, EC12/EC13 dual entry, CCEA/D97F qualified returns and B9B6 operand boundary explained. Full source scope assessment and remaining changed dependencies pending. Latest byte-identical digest85194d60679983c3e1dded2401d62018dc45ca4aa998450637da000db4324d15; reading refreshed. Exact same-phase frontier analysis/commentary-round2/frontier.json; no phase transition.

Round2 commentary batch004 checkpoint, interrupted/incomplete: reviewed remaining1,069 bank6/7 new Code bytes; new Code reviewed4,405/11,100. Pending6,695: bank1=1,443; bank8=2,239; bank9=1,024; bank14=1,852; bank15=137. Exact3,122 fragments/views in commentary-round2/frontier.json, firstphysical8257 CPU$A031. Changed dependency/scope assessment remains;194 prose candidates saved for targeted review. Latest configured verification byte-identical, digestba6905dcb18e51383f75510af25240e37d0d375b4e8132a992540576d3642d52; reading refreshed. Map/state match new frozen baseline. Continue same commentary phase; no redirect/full-gate success/editorial audit. Compact continuation commentary-round2-handoff.md.

## Redirect round2 structural review started
pass-002-reviewed 130603/131088,485 unknown; current-source commentary accepted. Unique attempt analysis/redirect/round2-20261211-structural. Reopening localized residual contracts, preserving all old evidence. No classification changes.

Round2 redirect active checkpoint:22 bounded decode artifacts saved; server stopped. Actual finite consumers recovered at84AF (6B) and917B (7B); connected status entry9CA5/arrays and qualified async returns now under exact contract review. See analysis/redirect/round2-20261211-structural/frontier.md. Map/source/state unchanged.

## 2026-12-11T03:49:15.108877+00:00 Redirect round2 COMPLETE READY
pass-002-reviewed unchanged130603 classified/485unknown. Unique attempt analysis/redirect/round2-20261211-structural proposes465 Static bytes (432 Code/33 Data),20 predicted residual. Corrected actual consumers, finite status graph, bounded standalone helper/angle/actor contracts and qualified async returns;219-instruction boundary audit passed. Four new ready leads persisted. No live job, map/source/state/toolkit/input changes or publication. Sequential disassembly packet:analysis/redirect-round2-handoff.md and analysis/redirect/round2-20261211-structural/review-index.json. This is not terminal exhaustion.

## Round3 disassembly active
Independent exact-source/consumer/stack/effective-bank review: analysis/pass-003/independent-review.md. Frozen round2 packet465 Static bytes accepted in principle; configured219-instruction decode and target checks complete. Initial in-memory annotate attempt rejected a view missing required cpu field before any save; durable map/state unchanged. Correcting serialization to established view schema, preserving every prior annotation and commentary/source/history. No gameplay replay or other phase work. Checkpoint verification pending.

## Round3 disassembly completed — incomplete classification

ROM classification: 99.98% (131068 / 131088 bytes classified; 20 bytes unknown).

One bounded pass independently accepted465 Static bytes (432 Code,33 Data), with no execution/natural reachability claim. Totals33297 Code,94481 Data,3290 Text. All6260 existing regions and144 protected commentary/review files unchanged. Input/toolkit unchanged. Checkpoint maps/pass-003-reviewed.json and generated/pass-003-reviewed verified byte-identically with configured release binary; report analysis/pass-003-reviewed-verification.json. Internal state/export saved and valid.

Independent actual source/consumer/stack/bank reasoning: analysis/pass-003/independent-review.md; exact219 configured decodes and5 external instruction-start continuations: independent-decodes.json and review-checks.json. Frozen round2 packet unchanged. All four R2 leads verified: DIRECT-CONSUMERS13,STATUS-CALLBACK84,STATIC-HELPERS361,TEXT-RETURNS7 bytes; prior history preserved. Status0799 precondition0..6 and Y0..2;9CA4 table callback accepted,9CF8 unknown; text guarded/async two-frame qualifiers and C480 indirect boundary preserved.

Exact unknown complement:1411/5,4157/7,55495/4,56541/1,72968/1,117611/1,117770/1 (physical offset/length); analysis/pass-003/unknown-ranges.json. No unchanged gameplay replay: later-flight/victory already visited artificially; landing still lacks corrected incoming-approach contract. This is a connected ready-batch acceptance stop, not terminal exhaustion. Next separate phase commentary must integrate432 new Code bytes/33 Data bytes and changed dependency/boundary notes against all current classified source, reusing existing sound review. Original commentary/source/review unchanged here. Then redirect reviews20 residuals under evidence-policy.md. Final editorial audit pending. No toolkit issues found; analysis/toolkit-issues.md preserved.

| Physical8KiB bank | Code | Data/Text | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 5773 | 2407 | 8180 | 12 |
| 1 | 5803 | 2389 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 1264 | 6923 | 8187 | 5 |
| 7 | 3251 | 4941 | 8192 | 0 |
| 8 | 8140 | 51 | 8191 | 1 |
| 9 | 1895 | 6297 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 5443 | 2747 | 8190 | 2 |
| 15 | 1728 | 6464 | 8192 | 0 |

Header16 Data bytes counted separately. Exact counts: analysis/pass-003/counts.json. Disk26GiB free; scratch992KiB; no deletion/publication/archive or live worker jobs. Compact handoff analysis/disassembly-round3-handoff.md.

### Round3 commentary active
Separate sequential commentary worker; input pass-003-reviewed (99.98%,131068/131088 classified;20Unknown). Entire old commentary snapshot analysis/round-3/commentary-round2 preserved; exact-match source/reviews carried, only465 newly classified physical bytes integrated. Frontier analysis/commentary-round3/frontier.json. Annotation/dependency/full-current-source gate and fresh verify/read pending; final audit reserved.

### Round3 commentary complete
Output analysis/commentary-round3/checkpoint.json and commentary-round3-handoff.md. Complete current-source gate:131068 classified bytes reviewed,20Unknown honestly noted,0 pendingclassified/units; valid prior130603-byte review reused with full snapshot. All465 new bytes annotated; affected status/async/helper dependencies assessed. Fresh configured byte-identical verification final-verification.json, source46b5b52e82f4a3ebed916b5cf17062a18943fa6ab02dc489d5f7aaee04c184eb, reading refreshed. No new lead IDs; corrected9CA5 low-address carry wording from actual CLC, unchanged classification. Separate redirect next; editorial audit remains reserved.

### Round3 redirect active
Unique attempt analysis/redirect/round3-20261211-residual, input pass003-reviewed, source46b5b52 accepted;20Unknown unchanged. Exact-reference audit found bank aliases/byte accidents, no structural anchor. New source-supported finite-window approach initialization succeeded artificially: A3B1 target/countdown installed via ordinary bank0 update, unlike previous mode/pair-only attempts. Capture naming failure after90frames; no live process, no lost classification work. Exact frontier and capture caveat in attempt/frontier.md; repair capture once then follow supported downstream approach, continuing this redirect. No map/state/source/toolkit/ROM changes.

### Round3 redirect complete — coordinator rejection review pending
Input/output pass-003-reviewed unchanged:131068/131088 (99.98%),20Unknown/7intervals;0 proposed/accepted this redirect. Unique attempt analysis/redirect/round3-20261211-residual. Exact unknown-ledger.json refreshed from map and matches accepted complement. New target/target-minus-one and compatible indexed-reference audits plus narrow suffix/forwarder/return reasoning: structural-review.md links primary-source-excerpts.txt, actual decodes and frozen decisive arrays. No ready lead; R1-PROGRESSION appended, histories preserved.

Independent improved gameplay contract succeeded: finite bank0 windowA35D/A3B1 installed complete target/countdown;720frames artificial route through actual target match/control drain/A357 transition to coherent cockpit with representative input. Exact approach-result.json and selected snapshots/captures/contexts retained, no unknown fetches. Incoming landing remains attempted/unproved. Capture failures/continuation interruption transparently documented; final productive continuation completed, no live process remains. No unchanged gameplay sweep. Terminal-incomplete CANDIDATE requires coordinator inspection of primary reasoning in structural-review.md; not worker-final acceptance. Source46b5b52/current-source readability/fresh byte-identical prior verification unchanged; final editorial audit reserved. No ROM/map/state/source/toolkit edits, archive/publication/deletion. No toolkit issues found. Compact handoff analysis/redirect-round3-handoff.md.

### Final editorial acceptance complete
Separate final commentary worker reused whole-current-source review credit and checked targeted primary dependency/entry/bank/boundary corrections; no source edit needed. commentary/editorial-audit.md records prose findings/limits and review.json editorial_audit is reviewed. Supported final audit completed exit0:6289 regions,6265 unit records, fresh configured byte-identical verification and reading refresh. analysis/final-editorial-verification.json confirms input/map/state/frozen/source hashes unchanged and audit/current source46b5b52e82f4a3ebed916b5cf17062a18943fa6ab02dc489d5f7aaee04c184eb. No pending editorial work. Structural status remains incomplete131068/131088,20Unknown/7intervals. Compact handoff analysis/final-editorial-handoff.md; coordinator document accounting/terminal handoff remains. No archive/publication/deletion/toolkit/classification changes. Worker stopped writes.
