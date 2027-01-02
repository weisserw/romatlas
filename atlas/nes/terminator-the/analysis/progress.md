# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized input acaf5fac…1039f, no baseline, no incoming leads.

## D1 • pass-001 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounded. Code 27,253 bytes across 12,165 starts. Other classified bytes 234,903 including header, data, padding, text and CHR. All 717 regions have structural evidence, 79 labels. No full commentary review yet. 5,531 unique opcode starts account for 12,157 instruction bytes, including 7,693 on unedited routes and 4,464 additional bytes in edited scenarios. This is sampled instruction coverage including operands. [Replay and incremental gains](scenarios.json), [exact states](d1/run.jsonl), [method and evidence](investigation.md). No incoming leads.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and byte-identical. RPC map.validate passed, [internal](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Map SHA256 98a349adc87712fe568efbff8ca5482d5c904e669b275c08b2d21c46623609d8. ROM SHA256 acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Physical offsets in hex, half open. Remaining [139C2,139C3) and [1C3D5,1C3D8). Review B9B2 in pair 8/9 and fixed C3C5 independently after commentary. The self-jump has stronger internal structure than the isolated return. Further blind play has low expected value for these exact sites.

| Physical bank | Code | Data and image | Unknown | Fetched code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 756 | 7436 | 0 | 376 |
| PRG 1 | 1956 | 6236 | 0 | 613 |
| PRG 2 | 0 | 8192 | 0 | 0 |
| PRG 3 | 641 | 7551 | 0 | 441 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 562 | 7630 | 0 | 124 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 174 | 8018 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 2738 | 5453 | 1 | 187 |
| PRG 10 | 0 | 8192 | 0 | 0 |
| PRG 11 | 67 | 8125 | 0 | 0 |
| PRG 12 | 1345 | 6847 | 0 | 467 |
| PRG 13 | 3316 | 4876 | 0 | 1054 |
| PRG 14 | 7868 | 321 | 3 | 5713 |
| PRG 15 | 7830 | 362 | 0 | 3182 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |
Natural 7693 Artificial additions 4464
Evidence 717 Labels 79

## Round 1 — commentary active
Input pass-001 verified. Carry R1-A and R1-B forward to redirect.

## Round 1 — C1 commentary complete

