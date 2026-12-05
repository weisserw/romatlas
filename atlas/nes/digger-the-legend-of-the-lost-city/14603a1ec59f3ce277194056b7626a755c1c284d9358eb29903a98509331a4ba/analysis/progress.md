# Disassembly progress

Round 1; current phase: disassembly; in progress.

Verified raw-byte baseline: [report](baseline-verification.json), [map](../maps/baseline.json). Byte-identical rebuild passed; baseline is not classification.

Runtime frontier: Digger T. Rock copyright screen, natural frame 54, banks [0,1,2,3]. Persistent JSON-RPC worker active. Bounded trace aggregate has 805 contextual roots including RAM trampoline; startup discovery/evidence in [round-01](evidence/round-01/). Initial 180-frame request stopped by 10s timeout at frame 26; subsequent 60-frame request timed out at frame 54. No state edits yet. ROM unchanged. Need annotate inspected code, broaden gameplay and persist state/checkpoint.

Update: natural gameplay reached cavern 1 at frame 1063; [entry snapshot](evidence/round-01/entry.snapshot), [frame](evidence/round-01/game-entry.png). Exercised right+A 60 frames then B 15 frames through frame1138. 3361 contextual roots collected. Reviewed first coherent recursive batch: 3096 official instructions, 6645 bytes, 145 contiguous bank-consistent groups; annotation/checkpoint in progress. Full explicit request journal now retained in evidence/round-01/requests.jsonl. Broad later-stage shortcut RAM $07 has supported consumers; investigating initialized transition entry rather than changing stage during active play alone.

First classification checkpoint complete: [pass-001-initial verification](pass-001-initial-verification.json), 6645 code bytes, 145 regions, exact rebuild passed. Static provenance deliberately retained for recursive branches even when some roots were observed. RAM-execution bytes not attributed to ROM. Attempting stage4 via stage=$04 and normal NMI dispatcher vector $0000=$8321 (supported initialization state).

Cavern4 shortcut succeeded: [frame](evidence/round-01/cavern4-entry.png), exercised right+jump30f. Stage8 initialization attempted with same recipe; black frame after40f and30f, banks[12,13,14,15], PC$E9F8/$E9FB. Do not count stage8 visited; selector domain or initialization dependency unresolved. Broad discovery now in progress from contextual roots sampled across all banks, not just first1000. Initial checkpoint remains valid.

Broad code batch applied: 15223 code bytes reviewed (union with prior map retained), all four effective bank contexts. Uniform-run generic Data annotations made after exact boundary/neighbor review, not from raw export fallback. Selector7 successfully initialized distinct late cave, depth916, and left+jump20f exercised. Selector$81 successfully initialized BONUS room with goblets and movement20f; [frame](evidence/round-01/bonus-attempt.png). Stage8 remains rejected as a successful visit (black loading state). Ending transition contract needs redirect research, not arbitrary PC forcing. Final uncovered accepted fetch roots batch in progress before final verified checkpoint.


## Round 1 disassembly completed; ROM incomplete

ROM classification: 15.45% (20254 / 131088 bytes classified; 110834 bytes unknown).

Exact formula: 100 * 20254 / 131088 = 15.450689613084%. Unique nonoverlapping internal structural bytes only; no baseline/raw export gaps counted. Code 17821; Data 2433 (including16 header bytes); Unknown 110834. 420 regions, all classified regions have evidence text; Static provenance is conservative and does not assert natural reachability. Generic data uses exact maximal uniform-run boundaries after neighbor/conflicting-code inspection; see [review](evidence/round-01/uniform-data-review.json). Bank prefixes and hardware vectors classified separately. No CHR ROM.

| Physical 8KiB PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 3511 | 24 | 4657 |
| 1 | 2613 | 0 | 5579 |
| 2 | 1755 | 0 | 6437 |
| 3 | 878 | 293 | 7021 |
| 4 | 299 | 24 | 7869 |
| 5 | 132 | 104 | 7956 |
| 6 | 787 | 0 | 7405 |
| 7 | 0 | 214 | 7978 |
| 8 | 1780 | 24 | 6388 |
| 9 | 1258 | 217 | 6717 |
| 10 | 131 | 425 | 7636 |
| 11 | 782 | 580 | 6830 |
| 12 | 583 | 24 | 7585 |
| 13 | 469 | 0 | 7723 |
| 14 | 1091 | 0 | 7101 |
| 15 | 1752 | 488 | 5952 |

