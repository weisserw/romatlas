# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 001 active findings

- R001-L01 presentation timer: verified; CPU8317..8330 counts0530/0531,
  patch021B exposes title. Retry unnecessary; title.snapshot retained.
- R001-L02 gameplay result: verified; bank6 B064/B0D0/A068 uses062E result,
  winner0570, result countdown1D; patch1/0/FF reaches $10/control screen.
- R001-L03 question count progression: verified; bank0 9F80/A09F/A28F compare
  RAM052E to10 and21. Correct-answer snapshot with10 reaches HALF TIME;21
  human-wins screen then valid course preview and actual RUN play (timer59).
- R001-L04 direct bank7 NMI selector17: rejected as progression shortcut,
  incomplete initialization makes malformed scene/sprite-zero wait. Static dispatch
  role still valid; observed instruction bytes remain execution evidence. Superseded
  by L03 initialized end-of-game route. Do not repeat direct selector recipe.
- R001-L05 Dare/physical branch: Dare then Double Dare verified, value40 screen.
  Physical choice test hit question timeout before acceptance (physicalconfirm.png).
  Revised bounded test restores pre-result question, clears timeout056A and sets
  countdown0568/0569=20/1 with answer selector056C=3; this changes failed premise
  instead of repeating long input sequences. Result pending physicalretry batch.
- R001-L06 obstacle course terminal: valid course countdown gated by052F;
  preview NMI bank7 state0 reaches C1=16 then D2 delay192 before real RUN.
  courseterminal alternates movement/jump before patching active countdown to1/1.
  Actual result pending. Course stage/obstacle coverage is representative, not all8.

## Round001 verified phase outcome

ROM classification: 11.08% (29045 / 262160 bytes classified; 233115 bytes unknown).

Final checkpoint pass-001-disassembly validates and rebuilds byte-identically;
input unchanged. Code15065; non-code13980 (Data11487/Text2493);846 regions.
Evidence handoff: analysis/handoffs/round-001-disassembly.md.
L05 revised timer test still yielded answer/result, not physical minigame; missing
turn/input acceptance contract remains. L06 active course timeout and credits
verified (courseexpiry/prize-short); no obstacle/prize completion.
L07/L08 ready for redirect, no terminal exhaustion claim.

| PRG8KiB bank | Code | Non-code | Unknown |
|---:|---:|---:|---:|
| 0 | 3546 | 190 | 4456 |
| 1 | 2188 | 135 | 5869 |
| 2 | 991 | 576 | 6625 |
| 3 | 128 | 3287 | 4777 |
| 4 | 1185 | 0 | 7007 |
| 5 | 0 | 0 | 8192 |
| 6 | 0 | 0 | 8192 |
| 7 | 69 | 355 | 7768 |
| 8 | 0 | 0 | 8192 |
| 9 | 0 | 0 | 8192 |
| 10 | 0 | 0 | 8192 |
| 11 | 26 | 6 | 8160 |
| 12 | 0 | 0 | 8192 |
| 13 | 0 | 0 | 8192 |
| 14 | 0 | 0 | 8192 |
| 15 | 26 | 442 | 7724 |
| 16 | 0 | 0 | 8192 |
| 17 | 0 | 0 | 8192 |
| 18 | 0 | 0 | 8192 |
| 19 | 26 | 555 | 7611 |
| 20 | 1144 | 0 | 7048 |
| 21 | 0 | 0 | 8192 |
| 22 | 337 | 0 | 7855 |
| 23 | 24 | 6937 | 1231 |
| 24 | 557 | 0 | 7635 |
| 25 | 1444 | 0 | 6748 |
| 26 | 15 | 32 | 8145 |
| 27 | 31 | 217 | 7944 |
| 28 | 3150 | 32 | 5010 |
| 29 | 145 | 0 | 8047 |
| 30 | 0 | 0 | 8192 |
| 31 | 33 | 1200 | 6959 |


