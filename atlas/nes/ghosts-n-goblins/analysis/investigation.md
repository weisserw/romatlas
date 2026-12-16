# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round001 in progress

Verified raw baseline; vector graph and observed title roots support 2688 code bytes. Generic data run inspection supports 16755 bytes plus header/vectors22; exact evidence in round-001/uniform-inspection.json. No claims about original table meaning or reachability for generic runs.

Gameplay: Ghosts 'n Goblins title. RAM A7=15 activates selector after two Start confirmations (player-ready then STAGE screen). Initial generic button/pressed calls were ineffective (NES-001); subsequent buttons arrays work. STAGE1A/1B text screens are selectors, not active stages; explicit corrective observation prevents false visited claim. Active Stage1A confirmation and later AC choices are in progress. Durable recipes: scenarios.json; selected snapshots retained locally.


## Round 001 disassembly complete; ROM incomplete

ROM classification: 18.92% (24796 / 131088 bytes classified; 106292 bytes unknown).

Classified code 8019 bytes; data16777 bytes (including header16). 521 internal regions; annotations preserve evidence/provenance and explicit code execution views. Static versus Observed code are counted independently of execution coverage. A raw baseline export is not included in classification. Exact complement: [unknown ranges](round-001/unknown-ranges.json); [counts](round-001/classification-counts.json).

| 8 KiB bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 8192 |
| 1 | 0 | 2992 | 2992 | 5200 |
| 2 | 0 | 4118 | 4118 | 4074 |
| 3 | 0 | 1920 | 1920 | 6272 |
| 4 | 355 | 3883 | 4238 | 3954 |
| 5 | 0 | 1823 | 1823 | 6369 |
| 6 | 923 | 128 | 1051 | 7141 |
| 7 | 0 | 1112 | 1112 | 7080 |
| 8 | 546 | 0 | 546 | 7646 |
| 9 | 243 | 0 | 243 | 7949 |
| 10 | 0 | 203 | 203 | 7989 |
| 11 | 0 | 544 | 544 | 7648 |
| 12 | 0 | 0 | 0 | 8192 |
| 13 | 0 | 0 | 0 | 8192 |
| 14 | 3340 | 32 | 3372 | 4820 |
| 15 | 2612 | 6 | 2618 | 5574 |

Header outside the banks:16 classified data bytes. Structural classification complete only for these accepted slices; remaining ambiguity includes large mixed code/data banks. No whole-game/source-readability completion claim.

Verification: map.validate success, map.save analysis/state.json, map.export maps/current.json; `python3 run.py checkpoint pass-001` succeeds byte-identically. Frozen map maps/pass-001.json; generated/pass-001; [verification](pass-001-verification.json). Map SHA256 a2ed4674b7f73b6cc3be75f49928de7eef6b0ae800789b69323160a465091b4a. ROM SHA256 still fbd02d2c92b623e23b08cd56c4a1960cbe2d3a24314a7a086a9e5688e1decd08.

Gameplay: ordinary unpatched title; RAM-assisted representative graveyard, stone-platform, blue-cavern, stage5/6 ladder environments and final throne-room boss. Recipes, presses/releases, snapshots and milestone caveats in scenarios.json. Stage11 mechanics interrupted before durable result; stage12 loading40 plus active up/B15 captured in fresh session. BF-only ending shortcut failed; ending/credits unvisited. Later/boss visits do not establish natural reachability. No unsupported register-entry patches used.

Execution coverage is separate: old session stage-sweep-summary.json reports3328 unique physical instruction starts,5781 contextual roots, aggregate_dropped0. Detail capacity0 intentionally drops event detail; bounded aggregates remain. Fresh session reload-summary.json is separate, not summed as unique whole-run coverage. Maps preserve already classified evidence across restart. Supplemental bridge response interruption has unknown cause; not asserted as toolkit failure.

Phase stopping: startup, selector/loading and representative gameplay provided accepted easy gains. Remaining dispatch pointers, early-bank non-code boundaries/consumers and final completion contract need focused redirect investigation (leads.json). This is an easy-gain handoff, not terminal exhaustion or a rejection audit. No ready input leads existed at pass start. R1-STAGE-MENU verified; R1-ENDING BF-only test negative and remaining contract blocked; R1-DISPATCH and R1-DATA-CONSUMERS pending with concrete methods.

