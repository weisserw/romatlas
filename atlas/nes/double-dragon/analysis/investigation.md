# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 001 disassembly — startup/structural batches

- R1-BOOT: reset vector $FFE8 -> MMC1 reset write -> $FF3D. $0102/$0103 signature $35/$AC on cold startup; warm startup recognizes $AC and replaces with $53, then $E165 checks $0103=$53 and branches to real menu at $E21A. Cold title parks at $E212/$E217 long-delay loop. Primary decoded contracts: round-001/reset-contracts.txt. Controller serial reads demonstrate accepted Start but do not exit this parked cold title in tested budgets. Bounded title-delay edits did not solve it; no repeat needed. Source-backed $E21A initialized menu shortcut succeeded (PC E21A, stack FF at instruction boundary, from initialized cold title). Reachability artificial, all actual fetched code classified Observed with that limitation.
- R1-STATIC: supported fixed vectors and fetched-context roots, branch traversal and directly encoded call targets; exact batch round-001/static-analysis.json. Added 353 static code bytes, stopping conservative bank propagation across calls/stores. Structural inference separate from natural reachability.
- R1-UNIFORM: maximal uniform runs >=32 PRG bytes inspected against nearby pattern, references and existing code. Exact accepted intervals in round-001/uniform-accepted.json. Classified generic Data; no invented fill/table semantics. Strongest competitor is repeated executable opcode stream, but repeated-value pattern in surrounding non-instruction records, exact uniform bounds, and absence of conflicting supported code discriminate generic data. Revisit if later code overlaps.
- R1-CHR: header defines separate 131072-byte CHR ROM image plane region at physical 131088. Not executable PRG; Image classification independent of semantic asset extraction.

Gameplay frontier: main-init-start.ppm verifies city street with active fighters/HUD after artificial menu initialization and real Start. progression.py tests representative city combat then stage/section shortcut using $003D/$003E/$003F and stage initializer $E45F. Stage section counts at $E76F are [2,1,4,4]; stage selector consumers $C991 and $9907 establish separate stage/section fields. Keep results separate from natural reachability.

### Corrected mission initialization contract

Initial stage shortcuts were rejected: $F467 restores saved progression, so patching $003D only repeatedly displayed city. Source player-contracts.txt proves player state at $06AB (player 0) or $06B7 (player 1), twelve bytes mirrored into $003D..$0048. Player 0 save pointers $F496..$F49D are $06AB/$06C3 and $06B7/$06E1; $F44B saves, $F467 restores.

Corrected patch sets $06AB=[stage,section,encounter,7,0,0,4], $003D=[stage,section,encounter], $0033=0, then enters $E45F with stack $FF after one operation boundary. $E45F clears per-level objects, restores saved progression, loads section background and encounter records, initializes HUD/player loop. Four short action sequences right+A, A+B, up, release exercise fetched mechanics in each state; screenshots confirm industrial, forest, hideout and rescue-room visits. Exact recipes progression_corrected.py, actual RPC/CPU-bank contexts direct.jsonl, snapshots/captures initialized-stage-*. Reachability artificial.

Consumer domain proof: $E733..$E76C advances section/stage and compares four section counts [2,1,4,4] at $E76F. $A4AC..$A4C8 advances encounter and compares stage/section count table selected via $A4D2: stage0 [5,2], stage1 [4], stage2 [6,6,6,2], stage3 [6,1,7,1]. Therefore final-fight candidate stage3/section2/encounter6 is in supported selector domain; rescue room stage3/section3 has one encounter. Pointer decoding alone is not used to claim execution.

### Last useful menu alternative

Mode B menu -> six-character selection -> VS -> PLAYER1/CPU duel arena verified visually (mode-b-menu/select/duel/fight.ppm). Exact Select/Start/A press/release route mode_b.py. The VS delay uses the already understood FE2D caller/FE1F nested return contract; mode_b_continue.py validates stack return FE3C then removes inner delay frame and returns via FE5D (artificial). +983 fetched code bytes. Distinct duel HUD/arena/attack/jump handlers exercised; final connected static batch follows these fetched roots. This avoids deferring a directly actionable menu option.