Annotation evidence covers all846 regions; semantic naming/readability not audited.
Execution5626 unique saved ROM opcode starts, natural startup502, separate from
classification. One confirmed toolkit documentation/API issue NES-001, no blocker;
see analysis/toolkit-issues.md.


# Round002 disassembly complete — ROM incomplete

ROM classification: 70.46% (184707 / 262160 bytes classified; 77453 bytes unknown).

Accepted net155662 new bytes; C001 seven old Code bytes corrected to Data by narrow splitting, preserving surrounding uploader code. Code30218; Data151996; Text2493; 1458 regions. All accepted additions Static, no new observed/natural execution claim. Header16 included in total, separate from PRG bank table.

Final checkpoint **pass-002-disassembly-final**; map/state saved and map.validate passed; generated source rebuild byte-identical. [Verification](../pass-002-disassembly-final-verification.json), [metrics](../round-002/metrics.json), [unknown complement](../round-002/unknown-ledger.json). Earlier same-pass checkpoint pass-002-disassembly is preserved. Input SHA remains workspace identity; old commentary/source/game.asm preserved unchanged. Next coordinator phase: full current-source commentary, then redirect. No terminal exhaustion or editorial completion claim.

Independent review: [data-review](../round-002/data-review.json), reproducible review_data.py; [code-review](../round-002/code-review.json), review_code.py; application-log.json and application-followup.json. All59 question streams/1180records independently decoded to exact bit bounds; slash-seeking consumer tolerates precisely two interstitial double-space fields. Rejected empty-interstitial assertion is irrelevant to roles/bounds. No change to original streams. All bounded pointer/graphics records, reverse8 tables,301unique metasprite packets and8width*height matrices independently re-read. Templates remain Data with copy-origin contracts; no uploaded Code view invented. Mode6-only suffixes and dynamic RAM058F record layout remain unresolved.

Code review treats redirect graph unions as conditional. Stack-effect fixed point permits direct-call continuation only with a balanced RTS path; mapper writes, indirect dispatches and unsupported returns stop. Bank7A695 constant BNE prunes flash dataA697..A699. Explicit scheduler X/Y callbacks retained. A bounded extra bank5 service closure was necessary to discharge shared helper contracts (closure-audio-bank5.json); all8 service veneers have balanced returns, no indirect stores or stores to selector17. Literal A/X/Y triples identify supported bank5 and bank1 service entry/returned bank. Bank6 service03's simple count16 uploader has no calls/selector17 writes and a balanced return. Shared FFE8 delay body checked directly. These discharge connected paths beyond initial conservative graph; they do not justify arbitrary FFD0 calls or bank6 services.

Outstanding Code-review call barriers by AxROM bank: 1=1, 6=8, 0=25, 7=4. Exact CPU sites/callees/continuations in code-review.json, not a generic exhaustion claim. Remaining bank/register contracts and audio data extents are concrete redirect fronts. The original redirect source graphs contain unaccepted continuations, so consume the final unknown complement rather than assuming their union was accepted. For bank1FFBE obtain destination/returned-bank contract; bank0 remaining FFD0/FFB0 and helper calls need retained arguments or exceptional mapper/return review. Bank6 eight FFD0 sites and bank7 unresolved call paths likewise need exact contracts. Return fixed-point is structural support for bounded normal paths, not proof of every state/branch or natural caller selection.

L07 verified structurally (59streams,1180records, reader code); L08 partially verified, bounded supported connected routines and dispatch tables accepted, unresolved call continuations retained. L09 verified including narrow C001 correction. L10 fixed templates verified as Data; L11 consumer-bounded graphics/reverse8 verified; L12 common8*count planes and parallel arrays verified,mode6 tails deferred; L13 exact packet/pointer slices verified with shared aliases; L14 exact obstacle geometry verified leaving97E4..97E6 unknown. L05's valid saved physical minigame evidence reused; no repeated failed premise. Per-lead application quantities and preserved histories in leads.json.