Toolkit: one confirmed parameter-validation/documentation mismatch NES-001, no suspected bugs or missing-feature entries; workaround complete buttons array, no blocker. [toolkit-issues.md](toolkit-issues.md). No toolkit edits, ROM edits, publication, archive, cleanup or deletion of durable artifacts.

Final accounting clarification:8019 code bytes Static, Observed0; execution summaries separate and overlapping. All72 uniform data claims remain generic, no inferred original generator or consumer extent. Round001 handoff in handoffs/round-001-disassembly.md; not terminal exhaustion.

## Round001 redirect / round-001-a
Combined bank-aware consumer/root/stack investigation ready for independent disassembly. See redirect/round-001-a/result.md, proposals.json and handoffs/round-001-redirect.md.57214 proposed new bytes, accepted0. All14 correct-bank event lists,57-slot dispatch tables, connected actors/formations/weapons/boss gate, bounded graphics containers and secondary arrays investigated. Artificial happy ending confirmed after revised0717-gate patch; old failures retained. Helper-summary corrections preserved explicitly. No terminal claim; residual mapper/header/request-writer contracts remain unresolved. Maps/source/ROM unchanged.

Round001-a expanded closure: coordinator correction reopened sound/map contexts and led through task roots, constructor children, conditional bank effects and consumer-backed tables. Final proposal106291 newbytes, accepted0; one physicalbyte008380 remains ambiguous with localized primary review. D01D no-return assumption was corrected from caller/RTS evidence; fixed task views now leave lowerbanks unresolved where appropriate. Full details/result and final compact handoff are durable. No terminal claim; return supported batch to independent disassembly and then full commentary.

## Round 002 disassembly complete; ROM incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Unrounded 99.99923715366776%; rounded 100.00% does not establish completion. Total Code 26,891 and Data 104,196 (including the 16-byte header), in 896 regions. Independently accepted 106,291 new bytes: 18,872 Code + 87,419 Data, all Static. All 521 pass-001 regions and their evidence remain unchanged. See [counts](round-002/classification-counts.json), [exact complement](round-002/unknown-ranges.json), [independent review](round-002/review.md), [fresh checks](round-002/independent-review.json) and [exact accepted annotations](round-002/annotation-plan.json).

| Physical 8 KiB bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 950 | 7242 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 1123 | 7068 | 8191 | 1 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 1206 | 6986 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 1177 | 7015 | 8192 | 0 |
| 9 | 7728 | 464 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 7205 | 987 | 8192 | 0 |
| 15 | 7502 | 690 | 8192 | 0 |

Header outside banks: 16 Data bytes. Fresh decoding checked 12,934 distinct graph views; 11,724 starts include separately decoded additional spans and existing instructions. These consistency checks supplement the independent root/stack/bank/consumer review; candidate decoding alone does not establish Code. New fixed-bank views use [null,null,14,15]; lower code has explicit paired effective banks and CPU aliases. No new Observed classification or natural-selection claim.

One correction: additional_code EA73..EB2F overran the attribute-helper RTS by one byte. Reject Code for physical1EB3F=$01, and accept generic table-prefix Data bounded by RTS1EB3E and known Data1EB40; its original field is unresolved. The final graph already excludes it. Other weak generic slices were reviewed against actual neighboring boundaries and patterns. Historical proposals remain unchanged.

R1-DISPATCH and R1-DATA-CONSUMERS are verified for the supported connected batch. R1-ENDING saved artificial happy-ending observation was reused; representative later stages, final boss and ending recipes remain in scenarios.json. No unchanged startup replay or new runtime was necessary. Natural ending and separate credits remain unproved. R1-STAGE-MENU history preserved.

Exact remaining unknown: physical008380 (33664), length1, value60, CPU8370, banks[4,5,14,15]. Isolated RTS versus palette-pool boundary remains unresolved. Inactive-pointer counterexample and lack of an independent entry/body contract establish neither role; forced PC or inactive section would only demonstrate mechanics. [Residual review](redirect/round-001-a/residual-08380-review.md) remains valid. An additional structural constraint is needed; no concrete productive runtime frontier is known. This is single-pass stopping, not terminal whole-workflow or editorial completion.

