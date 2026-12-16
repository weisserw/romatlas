# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 initial disassembly — active
- Reset vectors verified: physical0x1FFFA–0x1FFFF? Correction: physical file0x2000A–0x2000F (131082–131087), NMI$F08B/resetIRQ$FFF3. Initial graph plus actual accepted fetch contexts established startup/menu/sound code. Conservative decoder stops at mapper-affecting calls and inline dispatcher; no automatic follow-through of inline selector words.
- Inline dispatcher physical0x1C078–0x1C07D neighborhood (see input-decode): pops JSR return address, reads selected little-endian target via ($00),Y, jumps indirect. Inline words are data, targets remain hypotheses until independently supported. Discovery cannot by itself close all handlers; redirect should inspect exact callsite selectors/table extents.
- Freedom Force selection needs Zapper; manual and observed menu agree. Bounded supported artificial bypass verified at physical0x1E623/CPU$E613 with DE=$64. Preserves ordinary game initialization. Initial mid-instruction register edit rejected. Isolated retry evidence supersedes ambiguous overlapping client experiments; no classification relies on ambiguous transport results.
- Intro visible at frame805; 600-frame idle wait is slow and bounded to300000ms. Concrete improved continuation: physical0x1E674/CPU$E664 begins ordinary stage load after intro call; stage fields $0510/$0520=1..5 initialized by original menu. Test this narrow continuation if wait does not reach shooting. Avoid arbitrary RAM scanning.
- Static evidence candidate: CHR section [131088,262160) hardware pattern data, exact inspected header allocation. Header and vectors data; uniform PRG runs>=64 exact physical change/bank boundaries inspected for conflict with code, generic data only (fill meaning unproven). Final annotation pending runtime closure.
- C2=$3C external stage-finish candidate remains unverified, independent role/bounds to inspect before using. Later/bonus/ending milestones remain open for bounded artificial exploration, not grounds to claim natural gameplay.

## Round 1 final accepted batch

ROM classification: 54.85% (143797 / 262160 bytes classified; 118363 bytes unknown).

| PRG 8KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 557 | 611 | 7024 |
| 1 | 0 | 2000 | 6192 |
| 2 | 0 | 0 | 8192 |
| 3 | 1537 | 0 | 6655 |
| 4 | 0 | 144 | 8048 |
| 5 | 0 | 0 | 8192 |
| 6 | 0 | 144 | 8048 |
| 7 | 1411 | 0 | 6781 |
| 8 | 0 | 503 | 7689 |
| 9 | 0 | 0 | 8192 |
| 10 | 755 | 0 | 7437 |
| 11 | 0 | 0 | 8192 |
| 12 | 1351 | 0 | 6841 |
| 13 | 627 | 0 | 7565 |
| 14 | 1540 | 204 | 6448 |
| 15 | 1255 | 70 | 6867 |

Header:16 data. CHR banks0–15: each8192 image bytes,0 unknown.

Baseline and pass-001 byte-identical. Generic data:29 uniform PRG runs,3670bytes, exact change/bank boundaries and no code conflicts; no fill-purpose assertion. Header16/vectors6/CHR131072 independently supported.9033 code bytes accepted from observed fetch extent or conservative static flow; all370 regions annotated.

Ready handoff: disassembly-handoff-01.md. L01/L02 verified; L03 dispatcher selectors/extents and L04 copied legacy code need redirect. L05 C2=$3C immediate transition rejected only in stage1 tested state: finalC2=$80, stage1unchanged. L06 stage5-clear branch wait unresolved after90frames, not evidence ending unavailable. Saved ending-followthrough snapshot is useful next frontier. Correct inline helper physical interval0x1C068–0x1C07D; corrected decoder view file inline-dispatch-corrected.json. Prior approximate helper offset and early +16 CPU-address decodes superseded. Strong code counterexample0x4360 prevents blanket patterned-bank data, but independently clear uniform slices remain accepted. No fixed-region byte quota or terminal exhaustion claim.