Gameplay evidence reused: prior ordinary menus/trivia/round progression plus artificial initialized physical minigame inputs, course RUN/timeout, credits and corrected final-flag/live-timer prize screen. No ROM edits, actual obstacle clear or naturally earned prize claimed. No new runtime replay was needed to resolve this static/consumer batch; selected snapshots/inputs/fetch evidence remain in scenarios.json and redirect plans. Further representative obstacle mechanics remain best-effort progression opportunities; do not mistake synthetic prize flags for completed play.

Toolkit report: one existing confirmed NES-001 documentation/API input-schema bug; zero new suspected bugs or missing features, no blockers. Buttons-array workaround retained. [toolkit issues](../toolkit-issues.md). No toolkit modification/archive/publication/cleanup. No live process/handle. Disk28GiB free; scratch64KiB; evidence preserved locally.

| PRG8KiB bank | Code | Non-code | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 5467 | 216 | 5683 | 2509 |
| 1 | 5442 | 203 | 5645 | 2547 |
| 2 | 4866 | 576 | 5442 | 2750 |
| 3 | 128 | 3287 | 3415 | 4777 |
| 4 | 1292 | 4648 | 5940 | 2252 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 3686 | 3686 | 4506 |
| 7 | 69 | 1898 | 1967 | 6225 |
| 8 | 238 | 7954 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 26 | 8098 | 8124 | 68 |
| 12 | 209 | 7983 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 26 | 8119 | 8145 | 47 |
| 16 | 378 | 7814 | 8192 | 0 |
| 17 | 0 | 8192 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 26 | 8120 | 8146 | 46 |
| 20 | 1252 | 0 | 1252 | 6940 |
| 21 | 158 | 0 | 158 | 8034 |
| 22 | 439 | 4221 | 4660 | 3532 |
| 23 | 24 | 8034 | 8058 | 134 |
| 24 | 761 | 5879 | 6640 | 1552 |
| 25 | 1999 | 0 | 1999 | 6193 |
| 26 | 15 | 2528 | 2543 | 5649 |
| 27 | 31 | 7720 | 7751 | 441 |
| 28 | 3347 | 2028 | 5375 | 2817 |
| 29 | 3992 | 112 | 4104 | 4088 |
| 30 | 0 | 2805 | 2805 | 5387 |
| 31 | 33 | 1200 | 1233 | 6959 |


## Round002 redirect completion

Round002 redirect exact bank-return/mapper/RAM-template contracts,all concrete downstreams,audio/nametable/row/world-object tables,generic bitmap/text/lookup residuals and artificial obstacle0climb completed. Combined76136bytes ready independentdisassembly;notterminal exhaustion. Exact evidence/dispositions:analysis/redirect/r002-contracts-20261204;compact handoff:analysis/handoffs/round-002-redirect.md.


# Round003 disassembly phase complete — ROM incomplete

ROM classification: 99.50% (260843 / 262160 bytes classified; 1317 bytes unknown).

Accepted **76136 new bytes** (Code12190/Data63946),248 disjoint claims,all Static. Existing classifications unchanged. Exact counts/kinds/provenance/per8KiB metrics: [metrics](../round-003/metrics.json); exact1317-byte unknown complement: [ledger](../round-003/unknown-ledger.json). Header16 included separately from PRG table. Final state/current SHA `48cc703014669234c66fea3aec4ae4607f3bbafb6e1cea4cf332516934f8e208`. Input unchanged.

Checkpoint **pass-003-disassembly-verified** validates and rebuilds byte-identically: [verification](../pass-003-disassembly-verified-verification.json). The earlier checkpoint pass-003-disassembly-final captured the unchanged input after an application-schema error (required region.id missing); it is preserved historical evidence and is **not** the final output. No partial annotation reached disk on that error; corrected driver used id0 and applied all248 claims. This is operator script correction, not a toolkit finding.