All remaining physical intervals are the exact complement of [internal state](state.json) and exported [current map](../maps/current.json); unknown gap emission remains lossless fallback.

Verification: map.validate passed; [pass-001-final report](pass-001-final-verification.json) confirms byte-identical ca65/ld65 rebuild. [Saved checkpoint map](../maps/pass-001-final.json), [source](../generated/pass-001-final/game.asm). Earlier [initial checkpoint](pass-001-initial-verification.json) preserved. Input SHA256 remains14603a1ec59f3ce277194056b7626a755c1c284d9358eb29903a98509331a4ba.

Execution is a separate metric: [summary](evidence/round-01/final-trace-summary.json) has8820 unique instruction storage identities,8836 contextual roots (includes RAM), aggregate_dropped0. Detail dropped7906002 with retained0 after capacity set0; aggregate coverage retained. Trace combines natural and artificial branches and restored frame clocks; it is not a single forward timeline. Actual ROM fetch roots were used with exact contexts, not RAM-origin attribution. Final875 previously unclassified fetched starts seeded bounded discovery; reviewed official instruction batch and added88 nonoverlapping groups. Discovery code lengths total differs from union gain because existing classifications were preserved.

Progression and outcomes: [scenarios](scenarios.json), [gameplay](gameplay.md), [leads](leads.json). Natural startup/title and selector1 normal play; initialized artificial selectors4 and7 with movement/jump; selector$81 bonus with goblets/movement. Selector8 black loader attempted and rejected as successful visit. Cave ordinal numbering/domain still uncertain. Ending/credits and special encounters deferred: missing actual completion/exit transition contract, not difficult manual play alone. Successful recipes and durable entry/bonus snapshots support follow-up. Ordinary gameplay repetition no longer needed for current startup batch; connected table/dispatch contracts need redirect investigation.

Lead outcomes: R01-PROGRESSION verified supported partial recipe; R01-RAM-TRAMPOLINE verified RAM switching mechanism, ROM-copy/source exact classification remains follow-up; R01-ENDING blocked on actual end transition; R01-DATA-CONSUMERS blocked on exact broader formats/extents. No preexisting ready leads were present. Stage8 unchanged retry not useful; investigate exit dispatch first.

Toolkit report: [toolkit-issues](toolkit-issues.md): no toolkit issues found. Initial request timeouts were bounded execution stops, not classified as defects; later requests used30s budget and completed. No toolkit changes. Disk29GiB free; scratch20KiB, evidence36MiB before final snapshot. No cited artifacts removed. Handoff [round-01-disassembly-handoff](round-01-disassembly-handoff.md). Next phase commentary, then redirect. This is an easy-gain phase handoff, not terminal exhaustion or full-ROM completion.

Final handoff checks: internal state equals current portable export; all420 annotations have evidence; ROM SHA256 unchanged. Final counts17821 Code+2433 Data=20254. Final disk29GiB free, scratch40KiB, evidence55MiB after snapshots/reviews. Server closed cleanly with exit0; resume via map.load and explicit snapshot import/replay.

## Round 1 commentary in progress

Current phase: commentary. Prepared frozen baseline with byte-identical rebuild; full listing inspection completed, source naming/comment application and review remain in progress. See [commentary progress](../commentary/progress.md) and durable functional notes in `analysis/commentary-round-01/edit.py`. Remaining scope is all 398 classified code intervals, 22 data intervals and 297 unknown boundary notes until edits/review are committed locally. Do not resume redirect from this checkpoint.

## Round 1 commentary completed; awaiting redirect

Current phase checkpoint: commentary complete; next redirect under coordinator control. All currently classified source has mechanical explanations, meaningful functional/control labels and consistent RAM/hardware/table symbols. Full inventory717 reviewed intervals /546 reviewed units; no current-source readability gaps. Unknown intervals remain unknown and carry explicit boundary/consumer notes. Classification unchanged20254/131088 (15.450689613084%), code17821 data2433 unknown110834.

