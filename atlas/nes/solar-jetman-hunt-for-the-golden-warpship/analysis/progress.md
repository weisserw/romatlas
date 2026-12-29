# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized workspace, no checkpoint or prior leads. Baseline pending.

Baseline verified against workspace SHA-256, map df774483bd727f2d49caa232ef2299afc2ca16c016cfe7107b6bf81fce7070db. Solar Jetman, NES mapper 7. First tracing trial timed out (250 frames/90 s), switching to short trace windows with reproducible untraced transitions.

Static and emulator candidate review underway. [Routes](d1/runs.py) include normal flight and password edit plus assisted shop, later terrain, bonus, shooter, Game Over, ending and credits. AxROM windows 0–7 map effective PRG slots 4w through 4w+3. Main state selectors $3B/$3F and NMI vector $050A underpin the reconstructed call graph. [CFG](d1/cfg.py) and [review](d1/review.py) cover switch barriers, references and snapshots of residual patterns. No incoming lead IDs.

## Pass 001 — disassembly handoff, incomplete
[Internal map](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json). map.validate passed. The checkpoint validated, generated and rebuilt byte-identically. ROM SHA-256 77a878028b7e11fadfb1f76899c8e64022783784092eb0e651f6369121741efe, checkpoint SHA-256 2a4c3cc2183f54a03fec02bbbd00a2726291b8a30295539a1bf7b48cef1b4180.

[Investigation](investigation.md) provides bank contracts and residuals, [candidate review](d1/annotation.log) documents references, [scenarios](scenarios.json) provide snapshots, edits and gains. Normal Start/Continue, landing, pause and flight plus assisted late terrain, shop, timed course, final shooter, Game Over, ending and credits. 8,399 distinct sampled ROM starts including 5,842 with natural evidence. No incoming lead IDs. [Toolkit issues](toolkit-issues.md) has one confirmed NES input documentation/API discrepancy with workaround, no blockers. Classification annotations only so far. Commentary and editorial review pending. Redirect should assess the W1..7:$FFE9 three-byte post-switch slots and W4:$8056 isolated RTS. No terminal exhaustion claimed.

ROM classification: 99.99% (262138 / 262160 bytes classified; 22 bytes unknown).

1470 regions with evidence, 46 labels. 57760 code, 204378 data including 2961 Text and 6592 Padding. 17338 map bytes marked Observed.

| PRG 8K | Code | All data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 7683 | 509 | 8192 | 0 |
| 1 | 7563 | 629 | 8192 | 0 |
| 2 | 7288 | 904 | 8192 | 0 |
| 3 | 2155 | 6037 | 8192 | 0 |
| 4 | 5890 | 2302 | 8192 | 0 |
| 5 | 80 | 8112 | 8192 | 0 |
| 6 | 244 | 7948 | 8192 | 0 |
| 7 | 211 | 7978 | 8189 | 3 |
| 8 | 4814 | 3378 | 8192 | 0 |
| 9 | 682 | 7510 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 655 | 7534 | 8189 | 3 |
| 12 | 1713 | 6479 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 74 | 8115 | 8189 | 3 |
| 16 | 1037 | 7154 | 8191 | 1 |
| 17 | 1239 | 6953 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 82 | 8107 | 8189 | 3 |
| 20 | 485 | 7707 | 8192 | 0 |
| 21 | 0 | 8192 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 82 | 8107 | 8189 | 3 |
| 24 | 1918 | 6274 | 8192 | 0 |
| 25 | 756 | 7436 | 8192 | 0 |
| 26 | 0 | 8192 | 8192 | 0 |
| 27 | 441 | 7748 | 8189 | 3 |
| 28 | 3025 | 5167 | 8192 | 0 |
| 29 | 4991 | 3201 | 8192 | 0 |
| 30 | 4558 | 3634 | 8192 | 0 |
| 31 | 94 | 8095 | 8189 | 3 |

## Round 1 — commentary active

Input pass-001, verified byte-identical. Disassembly incomplete. Review all currently classified source.

## Round 1 — commentary handoff