Independent review: [claim review](../round-003/claim-review.json), [checks](../round-003/independent-checks.json), review.py, fresh-code.json and application-log.json. Fresh configured decoder checked exact boundaries for all105 Code claims.143 Data claims have no overlap with current/historical primary decoded instructions. Generic bitmap/text/record residuals reviewed using saved primary bytes, typed references/consumers, independently bounded neighboring regions and visual tile/glyph patterns. No unproved full semantic grouping, fill role or natural selection asserted.

Bank contracts independently reviewed against immutable bytes: FFBE bank1 writes00, enters bank0FFC3->A8F5->972B, then writes01 and returns at bank1FFCB. Literal10/00 writes select effective bank0. Selector17 indexed stores exclude17: bank1X3..0 writes19..1C; bank0 six-by-six matrix X0..35 writes4D..70. Three copied RAM templates preserve normal balanced stack and contain no mapper writes; installer/operand-only patches remain the entry contract. Shared20-byte veneers have identical bytes and a parameterized A/X/Y structural contract; no claim arbitrary destination returns. Remaining unparameterized JSR8000 inside old FFD0 copies does not justify unknown continuations. Graphics INC-high/BNE fallthrough pruning is conditional on established finite source/count bounds excluding high-byte wrap, not a general CPU assumption.

Re-read table bytes independently:111 bank6 row pointers/34 terminated row records end84CD NMI;8 bank7 world-object lists endA059 nextcode;43 animation words end8723 initializer;13 nametable sources terminateFF and fixedCC82+12*19 endsCD66 routine. Reviewed dynamic058F constructor count24/source86CD/PPU fields and alternate fixedEDC6/count31. Reviewed26 compatible audio handlers and command/lookup/pointer domains, generic sequencer container, award-screen constructor and bounded message/tile/attribute blocks. Specific layouts are asserted only under their consumer/count/end contracts. Generic surrounding non-code remains generic.

Lead outcomes: R001-L08 verified for this connected76136-byte batch's14547-byte contribution (bank-return graph, copied veneers, award/row/world-object structures);R001-L09 verified86-byte dynamic source-word extent;R002-L15 verified18404-byte audio/nametable batch;R002-L16 verified43099-byte non-code residual batch. R001-L12 mode6 suffixes are covered by existing+accepted Data without proving natural mode6 selection. Exact lead histories appended in leads.json; prior reviews retained. The1317-byte residuals are mixed boundaries/reserved entries/prefixes/suffixes outside the established contracts, not automatically Data. Later redirect may investigate these localized uncertainties; no terminal exhaustion assessment made.

Gameplay reused successful saved representative menus/trivia/half-time/endround,physical minigame,course RUN/timeout,credits/prize and obstacle0approach/transfer/climb (state1->2->3,Y192->187,pose27->28). These artificial progression recipes and actual fetch contexts remain in scenarios.json and prior redirect artifacts. No obstacle clear,naturally earned prize or full hardware/game compatibility asserted. No repeated startup or new runtime scenario was needed for this static batch.

Next coordinator phase: full current-source commentary, then redirect against this exact residual ledger. Prior commentary source/history preserved; newly generated source readability is a separate pending gate. No editorial/final audit,archive,cleanup,publication or toolkit edits. No live handle. Disk28GiB free,scratch64KiB. [Toolkit issues](../toolkit-issues.md): one existing confirmed NES-001 documentation/API input-schema bug,zero new suspected bugs/missing features,no blockers;buttons-array workaround.