Fresh byte-identical verification passed and reading-after.asm refreshed after the final source edit. [Commentary handoff](round-01-commentary-handoff.md), [verification](round-01-commentary-verification.json), [review](../commentary/review.json), [uncertainties](../commentary/uncertainties.md). Final editorial audit deliberately pending for terminal acceptance. No toolkit edits, additional disassembly/gameplay, publishing or deletion. ROM SHA256 unchanged;29GiB free and scratch40KiB retained.

## Redirect active (round 1)

Phase=redirect. Attempt `analysis/redirect/r01-20261204-structural/` has the exact unknown complement, primary decode and metadata/spawn records, static callee candidates, and resumable frontier. Map/source remain at pass-001-final; research is ongoing.

## Round 1 redirect complete — ready for independent disassembly

Research attempt `analysis/redirect/r01-20261204-structural/` complete. Accepted20254/131088 andUnknown110834 unchanged. ProposedCode23921 +Data86901; conditionalresidual12bytes in6fragments. Exactcomplement, eightleads/history, correctedstructuralreview and integrityreport persisted. Broadartificialprogression reachedfullTOBECONTINUED ending andreturnedto title/highscores. See `analysis/round-01-redirect-handoff.md`. No map/source/toolkit changes, archive or publication.


## Round 2 disassembly — in progress

phase=round2disassembly. Input verified checkpoint `maps/pass-001-final.json`; existing classifications preserved. Independent review frontier: bankcall/mapper/stack contracts and final contextual graph, corrected finite dispatch extents, metadata/spawn/player containers, corrected upload/data boundaries, generic fallback rationale and six residual fragments. No proposal accepted yet. Existing commentary/source and historical evidence preserved.

Round 2 independent review completed before annotation: fresh decoder matched 11,014 candidate instructions/23,921 bytes, direct contextual control closure passed; metadata/spawn/player unions, both row-table copies, audio/descriptor extents independently checked. Accepted structural contracts and generic fallback scopes are recorded in `analysis/disassembly/round-02/review.md`. Corrected additional sound-mapping claim [3257,3303) to [3257,3295), preserving existing Code [3295,3303). Pending annotation of reviewed batch; twelve residual bytes remain ambiguous.

Round2 incremental state saved/exported after reviewed Code batch: +23,921 Static Code bytes; classified44,175/131,088, Unknown86,913. Validation passed; Data batch next.

Round2 incremental state saved/exported after reviewed Code batch: +23,921 Static Code bytes; classified44,175/131,088, Unknown86,913. Validation passed; Data batch next.


## Round 2 disassembly — verified checkpoint, incomplete

phase=round2disassembly. ROM classification: 99.99% (131076 / 131088 bytes classified; 12 bytes unknown).

Unique Code41,742; Data89,334; Unknown12. Added23,921 Static Code +86,901 Static Data in575 regions; every existing classification/provenance preserved. Independent primary/contract review and corrected sound-mapping scope: `analysis/disassembly/round-02/review.md`; fresh decoder/control checks: `mechanical-review.json`; independently recomputed data extents: `data-review.json` in that directory. No observed/natural reachability inferred from static structure. Seven ready leads verified in one coherent batch; progression prior evidence reused, no unchanged gameplay replay.

Checkpoint `maps/pass-002-final.json`, generated `generated/pass-002-final`, report `analysis/pass-002-final-verification.json`: validation passed and byte_identical=true; ROM SHA256 14603a1ec59f3ce277194056b7626a755c1c284d9358eb29903a98509331a4ba; map SHA256 6fda4fa410d81497a9145f6ebf4357067070e25aa60640316393fa41e736354a. Internal state, current map and checkpoint are equal. ROM unchanged. Full exact counts and residuals: `analysis/disassembly/round-02/final-report.json`.

Header:16 Data bytes. Physical8KiB PRG banks (Code / Data / Unknown):

| Bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 7270 | 921 | 8191 | 1 |
| 1 | 6416 | 1770 | 8186 | 6 |
| 2 | 3919 | 4270 | 8189 | 3 |
| 3 | 1843 | 6349 | 8192 | 0 |
| 4 | 2333 | 5859 | 8192 | 0 |
| 5 | 206 | 7986 | 8192 | 0 |
| 6 | 1308 | 6884 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 6198 | 1994 | 8192 | 0 |
| 9 | 3095 | 5096 | 8191 | 1 |
| 10 | 131 | 8061 | 8192 | 0 |
| 11 | 2074 | 6118 | 8192 | 0 |
| 12 | 627 | 7565 | 8192 | 0 |
| 13 | 717 | 7474 | 8191 | 1 |
| 14 | 1833 | 6359 | 8192 | 0 |
| 15 | 3772 | 4420 | 8192 | 0 |

Residual physical half-open ranges: [5729,5730), [12737,12740), [13158,13161), [17069,17072), [74366,74367), [114130,114131). Code/data role remains ambiguous; no dead/unused inference. Current-source commentary must be regenerated/reviewed after preserving entire existing commentary; then redirect reviews the compact residual frontier. This is not terminal exhaustion. Existing documented uploaded-code view limitation remains in `analysis/toolkit-issues.md`; no new toolkit issues found, toolkit unchanged. A rejected Data execution-view request was corrected to no views (request/schema error, no mutation or toolkit defect). No archive/delete/publish/cleanup. See `analysis/round-02-disassembly-handoff.md`.

## Round 2 commentary in progress

Phase: round2commentary. Pass001 preserved in `analysis/round-02/commentary-pass001-preserved`. Fresh pass002 baseline prepared and 420 unchanged classified physical regions carried with prior explanations/review. Carry batch rebuilt byte-identical (`commentary/verification.json`). Remaining: all 305 newly classified Code regions, 270 newly classified Data regions, six Unknown notes, affected old dependencies and source-location refresh. Exact durable frontier: `analysis/round-02/commentary-frontier.json`; carry ledger: `analysis/commentary-round-02/carried-regions.json`. Final editorial audit remains pending.

### Round 2 commentary incremental checkpoint

Source batches verified byte-identical and reading copy refreshed; 420 carried classified regions, seven new Code and nineteen new Data regions, six Unknown notes reviewed. Remaining 298 Code +251 Data exact ranges in `analysis/round-02/commentary-frontier.json`, plus affected stale dependency prose. Commentary remains in progress; resume same phase before redirect handoff.

## Continued source batches

Reviewed the newly classified bank-zero title/message transitions, frame-selector continuations, effect contacts and map-cell mutation, action/primary/secondary/actor responses, inventory action dispatch and movement/damage continuations through physical 8062. Added functional routine and shared-tail symbols; corrected carried title-parser aliases outside bank one and affected old unknown-boundary prose. Source batches rebuilt byte-identical; remaining exact pending regions remain authoritative in analysis/round-02/commentary-frontier.json. Work continues in commentary; no successful phase handoff.

## Current continuation frontier

All 292 Data regions now carry reviewed source explanations; six Unknown fragments remain unchanged and explained. Source now includes193 additional descriptive internal control labels and explicit CPU-space aliases distinct from physical stored-data labels. Reviewed code covers further inventory/animation movement commands and jump/slope/terrain continuations through physical13158. Shared RAM $016F/$0170 has scoped HUD-comparison versus scripted-motion target aliases after inspecting both consumers. Current pending classified inventory:196 Code regions; exact ranges in analysis/round-02/commentary-frontier.json. Affected old dependency prose and symbol/control-label finishing remain pending across that code scope. Last coherent code batch verified byte-identical; subsequent correction changed prose only. Continue same phase, no redirect handoff.

## Bank-zero and title/editor coverage

All bank-zero classified Code now has reviewed source explanations, including the large mirrored terrain/pose obstacle block, classifier/pickup/map-patch handlers, camera row/column construction and PPU uploads, fades, five-digit decimal carry chain, cave interludes and ending command flow. Affected bank-zero stale unknown-boundary comments were corrected; existing useful mechanics were retained. Corrected the former counter place aliases: RAM $0140..$0144 is one five-digit chain. Completion callback $FD1F composes two upward player-position helpers; the earlier structural prose calling it a camera callback is terminology only and does not change classification.