Ending follow-up: ending-attempt.ppm showed Marian moving from bed, so ending_continue.py tested a bounded release-input continuation. It still captured rescue room (ending-continued.ppm), +11 fetched code bytes; no terminal ending/credits claim. Further work should inspect event state and script contracts, not repeat undirected movement.

## Round 001 final verification/accounting

ROM classification: 59.02% (154714 / 262160 bytes classified; 107446 bytes unknown).

| PRG 8 KiB bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 0 | 227 | 7965 |
| 1 | 371 | 141 | 7680 |
| 2 | 0 | 275 | 7917 |
| 3 | 69 | 600 | 7523 |
| 4 | 0 | 32 | 8160 |
| 5 | 1067 | 1224 | 5901 |
| 6 | 0 | 0 | 8192 |
| 7 | 0 | 759 | 7433 |
| 8 | 0 | 36 | 8156 |
| 9 | 753 | 0 | 7439 |
| 10 | 1704 | 0 | 6488 |
| 11 | 1228 | 205 | 6759 |
| 12 | 3557 | 126 | 4509 |
| 13 | 2580 | 73 | 5539 |
| 14 | 3412 | 33 | 4747 |
| 15 | 5128 | 26 | 3038 |

Header16 Data; CHR16×8192 Image, zero unknown. Counts and evidence coverage: round-001/accounting.json; exact residuals: round-001/unknown.json. Final checkpoint map and source byte-identical, internal validation passed; ROM SHA unchanged. Mode B static continuation exhausted its newly supported call graph with 0 additional bytes. Full semantic commentary pending.

Residual reasoning review (pass boundary, not terminal exhaustion): unobserved banked ranges are not declared code or generic data wholesale. Uniform subintervals were independently classified; failure to prove full parser extent does not veto those subintervals. Main alternatives are banked map/encounter/music data and additional handler code; C991/9907 consumers plus domain tables are concrete redirect evidence. Final arena/rescue snapshots establish environments, not boss spawn/ending; A424 event types and 0517/0518 contracts are the specific missing prerequisites. No universal live-caller requirement imposed on static structure. See leads.json for bounded next methods.

## Round 002 — disassembly complete; ROM incomplete

ROM classification: 62.38% (163530 / 262160 bytes classified; 98630 bytes unknown).

Accepted new unique classified bytes8816. Final kinds: Code23162, Data9296, Image131072. Six ready leads verified against primary bytes, independent configured-release instruction decode/effective context, supported writes/callees, consumer fields and explicit code/data barriers. Initial proposal8162 was mechanically valid but its generic geometry premise was locally false: supported AAA0 continuations call B3EC and BA72 inside proposed Data. Retracted generic draft metadata/RPC preserved; balanced RAM-only routines B3EC..B48E (162) and BA72..BAF4 (130) classified Code,941 remaining generic geometry bytes restored. Independent specific geometry fields remain valid. Existing Static ACAC Code2 retyped Data2 and third row byte Data after selector0..2→01/04/02 always-BNE proof. No Observed promotion from static/source evidence.

Beyond proposal:938 Static Code bytes (includes292 retyped geometry bytes) through21 grounded returning-call/new-callee roots, plus8 bounded spawn data bytes D34C..D354. B3EC/BA72 full stack/return endpoints, F44B player-save pointers/finite loops, F483 descriptors, FBF8 bank restore, FC95 PPU-only and helper RAM writes independently inspected. Continuation graph budget not exhausted; unresolved caller suffixes remain unknown at explicit callee-return/bank and indirect-write contracts. AC20 BRK after known always-BNE is a localized barrier, not code evidence. Evidence: round-002/review-checks.json, continuation-proposal.json, geometry-code-*.json, save-progress-decode.json, continuation-acceptance.json. Initial redirect proposals and draft/retracted records preserved.