| PRG 8KiB bank | Code | Non-code | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 7732 | 308 | 8040 | 152 |
| 1 | 6617 | 1403 | 8020 | 172 |
| 2 | 5541 | 2430 | 7971 | 221 |
| 3 | 138 | 8011 | 8149 | 43 |
| 4 | 1369 | 6798 | 8167 | 25 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 70 | 8088 | 8158 | 34 |
| 8 | 238 | 7954 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 56 | 8098 | 8154 | 38 |
| 12 | 209 | 7983 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 56 | 8119 | 8175 | 17 |
| 16 | 378 | 7814 | 8192 | 0 |
| 17 | 0 | 8192 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 56 | 8120 | 8176 | 16 |
| 20 | 1507 | 6685 | 8192 | 0 |
| 21 | 158 | 8034 | 8192 | 0 |
| 22 | 439 | 7753 | 8192 | 0 |
| 23 | 42 | 8101 | 8143 | 49 |
| 24 | 1615 | 6570 | 8185 | 7 |
| 25 | 7973 | 0 | 7973 | 219 |
| 26 | 722 | 7456 | 8178 | 14 |
| 27 | 31 | 8103 | 8134 | 58 |
| 28 | 3428 | 4687 | 8115 | 77 |
| 29 | 3992 | 4074 | 8066 | 126 |
| 30 | 0 | 8192 | 8192 | 0 |
| 31 | 41 | 8102 | 8143 | 49 |


## Round004 disassembly completion

ROM classification: 100.00% (262147 / 262160 bytes classified; 13 bytes unknown).

Incomplete: rounding does not classify the remaining six fragments. Independently accepted R003-L17/L18:141 disjoint claims/1304 bytes (Code268/Data1036), all Static; natural reachability remains unresolved. Code42676/Data216978/Text2493 total;16-byte header classified Data separately from32 physical PRG8KiB banks. All1706 prior regions preserved exactly;1847 current regions have structural evidence. Fresh configured decoder and exact immutable bytes checked before annotation; ledger analysis/round-004/independent-review.json and fresh-decodes.json. Existing stored observations and representative later-system/credits/prizes/physicalchallenge/artificial obstacle routes reused from analysis/scenarios.json and gameplay.md; no repeated startup or new execution-coverage claim. Broad progression remains best-effort, no natural full-clear claim.

Reviewed short arrays against indexed consumers, bounded text loops, monotone/cyclic/palette/one-bit patterns; generic fallback only for sparse record/bitmap continuation and FF suffixes after inspecting source boundaries/references. Mixed8262,ACAD,AF63,A0FF claims split at independently supported endpoints. Static routines require coherent field/hardware/stack behavior beyond legal decoding. Mapper6/7 self-selection preserves effective bank; cross-bank entries resolve new backing; RAM0700 installed-template finite loop/RTS preserves mapper/stack; A8F5 main-service balanced return composes1->0->1. Stored mirrored resetJMP roles make no post-switch fetch assertion.

Actual residual complement independently rechecked: [12469,12475) 00C7D6D78080;[32731,32732)60;[65485,65486)60;[130573,130574)00;[229293,229295)4C98;[238504,238506)1819. See analysis/round-004/residual.json for competing interpretations. Unique mixed scalar gap lacks independent pattern/consumer; isolated RTS bytes lack supported local body/entry; trailing00 lies outside decoded compressed endpoint without padding contract; truncated JMP would require changing an already acceptedFFData byte and lacks independent stored-body support;1819 match elsewhere is not sufficient role evidence. These are unknown, not dead/unreachable/Data. No extra connected easy gain supported in this pass. Redirect should reassess these exact constraints; no terminal exhaustion claim or terminal rejection audit performed.

Fresh map.validate/save/export succeeded. Unique checkpoint maps/pass-004-disassembly-verified.json and generated/pass-004-disassembly-verified; analysis/pass-004-disassembly-verified-verification.json reports byte_identical=true. Exact identities/counts in analysis/round-004/metrics.json. Prior commentary source923a839582c86d3862252b16f7e8dae73637d72dc55ad7eca24e3af3b084d668 preserved; new source needs full current-source commentary and final editorial audit remains pending. Input unchanged. Toolkit report [analysis/toolkit-issues.md](toolkit-issues.md): existing confirmedNES-001 documentation/API mismatch only; zero new suspected bugs/missing features, no blockers, buttons-array workaround. No toolkit edits/publication/archive/cleanup/live handles.