Pass-001 current-source readability complete. [Handoff](handoffs/round-1-commentary.md), [review scope](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json). The configured build matched the original SHA-256 77a878028b7e11fadfb1f76899c8e64022783784092eb0e651f6369121741efe. The map and store still match the frozen pass-001 baseline. All 57,760 code and 204,378 data bytes reviewed. No classified gaps deferred. Whole-ROM classification incomplete with 22 bytes remaining. No incoming lead IDs. [C1-NMI and C1-RTS](../commentary/uncertainties.md) cover all eight unknown slices for redirect. No new toolkit issues beyond [NES-001](toolkit-issues.md). Editorial acceptance pending.

## Round 1 — redirect active

Pass-001 with round 1 commentary. Investigate C1-NMI and C1-RTS.

## Round 1 redirect handoff
Input pass-001 unchanged. [Plan](redirect/r1-switch/plan.md), [results](redirect/r1-switch/review.md), [handoff](handoffs/round-1-redirect.md). Combined switch template evidence supports C1-NMI for independent review, 21 proposed Static code bytes. C1-RTS blocked after selector, stack and analogous return checks. Zero accepted here, 22 still unknown. [Scenarios](scenarios.json) add 576 assisted ROM starts through the final encounter and victory check, total 8,975 sampled, 5,842 natural. No aggregate drops. Same [verification](pass-001-verification.json) and [NES-001](toolkit-issues.md) workaround. 20 GiB free, no scratch files created.

## Round 2 — disassembly active

Input pass-001 and round 1 redirect. Independent assessment of C1-NMI. Reuse gameplay and C1-RTS investigation.

## Pass 002 — disassembly handoff, incomplete

