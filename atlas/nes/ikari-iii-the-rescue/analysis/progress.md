# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no baseline or incoming leads. Separate disassembly worker starts here.

## Round 1 disassembly — incomplete, pass-001

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

953 regions with evidence, 27 labels. Sampled execution covers 4580 unique ROM instruction starts, 9583 bytes. Static-only code 26735 bytes.

| 8 KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 1766 | 6426 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 891 | 7301 | 0 |
| PRG 3 | 2070 | 6121 | 1 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 98 | 8093 | 1 |
| PRG 8 | 5344 | 2848 | 0 |
| PRG 9 | 5987 | 2201 | 4 |
| PRG 10 | 774 | 7418 | 0 |
| PRG 11 | 2727 | 5464 | 1 |
| PRG 12 | 2179 | 6013 | 0 |
| PRG 13 | 2727 | 5464 | 1 |
| PRG 14 | 7634 | 558 | 0 |
| PRG 15 | 4121 | 4071 | 0 |
| CHR 0–15 each | 0 | 8192 | 0 |
| Total | 36318 | 225834 | 8 |

Unknown file offsets in hex are 07889, 0FE0C, 1307B, 1307C, 1307D, 13BC6, 17889, 1B889.

Baseline and pass-001 rebuilt byte-identically against unchanged input. See [baseline](baseline-verification.json), [checkpoint](pass-001-verification.json), [map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). map.validate succeeded. state.json saved and maps/current.json exported, identical map SHA256 ceba5fb74e2222d02e7b3e718f13a858a4e079fa214ba8380b54cbbc3e2519ed. No incoming lead IDs or prior rejections. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial review pending.

Evidence and reproduction

- [Scenarios](scenarios.json) records independent routes from power or a named step's end, with RAM patches in decimal values at hex addresses before the first step. In play1.py each token holds listed port 1 buttons for N frames, all unlisted released including after restore. 95M ticks and 120 s per step. Trace enabled for nonzero fetch windows only, zero detail retention by design, no aggregate losses. Startup timeout preserved separately. Traces under ../traces include effective banks, accepted PC coverage, contexts and RAM. New PC counts follow scenario file order. Natural jungle tank and foot combat added substantial evidence, then sampled distinct levels via the initializer. Failed pre-init patches were overwritten. The first final transition reset because bank 6 at $8000 tests $DE. Clearing it let scene initialization at $8052 choose $12 via $8078 indexed by stage 5. Sunset and news scenes followed. The airplane encounter added zero unique starts. Further ordinary repetition unlikely to resolve the residuals. Boss defeat and full credits unverified.
- [Static traversal](class1.py), [dispatcher checks](tables1.py), [annotation recipes](save1.py) are historical clean-state scripts. Do not rerun over saved state. MMC1 fixed C000 pair 14/15, low pair 2n,2n+1 after serial selection at C1EE. Observed views use matching contextual roots and accepted instruction offsets. Static fixed views leave incidental low pair unknown. Reset/NMI/IRQ vectors at 2000A give C000/C048/C0C4. Static discovery from these stops early at mapper/call boundaries. Continued from evidence-backed entries with direct control flow, explicit selected bank calls and bank 1 gameplay services. C0C5 pulls the JSR address and jumps through doubled-index inline words. Checked LE runs against handler bodies, adjacent controls, state loads and code boundaries, including the 74-entry run at 11012 ending at BD 80 04 and 45 entries at 1DA03 before the bank wrapper. Audio $834B masks to 16 even offsets and jumps via $F6. No instruction overlap or suspicious unofficial chain in accepted traversal.
- Duplicate suffixes judged by same-slot RAM field accesses, control flow and returns, including surviving instruction sequences in partial copies. Static bodies without observed entries include 00492 channel flag merge, 1C42A stage/button gate, 1C54D decimal queue and high nibble writer, 1CE83 player reset with caller unwind, 1DEE6 object state assignment. No assertion of intended selection. Generic data after reference and boundary review includes repeating audio streams, sprite coordinates, tile rows, scene commands and interleaved small control tables. [Sequence screening](scan1.py) exposed copied routines even in bank tails. FF runs may include sample padding. CHR classified as physical pattern backing by header, no claim of individual tile use. Review generic spans independently for hidden code during redirect if contradictory evidence emerges.
- Redirect questions in physical hex. 07889,17889,1B889 are RTS-shaped bytes after JMP C1D3 before indexed data at B87A. Compare alternate handler exits and any indirect selectors for B879, since duplication alone preserves ambiguity. 1307B..D encodes JMP B08B to the same state update taken by the following conditional branch. Test dispatch index and alternate entry contract in bank 4 ($8000 pair 8/9) before inferring a trampoline from legal bytes. 0FE0C and 13BC6 are at suffix seams matching an operand in bank 1, respectively 07E0C and 07BC6. Check physical overwritten prefix versus truncated code residue and adjacent record endpoints before assigning a role. Complete matching instructions on the suffix side already mapped. No live selection assumed.
Selected local frame evidence is in ../traces/screens1/ by step name.