| PRG 8 KiB bank | Code | Data | Text | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 7763 | 429 | 0 | 8192 | 0 |
| 1 | 6681 | 1411 | 94 | 8186 | 6 |
| 2 | 5563 | 2629 | 0 | 8192 | 0 |
| 3 | 170 | 5622 | 2399 | 8191 | 1 |
| 4 | 1369 | 6823 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 | 8192 | 0 |
| 7 | 86 | 8105 | 0 | 8191 | 1 |
| 8 | 238 | 7954 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 0 | 8192 | 0 | 8192 | 0 |
| 11 | 59 | 8133 | 0 | 8192 | 0 |
| 12 | 209 | 7983 | 0 | 8192 | 0 |
| 13 | 0 | 8192 | 0 | 8192 | 0 |
| 14 | 0 | 8192 | 0 | 8192 | 0 |
| 15 | 59 | 8132 | 0 | 8191 | 1 |
| 16 | 378 | 7814 | 0 | 8192 | 0 |
| 17 | 0 | 8192 | 0 | 8192 | 0 |
| 18 | 0 | 8192 | 0 | 8192 | 0 |
| 19 | 59 | 8133 | 0 | 8192 | 0 |
| 20 | 1507 | 6685 | 0 | 8192 | 0 |
| 21 | 158 | 8034 | 0 | 8192 | 0 |
| 22 | 439 | 7753 | 0 | 8192 | 0 |
| 23 | 45 | 8147 | 0 | 8192 | 0 |
| 24 | 1622 | 6570 | 0 | 8192 | 0 |
| 25 | 7973 | 219 | 0 | 8192 | 0 |
| 26 | 730 | 7462 | 0 | 8192 | 0 |
| 27 | 49 | 8141 | 0 | 8190 | 2 |
| 28 | 3443 | 4749 | 0 | 8192 | 0 |
| 29 | 4024 | 4166 | 0 | 8190 | 2 |
| 30 | 0 | 8192 | 0 | 8192 | 0 |
| 31 | 52 | 8140 | 0 | 8192 | 0 |


## Round005 disassembly complete — ROM incomplete

ROM classification: 100.00% (262150 / 262160 bytes classified; 10 bytes unknown).

Accepted three bytes, Code2/Data1, all Static. R004-L19 and reopened R001-L07 verified. Whole14-byte transfer veneer equality, all six fresh instruction boundaries, aligned panel bodies with supported distinct JSR contracts and identical6-byte closing tails support stored RTS roles, independently of old-bank fallthrough. Mapper writes explicitly switch backing before these stored bytes; no natural use claimed. RAM0700 straight-line template/no mapper/no stack adjustment/terminalRTS contract and service return proofs reused. These are whole-body structural inferences, not matching singleton opcodes.

Independent bounded decoder rerun of59 question streams confirmed nine byte-aligned endpoints each followed by00 and50 partial endpoints with no gap. Eight analogous bytes already Data; immutable NMI vector bounds final stream and next entry. This supports generic non-code at130573 after exact10728-bit endpoint; original encoder and padding purpose remain unknown and are not prerequisites. No specific padding schema asserted. Fresh decodes, immutable comparisons, reviews and endpoint results: analysis/round-005/independent-review.json, fresh-decodes.json, compressed-endpoints.json and rpc-results.json. All prior regions preserved unchanged.

Residuals: [12469,12475)00C7D6D78080; [229293,229295)4C98; [238504,238506)1819. Existing exact residual reasoning in analysis/redirect/r004-residual-20261204/residual-review.json remains applicable: no independent consumer/pattern for mixed island; two-byte JMP interpretation borrows acceptedFFData without longer storedbody evidence;1819short matches nonspecific and code decode crosses accepted boundary. No unsupported genericData fallback. No terminal exhaustion claim; next full current-source commentary then redirect. Broad latergame/credits/mechanics routes reused from scenarios.json/gameplay.md; no runtime repetition or new execution claim required for these static hypotheses.