Bank-one interface, timed-pattern, title presentation, name-editor and high-score insertion routines now have functional explanations and scoped symbols for reused parser/editor/map RAM. Current pending inventory:137 Code regions in banks one through three. All Data and Unknown scaffold entries remain reviewed. Exact frontier is analysis/round-02/commentary-frontier.json. Continue this same phase; final readability and audit gates are not declared complete.

Round2 commentary ongoing: all bank-zero/one Code plus ordinary/secondary actor state batches reviewed;86 Code regions remain in banks2/3. All Data/Unknown reviewed. Latest source verifies byte-identical; exact ranges in analysis/round-02/commentary-frontier.json.

## Banks zero through two readability checkpoint

All classified Code in banks zero, one and two is now reviewed;34 Code regions remain in bank three. New bank-two source covers primary-kind phase machines, target tracking and inclusive bounds, HUD/metatile PPU work, tile actions, inventory projectiles/two-slot effects, camera-region queue records and replay initializers. Preserved exact capacity/flag distinctions, including action slot two relying on caller capacity and replay initializer B retaining its frame countdown.

Concrete consumer-based corrections: quadrant lookup bytes are terrain/action type codes; metatile graphic records are4x4 nametable glyph layouts, distinct from2bpp CHR pixels. Camera effect record families have stride four with three consumed values; the fourth byte remains unresolved. Renamed the tile-mutation saved pointer to PPU address fields, and added missing action/two-slot high-coordinate symbols and descriptor field constants. Meaningful physical handler-table labels remain separate from CPU aliases. These are commentary/meaning corrections only; classification/checkpoints remain unchanged. Fresh byte-identical verification passed; exact unfinished ranges remain in analysis/round-02/commentary-frontier.json. Continue bank-three code, then finish affected stale prose and coherent source checks before handoff.

## Full inventory reviewed; coherence finishing remains

All1001 scaffold entries now reviewed:703 Code,292 Data and six Unknown fragments. Classified-source region backlog is empty. The34 final bank-three Code regions have meaningful source explanations for sprite preparation/clipping, ending stage/text/OAM mechanics, event masks, inventory/HUD construction and special-cave initialization. Source batches verify byte-identical. Newly inspected special-cave low-nibble selection identifies the final64-byte block as16 structured sprite records; its source name/format explanation now replaces the earlier generic fallback without changing Data classification.

Remaining before handoff: carried bank-two/three stale unknown-continuation prose, ending/special-cave/interface symbol coherence, source/unit metadata checks, fresh final verify/read and compact handoff. Exact coherence checklist is in analysis/round-02/commentary-frontier.json. This is still commentary in progress; no completed handoff or editorial audit yet.

## Round 2 current-source readability completed

All classified source at pass002 is readable: 703 Code regions (41,742 bytes), 292 Data regions (89,334 bytes including header), and six explained Unknown fragments (12 bytes). All 1001 scaffold entries and 1,650 compact routine/structure units are reviewed. Preserved 420 unchanged classified regions and valid prior review, then completed all 305 new Code and 270 new Data regions plus affected old dependencies. No readability gaps remain.

Source uses meaningful routine/control/table/CPU-RAM/field symbols, scoped aliases for reused actor/editor/ending storage, and light mechanical explanations with explicit unknown meanings. Code/data ownership and effective bank context are preserved. Newly resolved source meanings include the 16-record special-cave sprite family, 4x4 metatile glyph layouts versus quadrant terrain types and CHR pixels, four-byte camera effect stride with three consumed fields, five-digit counter places and caller-owned loop/capacity contracts. Remaining meanings and original edge mechanics are documented in commentary/uncertainties.md.

Fresh final verification passed byte-identical; reading-after.asm refreshed. Source/review coherence checks report no errors and full reviewed Code coverage. Frozen baseline/current map/internal state/checkpoint all remain SHA256 6fda4fa410d81497a9145f6ebf4357067070e25aa60640316393fa41e736354a; input ROM identity is unchanged. Terminal editorial_audit stays pending and was not invoked. No toolkit/classification/archive/delete/publish change.