Resumed pass-001. [Internal state](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [verification](pass-002-verification.json). Internal and exported maps validated. Rebuild byte-identical. Map SHA-256 a6b27d7f87e2baeb5a98c36ca2972117fe46d3bb66e303c45daf6fa06b481d38, ROM SHA-256 77a878028b7e11fadfb1f76899c8e64022783784092eb0e651f6369121741efe.

[C1-NMI verified](leads.json) by [independent decoding](d2/check.txt) using [this script](d2/check.py) on pass-001 with --apply. W1–7 map [4w..4w+3]. Physical starts $00FFF9, $017FF9, $01FFF9, $027FF9, $02FFF9, $037FF9 and $03FFF9 each gain three Static Code bytes. Both vectors place a transfer after six bytes of setup, switching to W0. Reset preserves JMP even where execution switches away. Sound likewise preserves JSR after mapping W4. At $FFE9, W0's JMP ($050A) independently places the end at $FFEC. Treating $4C as a marker plus earlier FF fill would leave unexplained the jump opcode exactly at this vector-determined position in an otherwise aligned template. Accept JMP $FFFF as a shadow slot only. $FFFF holds the high IRQ vector byte, varying across copies. No target discovery or execution claim.

C1-RTS remains blocked at file $020066, W4 [16..19] $8056, byte $60. [Prior review](redirect/r1-switch/review.md) and [audit](redirect/r1-switch/audit.txt) show JMP $FFAC at $8053, no stack return here and independent $8057 service. Neither residual epilogue nor spare byte has independent support. Reopen on new entry, redundant epilogue pattern or data use. Reused [scenarios](scenarios.json) through natural flight and assisted late terrain, final encounter, victory check and credits. No new route addresses the residual. No replay. 8,975 distinct sampled ROM starts including 5,842 natural. [NES-001](toolkit-issues.md) remains one confirmed nonblocking input API/documentation bug. No new issues. Full current-source commentary and editorial acceptance pending. 20 GiB free, no scratch used.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

1477 regions with evidence, 53 labels. 57781 code, 204378 data including 2961 Text and 6592 Padding. 17338 map bytes marked Observed.

| PRG 8K | Code | All data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 7683 | 509 | 8192 | 0 |
| 1 | 7563 | 629 | 8192 | 0 |
| 2 | 7288 | 904 | 8192 | 0 |
| 3 | 2155 | 6037 | 8192 | 0 |
| 4 | 5890 | 2302 | 8192 | 0 |
| 5 | 80 | 8112 | 8192 | 0 |
| 6 | 244 | 7948 | 8192 | 0 |
| 7 | 214 | 7978 | 8192 | 0 |
| 8 | 4814 | 3378 | 8192 | 0 |
| 9 | 682 | 7510 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 658 | 7534 | 8192 | 0 |
| 12 | 1713 | 6479 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 77 | 8115 | 8192 | 0 |
| 16 | 1037 | 7154 | 8191 | 1 |
| 17 | 1239 | 6953 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 85 | 8107 | 8192 | 0 |
| 20 | 485 | 7707 | 8192 | 0 |
| 21 | 0 | 8192 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 85 | 8107 | 8192 | 0 |
| 24 | 1918 | 6274 | 8192 | 0 |
| 25 | 756 | 7436 | 8192 | 0 |
| 26 | 0 | 8192 | 8192 | 0 |
| 27 | 444 | 7748 | 8192 | 0 |
| 28 | 3025 | 5167 | 8192 | 0 |
| 29 | 4991 | 3201 | 8192 | 0 |
| 30 | 4558 | 3634 | 8192 | 0 |
| 31 | 97 | 8095 | 8192 | 0 |

## Round 2 — commentary active

Input pass-002 verified. Carry forward round 1 and review C1-NMI changes.

## Round 2 — commentary handoff

Pass-002 map and state unchanged during commentary. [Round 1 preserved](round-1/commentary/), [handoff](handoffs/round-2-commentary.md), [review scope](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/verification.json). Current-source readability complete across 57,781 code and 204,378 classified data bytes. C1-NMI incorporated as Static. Classification incomplete at file $020066 only, C1-RTS. Reused redirect evidence including assisted final encounter, no further gameplay. No new issues beyond [NES-001](toolkit-issues.md). Editorial acceptance pending. 20 GiB free, no scratch.

## Round 2 — redirect active

Input pass-002 with verified round 2 commentary. C1-RTS outstanding.

## Round 2 redirect handoff, incomplete

Pass-002 unchanged. [Plan](redirect/r2-epilogue/plan.md), [rejection review](redirect/r2-epilogue/review.md), [handoff](handoffs/round-2-redirect.md). C1-RTS remains blocked. Split callback references resolve apparent surplus returns in comparable cases. No ready leads, zero proposed or accepted bytes. Sole unknown $020066 W4:$8056, 262,159/262,160 classified. [Verification](pass-002-verification.json) and [gameplay](scenarios.json) reused. No new issues beyond [NES-001](toolkit-issues.md). Coordinator review pending. 20 GiB free, no scratch.

## Round 2 — coordinator rejection decision and final acceptance

I accept the [C1-RTS review](redirect/r2-epilogue/review.md) after inspecting [controls and comparisons](redirect/r2-epilogue/controls.txt), their traversal, the [operand audit](redirect/r1-switch/audit.txt) and LoadPopulation, RestoreActorMask and SoundCallMappedService in the current listing. The dispatcher pushes its own return above the latch save. This explains bypass on that path only. The independently selected next service fixes the upper bound and provides no entry to the preceding byte. Other consecutive returns have split-table or direct anchors. The three call/return examples also have branches to their returns, and W0:$E1C5 has no separator. No parallel template like C1-NMI establishes a static terminator here. A leftover RTS is plausible but indistinguishable from a spare byte. No positive pattern or consumer supports generic data. Forced entry would demonstrate decoding alone. No supported new inference or productive test remains. Accept terminal incomplete classification at pass-002 subject to final editorial and verification gates. No ready leads.

Final editorial acceptance active on pass-002.

## Pass-002 final editorial handoff

[Editorial review](../commentary/progress.md) complete. [Audit](../commentary/audit.json) passed across 1,478 entries and 2,033 reviewed fragments. [Verification](../commentary/verification.json) byte-identical to the input SHA-256. [Reading copy](../commentary/reading-after.asm) refreshed. Corrected the timed population clear and documented split-table return selectors. Classification unchanged at 262,159 of 262,160 bytes. [C1-RTS](redirect/r2-epilogue/review.md) unresolved at $020066. No additional toolkit findings beyond [NES-001](toolkit-issues.md). 20 GiB free, no scratch.

## Terminal handoff — two rounds, ROM incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

Rounding masks [C1-RTS](redirect/r2-epilogue/review.md), W4:$8056 file $020066. No ready [leads](leads.json) after [round 2 redirect](handoffs/round-2-redirect.md) and coordinator rejection review. C1-NMI verified. [Pass-002](../maps/pass-002.json) matches the internal store, current map and frozen commentary map. Both validations passed. [Counts](d2/counts.md) cover 57,781 code bytes and 204,378 data bytes including header. [Scenarios](scenarios.json) sampled 8,975 ROM instruction starts, 5,842 through unassisted routes. Assisted victory check and credits do not establish an ordinary win. [NES-001](toolkit-issues.md) has a working input workaround.

[Current source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [editorial acceptance](../commentary/progress.md), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) ready. [Archive options](../archive-options.json) retain counts, handoffs, investigation plans, decisions and earlier review notes. Only the prior round's duplicate instructions are omitted. The [gameplay record](gameplay.md), [Nintendo Life](https://www.nintendolife.com/games/nes/solar_jetman) and [NesCartDB](https://nescartdb.com/profile/view/2809/solar-jetman-hunt-for-the-golden-warpship) support identification and the 1990 US release year. Month omitted due to conflicting listings. No archive or publication performed.

## Round 3 disassembly — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof. The validated pass-002 physical complement matched decimal [[131174,1]] exactly, within the ten-byte limit. Added only unlabeled Manual Data at file $020066, W4 [16..19] $8056, confidence 0.5, meaning unknown. [C1-RTS](redirect/r2-epilogue/review.md) remains ambiguous between a residual return and a spare byte. No new evidence or gameplay. C1-NMI unchanged.

[Handoff and bank counts](handoffs/round-3-disassembly.md) cover 57,781 code and 204,379 data bytes including the header. Every PRG bank has 8,192 classified and zero unknown. Bank 16 now has 1,037 code and 7,155 data. [Pass-003](../maps/pass-003.json) matches state and current map. Both validations passed and the [rebuild](pass-003-verification.json) is byte-identical. [Scenarios](scenarios.json) unchanged at 8,975 sampled starts including 5,842 unassisted. No new issues beyond [NES-001](toolkit-issues.md). Commentary pending. 20 GiB free, no scratch.

## Round 3 commentary — pass-003

[Commentary handoff](handoffs/round-3-commentary.md) covers the unchanged pass-003 map. [Round 2](round-2/commentary/) preserved. Reconciled region 1478 and its source against C1-RTS, retained all unaffected reviews and checked the full inventory. [Verification](../commentary/verification.json) passed byte-identically. No new leads.

## Round 3 redirect — pass-003

[Closure handoff](handoffs/round-3-redirect.md) confirms 262,160 / 262,160 classified, zero unknown and zero ready leads. Only region 1478 changed coverage by user exception. [C1-RTS](redirect/r2-epilogue/review.md) remains ambiguous. No new research, map edits or replay. Coordinator strict audit pending.

## Round 3 terminal handoff — pass-003 accepted under the one-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural evidence covers 262,159 bytes. The sole exception is decimal [[131174,1]], file $020066 at W4 $8056. The user authorized generic Manual Data with unknown meaning. The [prior review](redirect/r2-epilogue/review.md) still applies. The dispatcher bypasses $60 and the next service has its own entry. Neither a spare byte nor a leftover return is established. No further [ready leads](leads.json) or new execution claims.

The [checkpoint](../maps/pass-003.json), [current map](../maps/current.json), saved state and both frozen commentary inputs match SHA-256 0a2b3b6e2db40eeb4b8dbcc435d08fbf6686e8bb66d5c3e4fa032462a2c30932. Both validations and the [bank counts](handoffs/round-3-disassembly.md) passed. [Checkpoint rebuild](pass-003-verification.json) and [commented source verification](../commentary/verification.json) match the unchanged input SHA-256 77a878028b7e11fadfb1f76899c8e64022783784092eb0e651f6369121741efe. Strict [audit](../commentary/audit.json) and editorial status passed for all 1,478 regions and 2,033 fragments. The [reading copy](../commentary/reading-after.asm) matches the [source](../commentary/source/game.asm). No pending review. [NES-001](toolkit-issues.md) remains nonblocking.

[Archive options](../archive-options.json) preserve the fallback, all handoffs and earlier review notes. Only six duplicate instruction documents are marked for omission. Rechecked the existing game profile against [gameplay](gameplay.md), [Nintendo Life](https://www.nintendolife.com/games/nes/solar_jetman) and [NesCartDB](https://nescartdb.com/profile/view/2809/solar-jetman-hunt-for-the-golden-warpship). Both support the 1990 US release year. No archive, publication or cleanup performed. 20 GiB free, no scratch.
