# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 initialization and input schema correction
Baseline byte-identical verification: analysis/baseline-verification.json. Physical metadata establishes header/CHR/vector boundaries. Reset $F7E8 agrees with emulator PC and fixed bank 15; static discovery halts at first mapper-affecting write, as documented. Observed startup expands roots.

Early exploratory scripts used shared GB-style `button/pressed` input fields. NES input actually accepts `buttons:[...]` with port default 1 (session.rs inspected read-only). Those calls cleared input and their frames are attract-mode, not user gameplay evidence. Old play.py was interrupted after discovering this; preserve its logs/images as history, superseded for progression claims. Corrected game.py explicitly uses arrays and imports title.snapshot. No unsupported API assumed in final routes. Initial long traced step timed out; short 20-frame/15s batches work. Aggregate trace counts persist with capacity zero, detail events deliberately omitted.

## R1 connected structural findings
`analysis/round01/progression-decode.json`, `InlineWordDispatch-decode.json`: $F980 is a return-address-consuming inline word dispatcher, not ordinary callable RTS. It doubles A, pops the JSR return, reads the two following indexed bytes, restores Y through scratch $03 and jumps indirectly. $F95F bounds main mode $3F to 0..6, proving seven words at physical $1F982-$1F98F. Classified dispatcher and seven-word table; other inline tables remain leads until their selector domains/boundaries are independently checked. Do not linearly decode inline words.

`mode-decode.json` proves $FC8D increments main mode $3F and clears substate $40; $FC99 advances $40 and clears $41. `AdvanceStage-decode.json` proves $FABE increments stage $2B, compares against6, routes>=6 to next main mode, otherwise clears substates and starts initialization. The initialization contract supplies practical stage1..5 experiments. Artificial shortcut recipe recorded in shortcut.py: import intro1126.snapshot, RAM $3F=5,$40=$41=$42=0,$2B=1,$99=0,$768=250,$74=9, release all input, step100 frames untraced then40 traced with actions. First image shows HUD and loading phase, not a confirmed level visit yet. $0762 max-health remains14 as required. `level-load-decode.json` explains mode5/substate1 -> $CB93 dispatcher and loading substate3 at$CBF6, waiting/growing $51 before progression; continue bounded untraced loading rather than treating the HUD as a visit.

## R1 static connected continuation batch
`analysis/round01/expand.py` applied bounded supplementary contracts to the toolkit's conservative walker. Direct JSR targets resolve using pre-call context (callee side effects have not occurred). MMC3 direct writes to $A000/$A001/$C000/$C001/$E000/$E001 cannot alter PRG mapping, so ordinary fallthrough retains context. For direct $8000/$8001 stores in final CPU window, only invariant physical final bank15 at$E000 is retained; other slots become unknown. No return-continuation assumption is made through any JSR, especially $F980 inline dispatch. All candidates decoded before annotation; existing data barriers preserved. Exact source/target contexts in expand-contracts.json and generated candidates/diagnostics in expand-*.json. Added206 Static code bytes; no execution claim. Further expansion will use new observed milestones, not arbitrary pointer scanning.

## R1 broad progression and terminal result
All five stage initializers displayed distinct stage banners from the documented mode5/state0 branch. Stage1 normal gameplay uses mode5/state5/inner state2: the four-word dispatcher at$FBDC is [FBFC,FC07,FC16,FEBD], so inner2 is the actual live $FC16 path, not loading. Stage2 and3 later-actions captures show active airborne player; stage2 also shows summoned dog after down+A. Representative actions are right+B attack, right+A jump, down+A summon then release. Later stage capture20-frame tracing exceeded15s budget under concurrency; resume unfinished4/5 only with short2-frame inputs and a saved pre-action snapshot. Successful2/3 not replayed.

Terminal branch restored stage1-loaded snapshot, wrote$3F=6,$40=$41=$42=0,$2B=6, released inputs and stepped300 untraced frames: `terminal300.png` visibly says CONGRATULATIONS / THANK YOU / FOR PLAYING, RAM mode6/state4. This establishes an artificial terminal-screen visit, not a naturally defeated last boss or complete credits sequence. terminal.py's20-frame traced continuation timed out; terminal-capture.py resumed its durable snapshot for2-frame loop and independently replayed only10 traced entry frames from clean initializer. Exact contexts/trace summaries retained. Original milestones process exited143 during terminal attempt before save; no state evidence was inferred from that incomplete branch. No ROM writes or register edits were used.

Remaining broad-play questions: boss encounters and shop/news systems not yet visited; RAM contract needed rather than arbitrary actor injection. $D9C1 initializes actor parallel arrays (type$0300,X; coordinates$0320,X/$0340,X etc), while $D9B3 indexes stage pointer words at$BCD5 after bank$0C selection. Establish object-stream/position/encounter contracts from these consumers and saved stage snapshots before targeted boss/shop transition. Do not repeat long intro or stage banner waits.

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

## Round05 redirect

See analysis/redirect/round05-20261127e/rejection-review.md and residual-ledger.json. Primary neighbor/consumer and word-match review retains15 exact ambiguous bytes, no structural proposal. Five single60 bytes have no independent ownership contract; binaryFFF0..FFF9 has suggestive metadata placement but no positive non-code pattern and no coherent whole-range code contract. Legal decoding, missing execution and absence of reader were not treated as classification proofs. Coordinator review required before candidate terminal incomplete stopping decision. Future discriminators are precise selected physical entry/literal consumer or independently constrained trailer representation/copy contract, not arbitrary state search.