## Round 1 — commentary active

Input pass-001 verified, eight unknown bytes. No incoming lead IDs.

## Round 1 — commentary handoff

Verified input pass-001, same structural checkpoint out. Prepared once and completed current-source readability across 959 regions, 16,473 instructions and all data and unknown boundaries. All review entries and 1,379 split unit records reviewed, with 1,005 named groups. No classified ranges deferred. See [commentary progress](../commentary/progress.md), [reading copy](../commentary/reading-after.asm) and [byte-identical verification](commentary1-verification.json). Editorial audit pending. No incoming or new formal lead IDs.

Redirect should examine [six physical intervals and mapping constraints](../commentary/uncertainties.md). In particular DispatchSummonerVectors slots 6 and 7 flank the possible jump, and the copied projectile check in pair 4 would call data at $B596. The surviving action rows may constrain the overwrite boundary. Actor names and stream boundaries remain partly mechanical. Classification unchanged at 262,152 of 262,160 bytes.

## Round 1 — redirect active

Input pass-001 and commentary round 1, no incoming IDs. Review the six intervals and progression evidence.

## Round 1 redirect handoff — r1

[Review and exact ledger](redirect/r1/review.md), [audit](redirect/r1/audit.txt), [leads](leads.json), [routes](scenarios.json). Input and output pass-001, map/state SHA256 ceba5fb74e2222d02e7b3e718f13a858a4e079fa214ba8380b54cbbc3e2519ed. Prior commentary verification byte-identical. 262152/262160, eight unknown unchanged. Ready R1-layout 0FE0C and R1-action 13BC6 detached operands via independent plane and row endpoints. R1-phase 1307B–D supported shared phase target. Five proposed bytes, zero accepted. R1-staff clarifies 20 existing credit lines. R1-return blocked at 07889,17889,1B889. No caller or distinct contract differentiates isolated returns from residue. Pair 4 copied calls would enter burst data, no valid transfer inferred.

Corrected historical neutral input attribution. Real Start and infantry, patched later stages, weakened final boss defeat, staff and final line, reset to opening. 1348 new sampled starts all previously classified. [Toolkit issues](toolkit-issues.md) one missing feature NES-001, no blockers. Use emulator.input port 1 with buttons array. Next phase independently review combined batch.

## Round 2 — disassembly active

Input pass-001 and redirect r1. Verify R1-layout, R1-action, R1-phase and R1-staff. R1-return deferred for review. Use corrected NES port and buttons array.

## Round 2 disassembly — pass-002 incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

958 regions with evidence, 32 labels. Pass-001 Observed annotations cover 4580 unique ROM instruction starts, 9583 bytes. Static-provenance code 26738 bytes.

| 8 KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 1766 | 6426 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 891 | 7301 | 0 |
| PRG 3 | 2070 | 6121 | 1 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 98 | 8094 | 0 |
| PRG 8 | 5344 | 2848 | 0 |
| PRG 9 | 5990 | 2202 | 0 |
| PRG 10 | 774 | 7418 | 0 |
| PRG 11 | 2727 | 5464 | 1 |
| PRG 12 | 2179 | 6013 | 0 |
| PRG 13 | 2727 | 5464 | 1 |
| PRG 14 | 7634 | 558 | 0 |
| PRG 15 | 4121 | 4071 | 0 |
| CHR 0–15 each | 0 | 8192 | 0 |
| Total | 36321 | 225836 | 3 |

Unknown file offsets in hex are 07889, 17889, 1B889.

Input pass-001. [Bank-aware checks and annotations](pass2.py), [redirect evidence](redirect/r1/review.md), [ledger](leads.json). Five bytes added with Static provenance, confidence field 1.0 for structure. Retain accepted results unless contradictory evidence emerges.