## Redirect round01 — combined ready proposal, no classification edits

Attempt [r01-static-contracts](redirect/r01-static-contracts/review-recipes.md) investigated both intro dispatcher copies, all44 actor targets and connected helpers/data, historical routines versus independent patterned scene data, stage-clear prerequisites, bonus/ending and associated assets, audio stack/modulation and three scene-bank common interfaces. Corrected old8200/C200 legacy-code premise with primary byte comparison;437D remains a genuine distinct old-code counterexample scoped tobank2. Corrected one mistakenB67D root (actual fixedC67D), preserved rejection, excluded from consolidated proposals.

[Proposal summary](redirect/r01-static-contracts/proposal-summary.json):12022 unknown code candidates+36160 unknown noncode candidates=48182 proposed unique unknown bytes; zero accepted. ROM remains143797/262160 classified and118363 unknown. Exact old complement preserved and disposition-linked in [ledger](redirect/r01-static-contracts/unknown-ledger.json). Independent disassembly must review exact instruction contexts and data boundaries; do not annotate from an envelope or raw graph wholesale.

Representative artificial gameplay expanded to train(stage2), bank(stage3), street(stage4), interactive Code Breakers/Select exit and congratulations ending. [Scenarios](scenarios.json), [runtime evidence](redirect/r01-static-contracts/milestone-log.json) and screenshots/snapshots preserve actual budgets and partial stops. No natural Zapper shooting claim; C2-only clear remains rejected in original state, spritezero wait unresolved. Direct downstream caller routes now work, so unchanged C2/PPU forcing offers diminished value.

Concrete review recipes, semantic contracts and deferral reasons are in review-recipes.md. Current batch closes primary connected and actionable independent avenues; no exhaustive actor permutations, song transcription or original historical-program restoration required. This is ready to disassemble, NOT terminal exhaustion. Existing current-source readability and byte identity remain intact; map/source/ROM unchanged, no toolkit edits. No new toolkit issues; retained one documented Zapper missing feature, no confirmed/suspected bugs.

## Round 2 disassembly complete — incomplete ROM, ready for commentary

ROM classification: 74.82% (196152 / 262160 bytes classified; 66008 bytes unknown).

| PRG 8KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 582 | 621 | 6989 |
| 1 | 0 | 2000 | 6192 |
| 2 | 136 | 462 | 7594 |
| 3 | 1710 | 0 | 6482 |
| 4 | 0 | 8192 | 0 |
| 5 | 1355 | 0 | 6837 |
| 6 | 0 | 8192 | 0 |
| 7 | 1541 | 0 | 6651 |
| 8 | 297 | 513 | 7382 |
| 9 | 0 | 0 | 8192 |
| 10 | 937 | 7168 | 87 |
| 11 | 0 | 8192 | 0 |
| 12 | 5621 | 2475 | 96 |
| 13 | 3987 | 4205 | 0 |
| 14 | 2860 | 782 | 4550 |
| 15 | 2029 | 1207 | 4956 |

Header:16 Data. CHR banks0–15: each8192 Image bytes,0 unknown.

Accepted52355 new bytes:12022 Static code+40333 Static data (original proposed48182 plus4173 connected actor/helper/data-tail bytes). Total21055 code /175097 noncode,591 regions; all196152 classified bytes have structural/evidence annotations. All370 prior regions, IDs and provenance preserved. Observed7155 code bytes unchanged; Static13900 code bytes. Execution evidence is separate: no new runtime replay or Observed promotion this pass; reuse saved five-scene/bonus/ending artificial milestones.

Independent decisions and primary links: [review](disassembly-02/review.md), [fresh7531 contextual instruction checks](disassembly-02/decode-checks.json), [data windows](disassembly-02/data-window-review.json), [connected4173-byte data](disassembly-02/connected-data.json), [lead counts](disassembly-02/lead-counts.json). L03/L04/L06/L07/L08 structurally verified with explicit historical/semantic/reachability limits; L05 original immediateC2 rejection retained. Unsupported rawB67D and mixed45E0..45E2 excluded, no whole-bank2 classification.