Completed handoff: analysis/round-02-commentary-handoff.md. Exact counts/hashes/provenance: analysis/commentary-round-02/final-report.json. Commentary frontier is complete with no pending source ranges; the six unchanged structural Unknown fragments remain for coordinator-owned redirect.


## Round 2 redirect in progress

phase=round2redirect; attempt `r02-20261204-source-reassessment`; input checkpoint `maps/pass-002-final.json` SHA256 `6fda4fa410d81497a9145f6ebf4357067070e25aa60640316393fa41e736354a`. Current source and decisive residual primary/rejection artifacts retrieved. Frontier: inspect repeated terrain-result family and symmetric terminal/jump fragments against new source; no map/source changes or replay.


## Round 2 redirect research completed; incomplete proposal

phase=round2redirect; attempt r02-20261204-source-reassessment. Exact complement refreshed: six fragments/twelve bytes. No ready leads; blocked R02-RESIDUAL-TERMINALS records current source/family/symmetry reassessment and scoped rejection review. Zero classification/source changes. Coordinator inspection required before accepting terminal incompleteness; see analysis/round-02-redirect-handoff.md. Editorial audit remains separate and pending.


## Round2 redirect coordinator correction: ready3-byte proposal

Same attempt resumed. Original-layout requirement corrected; independently combined terrain result-domain/accepted helper-family/B2 parallel evidence supports ready R02-RETURN-TWO-FAMILY physical[17069,17072). Proposed3 accepted0; current Unknown12, conditional residual9. Old terminal proposal preserved; authoritative addendum and revised handoff saved. No map/source/runtime changes. Next independent disassembly.


## Round 3 disassembly in progress

phase=round3disassembly; input maps/pass-002-final.json, classified131076/131088 unknown12. Narrow independent primary review of R02-RETURN-TWO-FAMILY physical[17069,17072); authoritative frontier analysis/disassembly/round-03/phase.json. Existing commentary frozen in place, hashes saved; no unchanged gameplay replay.


## Round 3 disassembly — verified checkpoint, incomplete

phase=round3disassembly. ROM classification: 99.99% (131079 / 131088 bytes classified; 9 bytes unknown).

Added exactly3 Static Code bytes, R02-RETURN-TWO-FAMILY verified. Unique Code41,745; Data89,334. All old regions/provenance and the entire commentary directory are unchanged. Independent review and ROM/decoder checks: analysis/disassembly/round-03/review.md, primary-checks.json, request-journal.jsonl. Ordinary stack contract and independently combined helper-family/handler/result-domain/parallel-classifier evidence support role; no actual or natural execution claim. No unchanged gameplay replay.

Fresh checkpoint maps/pass-003-final.json SHA256 c6dcce3ff5d7167d60c5d1d52ac626e7e1ab93cdef456326efd940e4b45bc9df; state/current/checkpoint equal. Validation and byte-identical rebuild passed, analysis/pass-003-final-verification.json. Input ROM unchanged. Header16 Data bytes. Per physical8KiB PRG bank:

| Bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 7270 | 921 | 8191 | 1 |
| 1 | 6416 | 1770 | 8186 | 6 |
| 2 | 3922 | 4270 | 8192 | 0 |
| 3 | 1843 | 6349 | 8192 | 0 |
| 4 | 2333 | 5859 | 8192 | 0 |
| 5 | 206 | 7986 | 8192 | 0 |
| 6 | 1308 | 6884 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 6198 | 1994 | 8192 | 0 |
| 9 | 3095 | 5096 | 8191 | 1 |
| 10 | 131 | 8061 | 8192 | 0 |
| 11 | 2074 | 6118 | 8192 | 0 |
| 12 | 627 | 7565 | 8192 | 0 |
| 13 | 717 | 7474 | 8191 | 1 |
| 14 | 1833 | 6359 | 8192 | 0 |
| 15 | 3772 | 4420 | 8192 | 0 |