- R1-layout — Verified Static data $0FE0C [6,7,14,15]. Stage 3 selects pair 3, $B9FC plus four Y-indexed pages ends at $BDFC. First of 516 bytes matching $07E0C, with preceding BCC absent. Alternative NOP consumes the first saturation load.
- R1-action — Verified Static data $13BC6 [8,9,14,15]. Four low behaviors use 16n−n plus lower pattern. Eight 15-byte rows at $BB3E/$BB7A end at $BBB6. First of 1098 bytes matching $07BC6 lacks preceding shot Y opcode and low operand. ASL would swallow CLC and shift unrelated probe X. No universal exclusion of an out-of-range read.
- R1-phase — Verified Static code [$1307B,$1307E) [8,9,14,15]. Slots 6 and 7 at $B03E and $B06E both branch on actor X position below $28 to $B08B. JMP fits exactly after RTS, preserves actor index X and the caller stack after $C0C5 pops the inline return. Destination assigns phase 8 and returns. No actual entry established.
- R1-staff — Verified Static directory and Text [$1A8E7,$1AA35) [12,13,14,15] and identical [$168E7,$16A35) [10,11,14,15]. $85C7 in pair 6 reads 20 indexed LE pointers then zero. Each X,Y and glyph record ends with FF immediately before next record or status code. Saved artificial lastline RAM $078F=20. No selection claim for pair 5.
- R1-return — Blocked at $B879 in [2,3,14,15], [10,11,14,15], [12,13,14,15]. JMP RequestSound handles both choices, reaction array begins at $B87A. The isolated $60 could be an orphan return or residual data. Identical copies preserve this ambiguity. Reopen only with a distinct control path, variant or independent exit contract.

Reused [corrected scenarios](scenarios.json) through later stages, artificial boss defeat and staff roll. Port 1 with buttons array. Redirect sampled 1348 additional starts already classified, 5928 cumulative. No new execution this pass. Repeating gameplay or forcing an RTS would not discriminate the remaining candidates.

map.validate passed, analysis/state.json and maps/current.json match [pass-002](../maps/pass-002.json) SHA256 c1c1d9dd56a1eeda4e0b9fb40b0a32f3b33146b820e092b9013293c9821ef227. [Generated assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json). [Toolkit report](toolkit-issues.md) NES-001 input validation/documentation missing feature, workaround established, no blockers. Commentary should review the new jump, detached operands and both staff copies before redirect reconsiders the three unresolved returns.

## Round 2 — commentary active

Input pass-002. Preserve round 1 commentary before carrying review forward. Four verified leads, R1-return unresolved.

## Round 2 — commentary handoff

Pass-002, 36,321 code and 225,836 data bytes, three unknown. [Round 1 preserved](round-1/commentary/progress.md). [Current review](../commentary/progress.md) covers all 961 regions and 1,383 unit records. Updated phase exit, detached operands, maneuver rows, both staff directories and input handling. [Byte-identical verification](commentary2-verification.json) passed and [reading copy](../commentary/reading-after.asm) refreshed. No readability gaps. Editorial audit pending.

Redirect retains [R1-return](../commentary/uncertainties.md) at physical $07889, $17889 and $1B889. Neither shared placement nor existing exits distinguish unused RTS from residue. No new candidate. [NES-001](toolkit-issues.md) workaround remains applicable.

## Round 2 — redirect active

Pass-002 plus commentary 2. Reassess R1-return against the structural standard including comparable tail exits and independent table limits.

## Round 2 redirect handoff

Pass-002 and commentary 2 unchanged. [R2 controls and review](redirect/r2/review.md) reopen [R1-return](leads.json) for independent disassembly review, 3 proposed Static code bytes, 0 accepted. Exact unknowns 07889, 17889, 1B889 at B879 in [2,3,14,15], [10,11,14,15], [12,13,14,15]. Repeated alternate sound exits and absence of comparable isolated data prefixes jointly favor detached RTS. All accepted controls have alternate entries, so assess residue carefully. No entry claim. [Map check](redirect/r2/result.txt) confirms 36321 code, 225836 data, 3 unknown. [Byte-identical source](commentary2-verification.json), [progression](scenarios.json) through staff and restart reused. [NES-001](toolkit-issues.md) missing input validation and documentation, workaround available, no blocker.

## Round 3 — disassembly active

Pass-002, R1-return reopened by r2 packing and sound-exit controls. Independent review required.

## Round 3 disassembly — pass-003, structural coverage complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 1766 | 6426 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 891 | 7301 | 0 |
| PRG 3 | 2071 | 6121 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 98 | 8094 | 0 |
| PRG 8 | 5344 | 2848 | 0 |
| PRG 9 | 5990 | 2202 | 0 |
| PRG 10 | 774 | 7418 | 0 |
| PRG 11 | 2728 | 5464 | 0 |
| PRG 12 | 2179 | 6013 | 0 |
| PRG 13 | 2728 | 5464 | 0 |
| PRG 14 | 7634 | 558 | 0 |
| PRG 15 | 4121 | 4071 | 0 |
| CHR 0–15 each | 0 | 8192 | 0 |
| Total | 36324 | 225836 | 0 |

All 961 regions annotated, 35 labels. 26741 Static code bytes, 9583 Observed bytes (4580 starts). [Corrected scenarios](scenarios.json) sampled 5928 cumulative starts through artificial boss defeat, staff and restart including previously classified code. No new execution. The remaining question concerned physical packing. Replaying contacts or forcing a return cannot discriminate a detached exit from data.