Verification: map.validate succeeded, state saved to analysis/state.json, and portable map exported to maps/current.json. Fresh `python3 run.py checkpoint pass-002` validates, generates and rebuilds byte-identically: [report](pass-002-verification.json), maps/pass-002.json and generated/pass-002. Map/state SHA256 `c201acecbfa34233f163e245301b4c6b9c53b7d9fbf027bf9f1c6c5cdc69423e`. ROM SHA256 remains `fbd02d2c92b623e23b08cd56c4a1960cbe2d3a24314a7a086a9e5688e1decd08`. Maintained commentary/source/game.asm remains `d61314997dd1cbd6691e045fe3859e7c9c6956c3113c993d78ae9129c54b5feb`; newly generated source is separate.

Phase/frontier: this disassembly pass is fulfilled. Full current-source commentary is required next, including event80 return wording, 240-byte screen stride and the1EB3F correction. Previous source commentary covers pass-001 only; final editorial audit remains pending. Existing confirmed NES-001 buttons-array workaround only, no new toolkit issue or blocker ([report](toolkit-issues.md)). No toolkit edits, ROM edits, archive, cleanup/deletion, publication or commit. Free22GiB; scratch448KiB. [Compact handoff](handoffs/round-002-disassembly.md).

## Round002 redirect completed — incomplete; coordinator terminal review pending

Attempt [round-002-a](redirect/round-002-a/result.md) proposes0/accepts0 bytes; exact immutable-map complement independently reconstructed131087classified/1unknown (physical008380=$60, CPU8370 banks4/5/14/15). [Primary-backed compact rejection review](redirect/round-002-a/rejection-review.md) reuses sound localized reasoning and considers competing Code/Data interpretations, without reachability prerequisites or unchanged mechanics replays. Coordinator must independently inspect; ROM remains incomplete and final editorial acceptance pending.

New productive continuation completed: initialized ending's actual eight-mask inputs advanced0..8; supported timer-only shortcut then reaches visible extra credits.619 fetched physical starts, aggregate_dropped0, all already classified; artificial route only. [Credits summary](redirect/round-002-a/credits-summary.json); scenarios and R1-ENDING history updated, prior timing failures retained. Source opportunity scan and editorial stale-note referrals in result/handoff. No remaining supported actionable structural avenue after current evidence review.

ROM/map/state/source hashes unchanged in verification-hashes.json; existing byte-identical checks remain valid. No toolkit/source/map edits, archive/deletion/publication/commit. Existing NES-001 workaround only, no new issue/blocker. Free22GiB/scratch2.1MiB. [Compact handoff](handoffs/round-002-redirect.md).

## User-directed residual fallback — disassembly complete, commentary next

Explicit user authorization permits remaining complement of at most ten bytes to become generic Data with unknown meaning. Independently reconstructed complement was exactly physical008380 (33664), length1, value60, CPU8370 banks[4,5,14,15]; threshold satisfied. Added only region897 Data/Manual using supported NES map.annotate. All896 previous regions preserved exactly. This is a user-directed fallback, not newly proven code-versus-data role: empty RTS versus palette-adjacent byte remains ambiguous; valid palette extent stops before it, inactive pointers do not prove extension, and following FF uniformity does not classify this prefix. Prior sound rejection reasoning is retained unchanged.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Totals26891Code/104197Data include one Manual fallback byte; prior evidence-backed total131087 remains explicitly distinguished. Every PRG bank8192classified/0unknown; bank4 now1123Code/7069Data. Header16Data. Exact counts/hashes and prior complement in [fallback artifacts](user-fallback-disassembly/classification-counts.json). Current state/current portable map/frozen checkpoint SHA2568de3c0b7712e971dcfb5d472cb57e0b029f6f69abbd1a79c7b33a58f3cbe2201. Output checkpoint **pass-004-user-fallback** validates and rebuilds byte-identically ([verification](pass-004-user-fallback-verification.json)). Historical pass003 was inadvertently created before successful annotation and retains old map; not current output. Rejected API schema attempts caused no persisted edits; actual NES Entry schema inspected read-only.

Input checkpoint pass002; output pass004; no research leads consumed/produced. User-directed scope supersedes ordinary evidence gate only for this residual. No gameplay replay, commentary work or redirect was performed. Current commentary source hash remainscbcd29c52966e088dceeb91430d421735575c8ee1c3f72b8e0110be92da189b7; next separate commentary phase must reconcile one new Data region/map identity, reusing valid review. Retained final conclusions: [compact handoff](user-fallback-disassembly/handoff.md), with prior ambiguity/authorization and links. ExistingNES-001 only, no new confirmed toolkit findings ([report](toolkit-issues.md)). ROM unchanged; no toolkit edits/archive/deletion/publication/commit. Free22GiB.