Residuals [[5729, 5730], [12737, 12740], [13158, 13161], [74366, 74367], [114130, 114131]]. Code/data remains ambiguous; prior sound scoped rejections reused. No new promising connected continuation identified. Current-source commentary for the3byte addition and affected unknown prose is next; existing pass002 readability preserved, editorial audit pending. Existing uploaded-view limitation: analysis/toolkit-issues.md; no new toolkit issues found, toolkit unchanged. No archive/delete/cleanup/publish. Compact handoff analysis/round-03-disassembly-handoff.md.

## Round 3 redirect: residual reasoning review

Attempt `analysis/redirect/r03-20261204-residual-review` completed with terminal-incomplete proposal at pass003 checkpoint c6dcce3ff5d7167d60c5d1d52ac626e7e1ab93cdef456326efd940e4b45bc9df. Exact complement remains9bytes/5fragments. Retrieved decisive source and corrected family evidence; localized unchanged residual review reused without original-layout/live-caller prerequisites. No useful new discriminating method, ready lead, runtime retry or structural proposal. Frontier: coordinator personal rejection-review inspection; no interrupted productive investigation. Verification/ledger/review/avenues persisted in attempt directory; compact handoff `analysis/round-03-redirect-handoff.md`. Final editorial audit stays separate.


## Coordinator terminal handoff — justified incomplete

Workflow terminal: justified terminal incomplete, after three separate sequential disassembly/commentary/redirect rounds and the required primary-artifact rejection review. Orchestration is complete; ROM classification is NOT complete. No external blocker or interrupted productive research is reported as terminal success.

ROM classification: 99.99% (131079 / 131088 bytes classified; 9 bytes unknown).

Final checkpoint maps/pass-003-final.json (c6dcce3ff5d7167d60c5d1d52ac626e7e1ab93cdef456326efd940e4b45bc9df), Code41745/Data89334. Exact residuals and scoped insufficiency are in coordinator-rejection-review.md and redirect/r03-20261204-residual-review/. The coordinator personally inspected all decisive source neighborhoods and corrected an earlier overstrong original-layout prerequisite, resulting in accepted R02-RETURN-TWO-FAMILY. Final redirect produced no ready lead; five residual fragments retain ownership uncertainty. No unchanged replay/automatic retry is required on the same sound reviewed premises.

Round3 commentary complete:1001 reviewed entries/1651 reviewed units, no current readability backlog, five explained Unknown intervals. Entire previous commentary versions preserved. Final editorial acceptance recorded in commentary/editorial-audit.md. Corrected review-metadata source-root path convention (2652references); pre-normalization JSON preserved. Fresh commentary audit passed byte-identical with editorial_audit=true; reading copy refreshed. Configured-binary store and map validation passed. Final artifact/identity/count/selection verification: analysis/final-verification.json.

Before terminal handoff inspected scripts/archive.py selection contract. archive-options.json selects26 additional final/history Markdown documents and explicitly omits6 disposable duplicate instruction sheets. All42 scanned Markdown paths accounted for; no unrecognized document remains. Final conclusions/handoffs/reasoning/history retained. No archive execution, cleanup, publication, workspace deletion or toolkit changes performed. Input hash unchanged. Disk28GiB free; shared scratch40KiB. One documented nonblocking missing feature NES-UPLOAD-001; no confirmed/suspected bugs. Resumption requires a new independent structural constraint or justified method for the exact residual, using current checkpoint/evidence rather than reinitialization. See analysis/final-handoff.md.


## User-directed manual fallback disassembly — verified

Completed only the user-authorized fallback disassembly phase. Before mutation, independently recomputed the entire physical complement from internal state: offsets/lengths (5729,1), (12737,3), (13158,3), (74366,1), (114130,1), total9. The at-most10-byte guard passed; no broadened ranges or residual research occurred.

Authorization: coordinator relayed the explicit user batch exception to classify only this complement as generic Data of unknown meaning with Manual provenance, overriding structural-proof requirements for those bytes alone. This is a user-directed policy fallback, not newly observed or statically proven Data. Prior terminal/jump-shaped ambiguity and sound rejections remain applicable and retained in analysis/coordinator-rejection-review.md and analysis/redirect/r03-20261204-residual-review/unknown-ledger.json. No unused/dead, natural-entry or execution claim follows. Confidence1 records certainty of the requested manual designation, not certainty of structural ownership.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown), including9 user-directed Manual fallback bytes. Evidence-backed classification remains99.99% (131079 / 131088), separate from the9 manual bytes. Code41745; Data89343 (89334 previously proven plus9 Manual); header16 Data bytes.