| PRG 8 KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 227 | 227 | 7965 |
| 1 | 371 | 141 | 512 | 7680 |
| 2 | 0 | 275 | 275 | 7917 |
| 3 | 69 | 600 | 669 | 7523 |
| 4 | 0 | 32 | 32 | 8160 |
| 5 | 1435 | 1262 | 2697 | 5495 |
| 6 | 0 | 0 | 0 | 8192 |
| 7 | 0 | 759 | 759 | 7433 |
| 8 | 0 | 36 | 36 | 8156 |
| 9 | 860 | 0 | 860 | 7332 |
| 10 | 1736 | 0 | 1736 | 6456 |
| 11 | 2508 | 2081 | 4589 | 3603 |
| 12 | 3772 | 2063 | 5835 | 2357 |
| 13 | 2703 | 1135 | 3838 | 4354 |
| 14 | 4350 | 643 | 4993 | 3199 |
| 15 | 5358 | 26 | 5384 | 2808 |

Header16 Data; CHR16 banks each8192 Image/0 Unknown. Accounting sums unique physical bytes; all163530 classified bytes have evidence. Exact residual complement round-002/unknown.json; raw source fallback does not count. No new runtime execution this pass; previous round001 union7862 ROM starts/15984 fetched instruction bytes retained separately (6.10% image). Redirect ending fetches remain separate artificial evidence, not newly replayed or natural victory. Broad missions, ModeB, boss entry and terminal cinematic already visited with durable recipes; no unchanged gameplay repeated.

State saved, maps/current.json exported, internal/stock map validation passes. Fresh checkpoint maps/round-002-disassembly-final.json / generated/round-002-disassembly-final; byte-identical verification analysis/round-002-disassembly-final-verification.json. Map SHA8c6a032257bd5c0abf6b70568c93358baf0b37de63a98ab2b21509695878eba4. Input ROM unchanged. Existing commentary/ remains preserved and is now stale for changed/new classification; full current-source commentary carryover required next, final editorial audit pending.

Stopping boundary is nonterminal easy-gain exhaustion for the supported partial graph. Remaining concrete callee/return/bank contracts (geometry BB8B/BD0E/AA2B, actor8AA6/919B, transition C6E4 and bank-switch suffix) need connected redirect research; R2-CALLEE-RETURN/R2-DATA-BOUNDARIES preserve recipes. Not every residual range or game route exhausted. No whole-ROM completion or fidelity compatibility claim.

No new toolkit issues. Existing NES-001 confirmed input documentation/schema bug and NES-002 missing RAM-preserving soft reset remain nonblocking; analysis/toolkit-issues.md preserved. No ROM/toolkit edits, source overwrite, cleanup, archive or publish. Compact handoff handoffs/round-002-disassembly.md.

## Round 002 redirect — coherent ready structural batch

See handoffs/round-002-redirect.md and redirect/r002-a/findings.md for primary contracts and corrections. All47 existing JSR-return frontier contexts plus6 direct callee roots closed; connected bank9 interaction/collision/reaction, score/experience and switched geometry helpers followed in this same redirect. Exact presentation streams, palette full-container/field-width proof, text records and generic pose/contact data independently pursued. Final union16420 Unknown candidates2829Code/13591Data,0accepted. Current exact residual98630/268bank-split ranges in r002-a/unknown-ledger.json; postproposal82210 only ifallaccepted.

New alias method: upperFFE8 underMMC1mode2 makes repeated footerINCFFEB switchfixedlast andhandoffknownresetFFEB. One narrow artificial bank1 fetch confirmsmechanics; Static21Code42Data proposed across7identicalfooters,105NOPs leftunknown under specific padding/slide ambiguity. Natural lowerBFE8/bootstrap and originalwarmreset route unresolved; NES-002 unchanged. Presentation/table and contact-data preliminary localized Code conflicts preserved/corrected. No map/source/ROM changes; frozen hashes unchanged. Ready next independent disassembly, not terminalexhaustion; finaleditorialgatepending.

## Round 003 — disassembly complete; ROM incomplete

ROM classification: 68.64% (179950 / 262160 bytes classified; 82210 bytes unknown).

Accepted16420 unique Unknown bytes =2829 Static Code +13591 Static Data, with metadata-only D350 four-byte activation-delay correction. Final Code25991/Data22887/Image131072; all179950 classified bytes have evidence. Independent per-lead review in round-003/review.md; fresh configured decode1365 flow instructions and7 footer instructions/physical contexts, exact claim-byte identity and independent presentation/text/palette reconstruction in review-checks.json. Generic pose/contact containers accepted with exact neighboring code boundaries after fullhex and consumer inspection; prior geometry and bank9 JMP boundary corrections preserved. No new counterexample/retraction this pass. Unsupported105footerNOP bytes remain unknown. Narrow alias/reset preconditions and artificial-probe provenance remain explicit.