map.validate/save/export succeeded; [pass-002 verification](pass-002-verification.json) confirms byte identity. Map SHA256acce36ceaa0828ee44d15e364ece76870d6501f6b8461d3a9f07bd38477f9b26. ROM SHA256 unchanged. [Exact residual complement](disassembly-02/unknown-final.json) has92 ranges/66008 bytes. Existing commentary/source preserved; generated/pass-002 requires next full current-source commentary reconciliation. No terminal exhaustion assertion.

Toolkit: no new toolkit issues found; existing NES-PERIPHERAL-01 documented Zapper missing feature remains, no confirmed/suspected bugs or blocker to this static pass ([report](toolkit-issues.md)). No toolkit edits, archive, cleanup, publication or delegation. Disk25GiB free; scratch224KiB unchanged. See [handoff](disassembly-handoff-02.md).

## Redirect02 residual contracts
See analysis/redirect-handoff-02.md and analysis/redirect/r02-residual-contracts/result.md for completed connected/independent investigations. Proposed65994bytes, accepted0; map/source preserved. Historical suffix/overlay comparison corrected an overbroad draft-data interval; repeated bootstrap footers separated from patterned data. Main/weapon/highscore/intro/scene/audio contracts and independent generic-data patterns packaged together. Actual66008unknown bytes remain pending independent disassembly; conditional14byte residual is not exhaustion. Saved stage5 wait continued after143remainingticks; completed stage5->1,round1->2 with no new state patch. Prior rejection and all primary evidence retained.

## Round 3 disassembly complete — incomplete ROM, ready for commentary

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Rounded100.00% is not completion:8unknown bytes remain in5bank2 intervals. Accepted66000bytes=8587StaticCode+57409StaticData+4StaticPadding. This accepts redirect02's65994-byte batch with semantic narrowing and adds6complete historicalJSR0000 bytes at440F..4412/5751..5754. Unknown target/runtime use does not invalidate independently supported stored call slots; incomplete instructions/orphan operands remain unknown.

| PRG 8KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 583 | 7609 | 0 |
| 1 | 7 | 8185 | 0 |
| 2 | 3225 | 4959 | 8 |
| 3 | 1934 | 6258 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 1934 | 6258 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 1934 | 6258 | 0 |
| 8 | 751 | 7441 | 0 |
| 9 | 7 | 8185 | 0 |
| 10 | 1024 | 7168 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5648 | 2544 | 0 |
| 13 | 3987 | 4205 | 0 |
| 14 | 5409 | 2783 | 0 |
| 15 | 3199 | 4993 | 0 |

Header16Data; CHR0–15 each8192Image/0unknown. Total29642code (7155Observed/22487Static),232510noncode,760regions. All591prior regions/IDs/annotations preserved and all262152classified bytes have comments/evidence. No new runtime execution or Observed promotion; saved artificial five-scene/bonus/ending and corrected stage5->1/round1->2 transition reused.

Independent [review](disassembly-03/review.md), [fresh4128contextual checks](disassembly-03/decode-checks.json), [945full noncode windows](disassembly-03/data-window-review.json), [connected6bytes](disassembly-03/connected-instructions.json), [exact additions](disassembly-03/accepted-additions.json) and [lead counts](disassembly-03/lead-counts.json). Generic mixed5779..7410 semantic claim narrowed; scene suffixes share structure but differ in content; footer stored JMP accepted without post-mapper-reset fetch claim. No blanket complements classified.

map.validate/save/export passed; [pass-003 verification](pass-003-verification.json) is byte-identical. Map/state/checkpointSHA256 `669c7b217752a5c43b7ef61cc050ccde83f801bf5064f1a9a3e47e4135662d17`. ROM unchanged; existing commentary source/history preserved. New generated/pass-003 needs full current-source commentary reconciliation. Structural acceptance and byte identity are separate. [Exact residual](disassembly-03/unknown-final.json):45E0..45E2,4E0E..4E10,4E30..4E31,500E..5010,5324..5325. These incomplete/orphan instruction/data boundary questions go to commentary/redirect; no terminal exhaustion claim.

