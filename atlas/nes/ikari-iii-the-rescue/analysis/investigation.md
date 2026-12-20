# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Round 1 redirect

[Six remaining intervals, rejection and corrected input experiments](redirect/r1/review.md). [Recorded leads](leads.json), [checks](redirect/r1/audit.txt). Five bytes proposed plus credit record refinement. Three isolated return-shaped bytes blocked. No map changes.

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

## Terminal review

[Round 3](redirect/r3/review.md) checked bank contracts, including the two copied calls that still address data. Pass-003 remains unchanged. No unknown intervals or pending leads. [Final review and verification](../commentary/editorial-audit.md) complete. See [progress](progress.md) for final hashes, coverage and runtime limits.