Configured binary supported api.describe/map.load/map.annotate/map.validate/map.save/map.export used. All prior regions/provenance verified unchanged; exactly five new Manual Data regions cover exactly9 bytes. Internal state/current export/fresh checkpoint have identical SHA25648d8e393838d4c88edfcfd750c444e9592de74dbea865129256be51f6ee65e34. Fresh checkpoint maps/pass-004-manual-fallback.json and generated/pass-004-manual-fallback verify byte-identical, analysis/pass-004-manual-fallback-verification.json. Input ROM hash unchanged14603a1ec59f3ce277194056b7626a755c1c284d9358eb29903a98509331a4ba.

Retained evidence: analysis/disassembly/manual-fallback-004/preflight.json, state-before.json, api-describe.json, request-journal.jsonl, change-verification.json and final-counts.json (exact per-bank counts/hashes). All16 banks have0 unknown; bank0 Data922, bank1 Data1776, bank9 Data5097, bank13 Data7475; other bank counts unchanged.

No commentary phase performed. Current commentary still describes prior Unknown fragments and requires the separately assigned update before final editorial acceptance. Existing final-handoff.md/final-verification.json/coordinator-acceptance.md and prior checkpoints remain untouched historical records. No toolkit edit, deletion, cleanup, archive or publication. Toolkit report analysis/toolkit-issues.md retains NES-UPLOAD-001; no new toolkit issues found. Disk29GiB free; scratch40KiB inspected.


## Pass004 manual fallback commentary and final editorial review

All current-source readability is complete:1001 reviewed entries (704 Code,297 Data) and1651 reviewed units; no gaps. Reused all valid prior review and preserved entire prior commentary plus final artifacts under analysis/round-04 before fresh baseline preparation. Updated only ten source-comment lines at the five user-directed Manual generic Data boundaries; retained exact assembly, assets, prior ambiguity and historical rejection evidence. Meaning remains unknown; the designation does not prove structural Data ownership.

Code41745/Data89343/Unknown0, including nine Manual fallback bytes; evidence-backed total131079/131088 stays separate. Current map, state, pass004 checkpoint and frozen commentary baseline/state all hash48d8e393838d4c88edfcfd750c444e9592de74dbea865129256be51f6ee65e34. Full inventory partition and all source references checked. Human editorial review completed; supported strict commentary audit passed fresh byte-identical rebuild with1001 entries/1651 units/editorial_audit=true. Reading copy refreshed. game.asm SHA256d1398f31d321cf34d1bd0daf539c6301c31505f90ddb105c2bafa67171db91d0; symbols.inc unchanged75aaba6d6a1bb3d51f510c05898587a7a04a1f60dff3f5c0e0db3a5b8d6d74b6. Input hash unchanged.

Evidence:analysis/commentary-round-04/inventory-coherence.json, final-report.json and commentary/audit.json; human findings commentary/editorial-audit.md. No classification/toolkit/archive/delete/publish change. Existing NES-UPLOAD-001 remains documented; no new toolkit issues found. Coordinator owns archive-options and final acceptance.


## Final coordinator acceptance — explicit batch exception

Separate sequential fallback disassembly and full current-source commentary completed. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). Evidence-backed131079 plus user-authorized Manual Data9; meaning and structural ownership remain unresolved for the exact five ranges recorded in manual-fallback-disassembly-handoff.md. Prior terminal conclusions are preserved under round-04. Fresh checkpoint/pass004 and strict editorial audit pass byte-identical;1001 entries/1651 units reviewed, no readability gaps. Coordinator independently checked complement, unchanged prior regions, source boundary explanations, current hashes and configured-binary validations. Final acceptance and retention inventory: coordinator-acceptance.md, final-verification.json, archive-options.json. No redirect reopening, toolkit edit, archive, deletion, cleanup or publication.