Connected batch exceeds original helper/return lead limits: all53 roots reviewed, including47 prior source-frontier contexts, switched geometry/terrain returns, contact/reaction/score/experience and audio RAM helper dependency. Fresh continuation check round-003/frontier-check.json inspected304 direct edges from new flow: all resolve accepted Code; no remaining classified JSR unknown-return frontier. No new arbitrary static scan, unchanged gameplay replay or new runtime execution. Broad four-mission/ModeB/boss-entry/artificial-terminal routes remain preserved; natural victory unresolved.

| PRG 8 KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 227 | 227 | 7965 |
| 1 | 374 | 147 | 521 | 7671 |
| 2 | 0 | 275 | 275 | 7917 |
| 3 | 245 | 606 | 851 | 7341 |
| 4 | 0 | 2178 | 2178 | 6014 |
| 5 | 1472 | 5920 | 7392 | 800 |
| 6 | 0 | 0 | 0 | 8192 |
| 7 | 3 | 765 | 768 | 7424 |
| 8 | 0 | 36 | 36 | 8156 |
| 9 | 1578 | 3965 | 5543 | 2649 |
| 10 | 1752 | 0 | 1752 | 6440 |
| 11 | 3321 | 3503 | 6824 | 1368 |
| 12 | 3928 | 2065 | 5993 | 2199 |
| 13 | 2804 | 1157 | 3961 | 4231 |
| 14 | 4558 | 655 | 5213 | 2979 |
| 15 | 5956 | 1372 | 7328 | 864 |

Header16 Data; CHR16x8192 Image/zeroUnknown. Exact physical complement round-003/unknown.json; accounting round-003/accounting.json, unique counts include header and allCHR. Execution separate: prior round0017862 ROM starts/15984 fetched instruction bytes, redirect artificial terminal/footer observations retain separate traces and limitations; no Static promotion to Observed.

State saved/exported maps/current.json, internal and stock map validation pass. Fresh maps/round-003-disassembly-final.json and generated/round-003-disassembly-final, byte-identical analysis/round-003-disassembly-final-verification.json. Map SHAcab91c928774d2e7711ce25323e935017e88540d2d49a9aeac6c214c7bbffd5d. Input/game.nes unchanged; accepted commentary/source untouched for next full-current-source carryover. Readability now needs changed/new scope review; final editorial audit pending. No full ROM or hardware/game compatibility claim.

Single-pass easy-gain frontier exhausted, nonterminal. Remaining audio/sprite/terrain mixed containers need independently grounded entries, bounds and local conflict review;105footerNOP bytes need padding/entry/layout evidence; lowerBFE8 natural bootstrap/warmreset cannot reuse upperalias proof or cold reset. These are concrete redirect research prerequisites, not requirements for semantic recovery/live readers. New coherent data accepted now. No task interruption claimed as completion and no terminal rejection review claimed.

Ten ready R2 leadIDs consumed/verified with histories retained in leads.json; next full current-source commentary then redirect. No new toolkit issues; persistent NES-001 confirmed documentation/schema bug and NES-002 missing RAM-preserving soft reset remain nonblocking, analysis/toolkit-issues.md preserved. No ROM/toolkit edits, deletion/cleanup, archive or publish. Compact handoff handoffs/round-003-disassembly.md.

## ROUND004 disassembly complete; ROM incomplete

ROM classification: 99.96% (262053 / 262160 bytes classified; 107 bytes unknown).

Accepted82103 unique Unknown bytes:7068 Static Code/75035 Static Data. Final Code33059/Data97922/Image131072; every classified byte has evidence. Independent review round-004/review.md, fresh configured decode3336views,887graphics groups,43requests/42unique audioheaders,25dispatch tables/86actionrecords,672direct edges with no remaining Unknown target. Boundary/primary-byte checks round-004/data-boundary-checks.json; all14181 prior regions and accepted commentary retained unchanged. No new Observed execution or natural-entry promotion.