Validated/saved/exported and fresh unique checkpoint pass-005-disassembly-verified rebuilt byte-identically; analysis/pass-005-disassembly-verified-verification.json. Exact counts, per8KiB metrics and identities: analysis/round-005/metrics.json. Input unchanged. Existing fully readable commentary source preserved exactly; updated generated source now requires full current-source commentary and final editorial remains pending. Existing confirmed NES-001 only; no new toolkit issues or blockers, buttons-array workaround: [toolkit issues](toolkit-issues.md). No toolkit edits, live handles, commentary phase, final audit, archive, cleanup or publication. Disk28GiB free; reusable scratch unchanged64KiB.

| PRG 8 KiB bank | Code | Data | Text | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 7763 | 429 | 0 | 8192 | 0 |
| 1 | 6681 | 1411 | 94 | 8186 | 6 |
| 2 | 5563 | 2629 | 0 | 8192 | 0 |
| 3 | 171 | 5622 | 2399 | 8192 | 0 |
| 4 | 1369 | 6823 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 | 8192 | 0 |
| 7 | 87 | 8105 | 0 | 8192 | 0 |
| 8 | 238 | 7954 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 0 | 8192 | 0 | 8192 | 0 |
| 11 | 59 | 8133 | 0 | 8192 | 0 |
| 12 | 209 | 7983 | 0 | 8192 | 0 |
| 13 | 0 | 8192 | 0 | 8192 | 0 |
| 14 | 0 | 8192 | 0 | 8192 | 0 |
| 15 | 59 | 8133 | 0 | 8192 | 0 |
| 16 | 378 | 7814 | 0 | 8192 | 0 |
| 17 | 0 | 8192 | 0 | 8192 | 0 |
| 18 | 0 | 8192 | 0 | 8192 | 0 |
| 19 | 59 | 8133 | 0 | 8192 | 0 |
| 20 | 1507 | 6685 | 0 | 8192 | 0 |
| 21 | 158 | 8034 | 0 | 8192 | 0 |
| 22 | 439 | 7753 | 0 | 8192 | 0 |
| 23 | 45 | 8147 | 0 | 8192 | 0 |
| 24 | 1622 | 6570 | 0 | 8192 | 0 |
| 25 | 7973 | 219 | 0 | 8192 | 0 |
| 26 | 730 | 7462 | 0 | 8192 | 0 |
| 27 | 49 | 8141 | 0 | 8190 | 2 |
| 28 | 3443 | 4749 | 0 | 8192 | 0 |
| 29 | 4024 | 4166 | 0 | 8190 | 2 |
| 30 | 0 | 8192 | 0 | 8192 | 0 |
| 31 | 52 | 8140 | 0 | 8192 | 0 |


## Round006 disassembly complete — ROM incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

R005-L20 independently verified: Static Code [229293,229296), bank6 CPU FF9D with effective slots24..27. Gain2 unknown bytes; explicit split and correction of1 existing Data byte229295 as JMP high operand, retaining FF Data [229296,229328). Complete eight-byte bank6FF98/bank7FFA8 bodies differ only in self-entry JMP operand by delta10hex; six other bytes identical. Both actual bank0 continuations JMP8B45 preserve scene A, setX0 via prefix and touch no stack. Independently reviewed original FF-run evidence: uniformity did not independently constrain the initial FF boundary against complete stored-body evidence. Stored structural role accepted without old-bank fallthrough, runtime fetch or natural reachability claim. Fresh four whole-body configured decodes and explicit split/annotation/validate/save/export transcript: analysis/round-006/fresh-decodes.json, independent-review.json, rpc-results.json. All prior regions except corrected Data boundary preserved; role delta exactly229293..229296.