Toolkit: no new toolkit issues found; sole existingNES-PERIPHERAL-01 missingZapper feature, zero confirmed/suspected bugs or static-pass blockers ([report](toolkit-issues.md)). No toolkit edits/archive/cleanup/publication/delegation. Free25GiB; scratch224KiB unchanged. See [handoff](disassembly-handoff-03.md).

Redirect03 r03-boundary-fragments: exact8bytefrontier unchanged. New narrower combined inference identifies historical instruction fragments rather than demanding complete surviving instructions;45E0 actual16 C6 corrects transposed commentary prose. Primary windows, independent service/branch/overlay contracts, representation limits and compact rejection review are in analysis/redirect/r03-boundary-fragments/. Coordinator must assess Data storage-fragment semantic sufficiency, especially weakest orphanC3, without treating raw exporter convenience as evidence. No map/source/classification/runtime changes; no unchanged gameplay replay; no new toolkit issues.

## Round4 disassembly complete — classification complete, editorial gates pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Independent [review](disassembly-04/review.md) accepted8StaticData bytes in5retained incomplete encoding storage regions. Fresh [primary checks](disassembly-04/primary-checks.json) verify actual windows, homologues, exact32-byte rows and148-byte matrix. Four strong cases and weaker loneC3 separately adjudicated; C3 original instruction/target remains unproved but narrow storage role supported. No tile/padding/working-code assertion. All760previous regions/IDs/comments preserved, including complete historicalCode; now765regions,29642Code/232518noncode. Every classified byte has structural comments/evidence. Observed7155Code/Static22487Code unchanged; no new runtime or Observed promotion. Reuse prior broad milestones and ordinary clear.

| PRG8KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 583 | 7609 | 0 |
| 1 | 7 | 8185 | 0 |
| 2 | 3225 | 4967 | 0 |
| 3 | 1934 | 6258 | 0 |
| 4 | 0 | 8192 | 0 |
| 5 | 1934 | 6258 | 0 |
| 6 | 0 | 8192 | 0 |
| 7 | 1934 | 6258 | 0 |
| 8 | 751 | 7441 | 0 |
| 9 | 7 | 8185 | 0 |
| 10 | 1024 | 7168 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 5648 | 2544 | 0 |
| 13 | 3987 | 4205 | 0 |
| 14 | 5409 | 2783 | 0 |
| 15 | 3199 | 4993 | 0 |

Header16Data; CHR0–15 each8192Image/0unknown. [Exact complement](disassembly-04/unknown-final.json) empty. map.validate/save/export passed; [pass-004](pass-004-verification.json) byte-identical, map/stateSHA256 `0f32d91df9f03becfe1130632cf63c34d4d1412dceee510c953b53c32e018c0a`. ROM unchanged. Prior readable commentary/sourceSHA919650f07187e9d7f440d628fece8720305845aa5c68805cdd7dcbca22a57aa3 preserved; generated/pass-004 requires full current-source commentary reconciliation and final editorial audit. Structural completion is not terminal project completion.

No new toolkit issues found; sole existingNES-PERIPHERAL-01 documented Zapper missing feature, zero confirmed/suspected bugs or static-pass blockers ([report](toolkit-issues.md)). No toolkit edits/archive/cleanup/publication/delegation. Free25GiB; existing scratch unchanged. [Handoff](disassembly-handoff-04.md).

## Redirect04 acceptance check
No structural residual or ready lead after independent fragment acceptance review. One concrete stale audio modulation summary contradicts adjacent already-reviewed continuations; coordinator editorial replacement and final audit pending. Exact locations, mechanical facts and limits: redirect/r04-acceptance-check/findings.md. No source/map/runtime edits.