Graphics/terrain/audio generic containers accepted after actual role/consumer, full literal-gap and neighboring boundary review; invalid pose selection/terrain7DCC exclude universal schemas, not generic non-code. Terrain191Code bytes split out. Effects0003 are RAM instrument references; pitchlow65/high64. PropD8F4/D920/D94C eight-word endpoints retained. BBBEinitializer58bytes structurally accepted with EC18midinstruction/BRK and unresolved ordinary return explicitly preserved. Connected handlers, arithmetic/controller/PPU/reset services and associated parameters reviewed together, beyond original lead bounds.

| PRG8KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 565 | 7612 | 8177 | 15 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 245 | 7932 | 8177 | 15 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 1959 | 6218 | 8177 | 15 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 3 | 8174 | 8177 | 15 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1578 | 6599 | 8177 | 15 |
| 10 | 1848 | 6344 | 8192 | 0 |
| 11 | 3367 | 4810 | 8177 | 15 |
| 12 | 4843 | 3349 | 8192 | 0 |
| 13 | 5238 | 2939 | 8177 | 15 |
| 14 | 6910 | 1280 | 8190 | 2 |
| 15 | 6503 | 1689 | 8192 | 0 |

Header16Data; CHR131072Image/zeroUnknown. Counts round-004/accounting.json and exact residual round-004/unknown.json. Seven15byteEA tails at003FFB/007FFB/00BFFB/00FFFB/013FFB/017FFB/01BFFB retain padding/lower-alias-slide ambiguity; isolatedRTS01C91F/01D0DB lack supported entry/role. No forced100%; no terminal exhaustion claim. Remaining recipes require discriminating boundary/entry/layout evidence or localized independent inference; unchanged artificial replay cannot distinguish roles.

State saved/exported and validated; fresh maps/round-004-disassembly-final.json, generated/round-004-disassembly-final and analysis/round-004-disassembly-final-verification.json verify byte-identical rebuilding. Map SHA359774feb6e19228233c9632dfa7631df0de0eeb6cfded2d0091a81ede5f27ec. ROM and prior commentary/source unchanged. Full current-source commentary now required; final editorial audit pending. No hardware/game compatibility or natural victory/warm-reset claim.

Broad four-mission/ModeB/boss/artificial-terminal scenarios already visited; no unchanged replay and no new runtime. Single disassembly easy-gain pass complete, nonterminal; sixR3leads verified with histories preserved. Next sequential commentary then redirect. No new toolkit issues; persistent NES-001 bug/NES-002 missing soft reset remain nonblocking, analysis/toolkit-issues.md preserved. No toolkit/ROM edits, deletion/cleanup, archive, publication or internal-state sharing.

## ROUND005 disassembly — pass complete, ROM incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounded100.00% does not establish completion: exact2Unknown remain at01C91F/01D0DB. Accepted105StaticCode from R4-LOWER-VECTOR-SLIDES, final Code33164/Data97922/Image131072. Every classified byte has evidence. Independent primary review [round-005/review.md](round-005/review.md); configured fresh decode105NOP instructions plus7prefix views and RPC validation in round-005/rpc.jsonl. Encoded mode2 upper vectors BFE8 enter fixed-low physical003FF8 INC FFEB; reset retains selector while changing to fixed-last mode, so lower successor BFEB selects bankn's15NOP fragment. Preserve natural-selection/downstream-success uncertainty. Stop BFFA before existing hardware-vectorData; no recursive reinterpretation. Appended7lowerprefix views retaining all prior upperviews/evidence and every other prior region unchanged. No new runtime or Observed promotion.

| PRG8KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 580 | 7612 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 260 | 7932 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 1974 | 6218 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 18 | 8174 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1593 | 6599 | 8192 | 0 |
| 10 | 1848 | 6344 | 8192 | 0 |
| 11 | 3382 | 4810 | 8192 | 0 |
| 12 | 4843 | 3349 | 8192 | 0 |
| 13 | 5253 | 2939 | 8192 | 0 |
| 14 | 6910 | 1280 | 8190 | 2 |
| 15 | 6503 | 1689 | 8192 | 0 |