Residual8: [12469,12475)00C7D6D78080 (bank0 CPU B0A5) and [238504,238506)1819 (bank7 CPU A398). Primary neighborhoods and localized competing-role review reused and independently assessed: analysis/redirect/r005-template-20261204/local-primary.json and residual-review.md. Terminal neighbor jumps exclude fallthrough, not code role; short scalar/pose/equal-byte matches do not discriminate generic Data from unentered instruction fragments. No unsupported Data fallback. No productive connected extension beyond the exact supported veneer; next separate full current-source commentary then redirect, no terminal exhaustion assertion. Representative later progression, minigame, credits/prizes and failed shortcut evidence reused from scenarios.json/gameplay.md; no unnecessary replay or new execution claim.

Fresh unique checkpoint pass-006-disassembly-verified validated and rebuilt byte-identically (analysis/pass-006-disassembly-verified-verification.json). Counts/per8KiB/identities: analysis/round-006/metrics.json. State/current/checkpoint SHA 12b743557789c247390e4b21090ca02a5f2475b245f86e26e069bc7081bdfbb5. ROM unchanged. Prior full readable commentary source7028bfba11553ab7ec64e69f5520325d0894d4293e0fe8f2b19fad26e6ede1b8 preserved; new current generated source requires separate commentary review; final editorial pending. Annotation coverage: all262152 classified bytes retain evidence/provenance; new3-byte Code has explicit bank context and structural rationale. Execution coverage unchanged and separate from classification. Existing confirmedNES-001 only, no new toolkit issues, suspected bugs, missing features or blockers; see [toolkit issues](toolkit-issues.md). No live handles, toolkit edits, final audit, archive, cleanup or publication. Disk28GiB free; scratch64KiB.

| PRG 8 KiB bank | Code | Data | Text | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 7763 | 429 | 0 | 8192 | 0 |
| 1 | 6681 | 1411 | 94 | 8186 | 6 |
| 2 | 5563 | 2629 | 0 | 8192 | 0 |
| 3 | 171 | 5622 | 2399 | 8192 | 0 |
| 4 | 1369 | 6823 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 | 8192 | 0 |
| 7 | 87 | 8105 | 0 | 8192 | 0 |
| 8 | 238 | 7954 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 0 | 8192 | 0 | 8192 | 0 |
| 11 | 59 | 8133 | 0 | 8192 | 0 |
| 12 | 209 | 7983 | 0 | 8192 | 0 |
| 13 | 0 | 8192 | 0 | 8192 | 0 |
| 14 | 0 | 8192 | 0 | 8192 | 0 |
| 15 | 59 | 8133 | 0 | 8192 | 0 |
| 16 | 378 | 7814 | 0 | 8192 | 0 |
| 17 | 0 | 8192 | 0 | 8192 | 0 |
| 18 | 0 | 8192 | 0 | 8192 | 0 |
| 19 | 59 | 8133 | 0 | 8192 | 0 |
| 20 | 1507 | 6685 | 0 | 8192 | 0 |
| 21 | 158 | 8034 | 0 | 8192 | 0 |
| 22 | 439 | 7753 | 0 | 8192 | 0 |
| 23 | 45 | 8147 | 0 | 8192 | 0 |
| 24 | 1622 | 6570 | 0 | 8192 | 0 |
| 25 | 7973 | 219 | 0 | 8192 | 0 |
| 26 | 730 | 7462 | 0 | 8192 | 0 |
| 27 | 52 | 8140 | 0 | 8192 | 0 |
| 28 | 3443 | 4749 | 0 | 8192 | 0 |
| 29 | 4024 | 4166 | 0 | 8190 | 2 |
| 30 | 0 | 8192 | 0 | 8192 | 0 |
| 31 | 52 | 8140 | 0 | 8192 | 0 |