R1-return verified as Static code, confidence 0.9. Input pass-002. File [07889,0788A), [17889,1788A), [1B889,1B88A) hex at B879, MMC1 [2,3,14,15], [10,11,14,15], [12,13,14,15]. Copies agree from B527 through BFFF and constitute one inference. [Redirect checks](redirect/r2/review.md) reproduced exactly. [Independent toolkit decode](pass3.py) and [results](pass3-check.txt) use pass-002 instruction boundaries. Run python3 analysis/pass3.py without --apply for checks only.

- The earlier rejection correctly rules out fallthrough. Both impact choices converge at B876, like the B50A jump without a trailing RTS. RequestSound restores the pair and returns directly. PlayerHitsPartner calls HitPlayer and the damage helper balances its stack, leaving a caller return available for a separate short exit. Neither entry nor use of the detached RTS is established. All ten accepted RTS after 48 JMP C1D3 sites have skips, including 13459 to 13474 before indexed data. Both JSR C1D3 / RTS examples also have skips. These support the exact exit sequence and caution against assuming a required epilogue.
- ROL and AND #1 select 06 or 04 at B87A. Partner filtering reads B87C using player state before pickup code B88C. There is no preceding reaction slot. Of 164 JMP/RTS boundaries, 141 have a direct base at the next byte. Restricting to absolute indexed LDA in the preceding 128 bytes gives 99 immediately adjacent bases including 48 odd addresses. Only these copies have that load addressing the second byte with no direct reference to the first. This argues against both alignment and an isolated scalar. Counts include duplicates and measure operand layout only.
- Unlike the operand remnants from pass-002, this lies inside an uninterrupted shared block with neither a truncation boundary nor fill. Incidental data would require an exceptional prefix and precisely the opcode completing a recurrent sound exit at a stack-compatible location. Together the independent lookup bounds, packing and exit form favor detached code sufficiently despite absence of a demonstrated skip. No original source history presumed. Revisit if a competing data consumer or conflicting layout appears.

[Lead ledger](leads.json). map.validate passed. State and current export match [pass-003](../maps/pass-003.json) SHA256 a2ce917a82503f3db5e916d4334aaeba55948ce9a074e9e7afeca72ae53f27ba. [Source](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json). [NES-001](toolkit-issues.md) missing input validation and documentation, buttons array workaround, no blockers. Disk 24G free, scratch 18M. Commentary should review all three detached exits and preserve entry uncertainty. Current-source review and final editorial audit pending.

## Round 3 — commentary active

Pass-003. Preserve round 2 commentary and carry review. R1-return accepted as Static only.

## Round 3 commentary complete — pass-003

Preserved [round 2](round-2/commentary/) before fresh preparation. [Current-source review](../commentary/progress.md) complete for 961 regions and 1,383 unit records. No deferred ranges. DetachedImpactReturn and both copies remain static with entry unresolved. Clarified exact exhaustion versus borrow, the partner filter and copied calls into burst data. [Unresolved meanings](../commentary/uncertainties.md) include copied code entry and table use. [Fresh byte comparison](commentary3-verification.json) passed, [reading copy](../commentary/reading-after.asm) refreshed. No new structural leads. Ready for redirect. Editorial audit pending.

## Round 3 — redirect active

Input pass-003 and commentary 3. No unknown complement or new commentary IDs. Check remaining conflicts and lead ledger.

## Round 3 redirect handoff and final acceptance

Input and output pass-003, no new leads or edits. [R3 review](redirect/r3/review.md) resolved 59 fixed-to-switched transfers under their pair contracts. The two copied calls from pair 4 still address displacement data. No fresh entry inferred. R1-layout, R1-action, R1-phase, R1-staff and R1-return all verified, zero pending. Proceeding to editorial acceptance. The r3 source hash describes the pre-editorial handoff.

## Terminal handoff — pass-003 complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

36,324 code and 225,836 data including the header and CHR. Internal store and portable map validation passed. [Checkpoint](pass-003-verification.json) and [final editorial audit](../commentary/audit.json) both rebuilt byte-identically. Final game.asm SHA256 fefe849ba28194c785f637b1b88a384d0dfa4c551d657672bbbc6541ddadf85e. [Reading copy](../commentary/reading-after.asm), [source](../commentary/source/game.asm), [review](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md). No open review items. [Lead history](leads.json) and [final redirect](redirect/r3/review.md) close all five leads.

Runtime remains partial. Use the corrected input routes, including assisted boss defeat and staff sequence, in [scenarios](scenarios.json). No continuous playthrough or execution of the detached returns is claimed. [NES-001](toolkit-issues.md) is a missing input validation and documentation feature with a verified workaround. No blocker. [Archive options](../archive-options.json) preserve redirect records and prior commentary findings. Only duplicated preparation instructions from earlier rounds are marked for omission. No archive, cleanup or publishing performed.