Header16Data, CHR131072Image; exact accounting round-005/accounting.json. Isolated RTS remain materially ambiguous after primary neighbor/dispatch/direct-entry/pointer review in redirect/r004-a/findings.md and isolated-entries.json; negative references are not Data proof, single legal decode not Code proof. No supported connected continuation withheld. Broad fourmission/ModeB/boss/artificialterminal histories reused without unchanged gameplay or speculative RAM replay. Nonterminal singlepass handoff: next full current-source commentary then actual-residual redirect. Final editorial audit pending; no wholeROM/fullcompatibility claim.

State saved/exported/validated; fresh checkpoint maps/round-005-disassembly-final.json and generated/round-005-disassembly-final verified byte-identical by analysis/round-005-disassembly-final-verification.json. Map SHAcf6898f5eacdbf4ff78014d80baab20bd0386855cedb37eb4b42f78499309d47. ROM and all prior source/commentary/accepted verification unchanged. Following commentary must update footer unknown comments/lower entry explanations and stale audio-dispatch sentence game.asm:8105 (accepted22word table extent already bounded); no source edits in this phase.

No new toolkit issues; persistent [toolkit-issues.md](toolkit-issues.md) NES-001/NES-002 remain nonblocking. Disk28GiB free atstart, small evidence/no cleanup; no ROM/toolkit edits, deletion/archive/publication or sharing internal evidence. Classification and execution/readability/editorial completion remain separate.

## ROUND006 disassembly — explicit user-directed residual fallback

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is map coverage under the explicit user fallback authorization: 262158 previously evidence-backed structural bytes plus 2 Manual generic Data bytes. It is not proof that all bytes have evidence-backed roles. Exact current physical complement was verified FIRST as offset117023 ($01C91F) length1 and119003 ($01D0DB) length1, both bank14, before mutation; total2 meets user limit<=10. Evidence: round-006/exact-input-complement.json. Only these residuals were annotated through supported map.annotate, Manual provenance, generic Data, meaning unknown; no new semantic labels or execution claims. Both bytes remain mechanically $60 with prior redundant RTS Code versus literal/padding Data ambiguity unresolved. Explicit user direction, not newly proven non-code, supplies fallback authority. Prior bounded inspection and rejection rationale remain at redirect/r005-a/rejection-review.md and prior-final-handoff.md in round-006.

Code33164/Data97924/Image131072; Header16Data, CHR131072Image. All old regions unchanged; added two regions only. State saved, map exported, supported validation passed; unique fresh checkpoint maps/round-006-disassembly-fallback-final.json, generated/round-006-disassembly-fallback-final, byte-identical verification analysis/round-006-disassembly-fallback-final-verification.json. Current map/state/checkpoint SHA 7d5c563be56ba63060dbf0c0e413ce6f948be63f6943432f005d645a81404863. ROM identity unchanged, prior commentary/source unchanged. Exact accounting and RPC: round-006/accounting.json, round-006/rpc.jsonl.

| PRG8KiB bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 580 | 7612 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 260 | 7932 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 1974 | 6218 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 18 | 8174 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 1593 | 6599 | 8192 | 0 |
| 10 | 1848 | 6344 | 8192 | 0 |
| 11 | 3382 | 4810 | 8192 | 0 |
| 12 | 4843 | 3349 | 8192 | 0 |
| 13 | 5253 | 2939 | 8192 | 0 |
| 14 | 6910 | 1282 | 8192 | 0 |
| 15 | 6503 | 1689 | 8192 | 0 |

Consumed explicit residual fallback authorization only; no research leads produced, no new runtime, gameplay or open-ended research. No new toolkit issues; persistent NES-001 confirmed bug/NES-002 missing soft-reset remain nonblocking (toolkit-issues.md). Disk28GiB free at start,27GiB at handoff; small added artifacts, no cleanup/deletion. No ROM/toolkit changes, archive/publication or internal-data sharing. Disassembly phase complete; next separate commentary reconciles changed annotations/coverage metadata and carries sound existing review credit. Final review remains separate and was not run here. Historical terminal-incomplete conclusions are preserved as historical judgments before the explicit fallback, not silently recharacterized as proven Data.