Input pass-001. [C1 handoff](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md). [Source](../commentary/source/game.asm) SHA-256 9299f974fdcfb456f36270a164269fcdfc2eea8899de322bf6cb68593a62123e. [Fresh verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Reviewed all 719 entries, 1,247 units, 12,165 instructions. No pending classified readability ranges. Final editorial acceptance reserved. Map and state unchanged, four unknown bytes. R1-A and R1-B inspected and forwarded unresolved. Added specific observations on pair-zero course geometry, a placement alias and candidate score pairs for redirect. No leads closed or newly classified here.

Coordinator C1 gate passed. Checked reading-after.asm lines 5630–5690 (fractional press crossings and mirrored clamps), 9390–9573 (attribute row division and packed dictionary codes), 14287–14421 (direction and previous sample, payload stack and pair restoration). Names and explanations track intermediate decisions through their consumers. Verification source hash matched.

## Round 1 — redirect active
Input pass-001 and C1, R1-A/B plus course, placement and score questions.

## Round 1 — redirect complete

Input verified pass-001 98a349adc87712fe568efbff8ca5482d5c904e669b275c08b2d21c46623609d8, C1. [Review and primary evidence](redirect/r1-contracts/review.md), [ledger and recipes](leads.json), [gameplay](scenarios.json). Added R1-A through E. Direct-edge inspection supplemented by stack and hook construction, sibling handler comparisons, fixed-address equality, callback replay and whole-bundle constraints. No map changes. Exactly 262156/262160 bytes classified, four unknown, three proposed and zero accepted here.

* R1-B ready for independent Static review of SpinInPlace [1C3D5,1C3D8), $C3C5 fixed bank 14. Unique address-matched self-jump bounded by the default callback and independent random routine. Entry unresolved.
* R1-A blocked [139C2,139C3), $B9B2 bank 9. Other similar returns serve reject branches. This handler rejects earlier and tail-jumps on success. No corroborating exit or data access. Reuse rejection review unless a premise changes.
* R1-C/D ready to strengthen existing data evidence and labels for CourseGeometry and BehaviorScoreDigits. R1-E verified in artificial page-zero replay. Pair-zero $B721 uses steering code bytes as data. C2 should explain the actual callback selection, alias and score units/tens order.
* Last-life defeat reached game-over hold. Stage 13 placement control and page-zero comparison documented. The latter needed a longer shell timeout after interruption before any patch. No other promised progression or connected investigation pending. Preserve verification and editorial gates.

## Round 2 — disassembly active
Input pass-001, C1, r1-contracts. Review R1-B/C/D/E with R1-A unresolved.

## D2 • pass-002 • incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rounded. [State](state.json) and [export](../maps/current.json) match the [checkpoint](../maps/pass-002.json) SHA-256 a797639e469afd40497785d2804bdae96fda6ca186e03fd06fd5c6f6156be6ef. [RPC changes](d2/apply.py) passed map.validate. [Generated assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Independent checks](d2/review.py), [results](d2/results.txt), [redirect evidence](redirect/r1-contracts/review.md), [lead history](leads.json). Half-open hex offsets. C1 preserved for C2. Review the new loop and revise course, digit and placement explanations. No subsequent editorial review implied.

* R1-B verified. Added Static SpinInPlace [1C3D5,1C3D8) in [–,–,14,15]. C3C2 jumps to C17C and four JSRs at 0353D, 03CD3, 03CF1 and 03DAE fix C3C8. The exact gap closes on itself through the sole address-matched absolute JMP under these PRG placements. No register or stack setup required. An isolated tag plus pointer back to the tag lacks any corresponding record sequence or reader here. No evidence for external entry.
* R1-C verified. Strengthened CourseGeometry [03A1E,03BE0) in [0,1,14,15] and DrivingSetupData [131DA,13202) in [8,9,14,15]. Stage $0C versus alternate selects eight paired fields then copies twelve bytes to $2D..38. The six-array sets meet at 03A6C, lengths 13 and 62 from rival index plus two. Minimum knot steps 40 and 8 and widths 40 and 48 match adjacent interpolation and separate left/right tests. The last two coefficients are extended with 00 and FF respectively.
* R1-D verified. BehaviorScoreDigits [1D0CE,1D0E4) fixed bank 14. In [12,13,14,15], behavior 1 branches on health at B2F1 and B calls B813 from B7C4. The latter discards its subcall frame before D08F. Both retain their ID through the defeat path. $D0BC,Y feeds $530 units and $D0BD,Y feeds $52F tens, confirmed by descending decimal addition. Rename C1 biased bases accordingly. All eleven pairs fit, selection of every row unresolved.
* R1-E verified. Kept steering code intact. [Edited stage 13 fetches](redirect/r1-contracts/resume/fetchplaced.json) show pair zero B721 and loads at 0374E/03757/03761 twice each. The first triple at 039C3 centered by $10 predicts [slot four](redirect/r1-contracts/resume/placed.ram) X/page/Y 52/07/B9 exactly. Pair four at the same CPU address would yield 60/00/60. No claim of intent or ordinary reachability.
* R1-A blocked at [139C2,139C3), $B9B2 in [8,9,14,15]. Retain redirect's rejection. The B9AF tail transfer supplies no new return address, failures already share OutsidePlacementBox and unsigned indexing of B9B3 cannot extend backward. Similar endings have independent reject edges. Neither a retained RTS nor non-code residue is distinguished. Reopen only for independent template, return-frame or data evidence. No changed runtime condition to test.

Reused [routes and inputs](scenarios.json), including both vehicles, later areas, press victory, return, defeat and placement. No new replay or trace merge. No further terminal transition known. Mapped Observed coverage remains 5,531 instruction starts and 12,157 bytes including operands, of which 4,464 are additions from edited routes. 12,166 total starts, 27,256 code bytes and 234,903 other classified bytes. 718 regions with evidence and 82 labels.

| Bank | Code | Other classified | Total classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 756 | 7436 | 8192 | 0 |
| PRG 1 | 1956 | 6236 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 641 | 7551 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 562 | 7630 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 174 | 8018 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 2738 | 5453 | 8191 | 1 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 67 | 8125 | 8192 | 0 |
| PRG 12 | 1345 | 6847 | 8192 | 0 |
| PRG 13 | 3316 | 4876 | 8192 | 0 |
| PRG 14 | 7871 | 321 | 8192 | 0 |
| PRG 15 | 7830 | 362 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 2 — commentary active
Input pass-002, preserve C1 and review R1-B through E changes.

Coordinator C2 gate passed. Inspected reading-after.asm placement alias 1658–1687, projection and steering 1930–2045, course selection 3450–3585, spin 8762–8768, score bias and far call 11109–11145. Stage decisions, carry, data ordering and bank effects are explained. Verified source digest against verification.json.

## Round 2 — redirect active
Input pass-002, C2. Review R1-A residual and changed premises from R1-B through E.

## R2 • pass-002 • incomplete

[Review and exact complement](redirect/r2-seams/review.md), [lead history](leads.json). C2 input. R1-A still blocked. Compared PRG jump/table boundaries and absolute indexed reach. No consistent separator convention, associated return contract or overlapping reader. Only [139C2,139C3) remains. Zero new proposals or accepted bytes. No ready leads. No toolkit issues found in [report](toolkit-issues.md).

## Terminal handoff — Round 2, classification incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

This percentage rounds up. [Pass-002](pass-002-verification.json) is final. Compared with the D1 bank table above, only PRG 14 counts changed to 7,871 code, 321 data, zero unknown, 5,713 fetched. PRG 9 retains one unknown. Overall 27,256 code and 234,903 other classified bytes, including the header and CHR. Mapped observed instruction bytes remain 12,157. [D2 evidence](d2/handoff.md), [replay checklist](scenarios.json), [leads](leads.json), [R1](redirect/r1-contracts/review.md), [R2](redirect/r2-seams/review.md).

I accepted R2 after reproducing its [boundary scan](redirect/r2-seams/results.txt) and checking the [R1 edges](redirect/r1-contracts/results.txt), [alias replay](d2/results.txt) and C2 DispatchActor, FindPlacementBox, StopActor and FinishStory. R1-B has a location-specific self-reference. R1-A at file $139C2, CPU $B9B2 in [8,9,14,15], has only an RTS-shaped byte. The actor frame returns to RestoreActorContext. Failure paths use an earlier return and success transfers without pushing a new return. The story and collection analogues independently branch to their trailing returns, so they establish no convention for an isolated exit. The coordinate base follows this byte, unsigned indexing cannot reach back and the other callback reads a different bank. Neither a repeated separator nor an overlapping absolute indexed reader emerged. These checks leave open a retained return and non-code residue. A separate return producer, matching independent template or crossing reader would reopen the question. No useful changed test remains. R1-B through E verified, no ready proposals or pending gameplay work.

[Commentary handoff](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json). All 719 entries and 1,247 units reviewed. Final rebuild byte-identical. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Document selection in [archive options](../archive-options.json). No archive, publication or cleanup performed.

## D3 • pass-003 • complete under the single user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

262,159 bytes retain structural evidence. The user explicitly waived structural proof only for the exact remaining decimal offset and length `[[80322,1]]`. A physical byte tally and sorted interval check over pass-002 independently confirmed that single gap, within the ten-byte limit, with no overlaps. The state, current map and pass-002 matched SHA-256 `a797639e469afd40497785d2804bdae96fda6ca186e03fd06fd5c6f6156be6ef` before editing.

R1-A remains unresolved. File [$139C2,$139C3), PRG bank 9, CPU $B9B2 in [8,9,14,15] contains $60. The preceding jump to StopActor supplies no return to this byte. PickupCoordinates begins at $B9B3 and its unsigned index cannot reach backward. The [R2 review](redirect/r2-seams/review.md) and [boundary scan](redirect/r2-seams/results.txt) leave a retained RTS and non-code residue plausible. The user's instruction alone authorizes generic Data of unknown meaning here. Via `map.annotate` added region 719, Manual provenance, confidence 0, no label or execution view. No claim of reachability or actual data use. All 718 earlier regions compare unchanged. No new research, gameplay, trace merge or lead retest.

27,256 code bytes and 234,904 other classified bytes including the one fallback. PRG 9 now has 2,738 code and 5,454 other bytes, zero unknown. Every other bank retains its D2 counts. All 719 regions have explanations and 82 have labels. Observed coverage remains 12,157 instruction bytes at 5,531 starts.

Internal `map.validate` passed before and after annotation. Saved state and current export match [pass-003](../maps/pass-003.json) SHA-256 `25243ea2fdf1c364d067777b23a6dcbdead1cc0960f89fedcf85efdbe11e98d8`. Checkpoint map validation passed and [generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) to the unchanged ROM SHA-256 `acaf5fac5e6859b23b424e97b994723e923d314d6a0efb6912e14f5747f1039f`. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial review remains separate.

[Full bank counts and disassembly handoff](d3/handoff.md).

## Round 3 — commentary active

Input pass-003, C2 and [D3](d3/handoff.md). Reconcile R1-A only and review current source.

C3 gate passed on pass-003. [Handoff](../commentary/progress.md) covers 719 regions and 1,247 units. Confirmed the [verification](../commentary/verification.json) source hash and inspected the [reading copy](../commentary/reading-after.asm) for placement and its separate fallback at 4424–4502, rival projection and clearance weighting at 1941–2069, tile prefix and dictionary decoding at 9602–9652 and event stack and pair restoration at 14461–14508. No new leads or deferred commentary.

## Round 3 — redirect closure active

Input pass-003 and C3. Check disposition of R1-A through E against the single authorized exception. Reuse R2 without new investigation.

## Round 3 — redirect closed

[Pass-003](../maps/pass-003.json) SHA-256 `25243ea2fdf1c364d067777b23a6dcbdead1cc0960f89fedcf85efdbe11e98d8` matches state and current export. [C3 verification](../commentary/verification.json) records a byte-identical rebuild. All 262,160 bytes classified, residuals `[]`. [D3](d3/handoff.md) accepted the sole user-authorized Manual Data exception `[[80322,1]]` of unknown meaning. [R3](investigation.md#r3-closure) retained R2's unresolved RTS versus residue judgment for R1-A without retry. R1-B through E remain verified. [Lead log](leads.json) has zero ready leads. No new proposals or acceptances in redirect. Final editorial review and verification remain separate.

## Round 3 terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural evidence covers 262,159 bytes. The user authorized only decimal [[80322,1]] as Manual Data of unknown meaning. R1-A remains ambiguous between a retained RTS and non-code residue. [D3 counts](d3/handoff.md), [checkpoint verification](pass-003-verification.json), [R3 conclusion](investigation.md#r3-closure), [lead history](leads.json). Observed instruction coverage remains 12,157 bytes. The configured binary validated the saved store and portable map. Both match pass-003. No toolkit issues found in the [report](toolkit-issues.md).

[Final editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed all 719 regions and 1,247 units. The [source](../commentary/source/game.asm) rebuilt [byte-identically](../commentary/verification.json) and the [reading copy](../commentary/reading-after.asm) is current. [Options](../archive-options.json) preserve the game profile, manual exception, prior handoffs and final documents. All 29 Markdown files accounted for under the toolkit selection rules. Only historical duplicates of phase instructions were explicitly omitted. Ready for archive. No archive, cleanup or publication performed.
