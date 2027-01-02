# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Evidence and handoff

* [Session](d1/session.py) loaded the empty initialized state. Physical vectors 2000A..2000F LE select C000 NMI, FED5 reset and C1D3 IRQ. [Static traversal](d1/vectors.json) at initial [0,1,14,15] stops conservatively at stores and calls. C338 doubles A into consecutive R6/R7 slots, upper slots 14 and 15 fixed in observed mode. Fixed views omit unrelated lower slots. [Local scan](d1/scan.py) uses [opcode lengths](d1/ops.py) from configured toolkit, follows direct edges and returning paths, and recognizes F6A9 restoring far calls. Fixed-to-switchable edges need their own pair proof. [More roots](d1/more.py) and [predecessors](d1/paths.json) support accepted static paths. No unresolved overlapping starts after boundary review. In particular 03731 begins the pickup setup after the preceding STA and RTS.
* [Stage hypotheses](d1/stagePointers.json) became structural through 803C, BE2D, E7F5 and E8E7. X=1 enables the full 40-byte parse and $05C7 selects the callback pair. [Event parse](d1/events.py) uses descriptor page maximum and +20 pointer. All 17 sets finish precisely at the next block. E2BA selects [12,13,14,15], E372 advances by the low nibble plus optional 2/4 coordinate bytes. E449 pushes the argument bytes and selects the high-nibble bank pair before dispatch. Flags and stack consumers check the 41 four-byte records ending at 19822. C9CD dispatches actor IDs using 3-byte banked entries with X preserved, and EB70/EC0A interpret state-specific input tests with stacked return. Handler contracts, slot initialization, coherent field accesses and bounded CFG support structure independently of selection. The two C33B wrappers jump to $8000 but no entry at +0 inferred from them. They follow the same selection sequence as C338. Reachability unresolved.
* [Classification script](d1/map1.py) and [RPC application](d1/apply1.py). Static resource blocks inspected against descriptors, indirect bases, direct references, repeated patterns, neighboring routines and conflicts. Uniform tails before pair boundaries and vectors. Descriptor +8/+10 map bases differ by 256, other words lead to auxiliary streams and palettes. No precise compression or subtable extent inferred for the broader data blocks. Extra candidate runs at EAE, 533C, 16C55, 196AA and 1A6D9 resolve as frame components, repeated map patterns, pointer series, ascending sound triples and parsed events. Generic values at 3A1E show two groups of six parallel series. No independent exact consumer for the small D0CE constants. Specific labels are provisional pending commentary.
* [Scenarios](scenarios.json) list snapshot branches, exact full button states, RAM edits, frames and captures. [Stage function](d1/stages.py) reloads act for each attempt. Gameplay BCF3 in pair 12/13 toggles $538. 81D2 increments $537 then uses normal stage loading. Boss shot [fight](d1/fight.png), [press](d1/aftermath.png), [victory](d1/return.png), [reset](d1/post.png). Final page zero has event $25 via AF53. 9D35 checks $5B3/$5B4 and slots 2 and 0 for Y $86..B0 and X $28..68. Restoring fight and setting page, coordinates and timer per log yielded $5E0=2, $5EC/D=9B33 and press state 1 in [crush](d1/crush.ram). 9E27 selects the boss-only branch, 9E84 builds victory. A second five-frame replay for [merged discovery](d1/merged.json) reproduced identical RAM, 43,447 instructions, 1,944 unique physical starts and zero aggregate drops. Budget 900 reached, first 250 candidates already mapped, three indirect diagnostics. Detail capacity zero intentionally discards events (442,126 in this check), aggregates intact. All saved windows had zero aggregate drops. Initial full 180-frame trace timed out at 2,853,284 ticks, frame 95. Continue neutral to frame 295, then replay inputs. All later windows finished. No direct register edits necessary.
* Residual R1-A at 139C2 is $60 after a JMP CEEC. The six-byte coordinate array begins at B9B3 via subtraction of $35 and triple indexing. No incoming direct edge or literal B9B2 word found. RTS alone is insufficient. Redirect should test indirect RTS-minus-one, computed branch or shared table alignment. R1-B at 1C3D5 decodes JMP C3C5 to itself, bounded by a JMP C17C and C3C8 counter routine. No independent direct caller yet. Test NMI/IRQ callback setup, split addresses and intentional halt-loop structure, without requiring a live caller. Neither uncertainty is resolved by replaying the stage skip. Revisit if independently supported, including static evidence.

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

## R2 • pass-002 • incomplete

[Review and exact complement](redirect/r2-seams/review.md), [lead history](leads.json). C2 input. R1-A still blocked. Compared PRG jump/table boundaries and absolute indexed reach. No consistent separator convention, associated return contract or overlapping reader. Only [139C2,139C3) remains. Zero new proposals or accepted bytes. No ready leads. No toolkit issues found in [report](toolkit-issues.md).

## R3 closure

Compared sorted physical intervals for pass-002, pass-003, current export and state. The sole former gap `[[80322,1]]` is exactly region 719 in all three current copies. The 718 earlier regions agree unchanged. Residuals `[]` across [0,262160). [D3](d3/handoff.md) accepted one user-authorized Manual Data exception of unknown meaning, confidence zero, without label or execution view. R3 proposed and accepted zero further bytes.

R1-A concerns $60 at file $139C2, PRG 9, CPU $B9B2 in [8,9,14,15]. Retained the [R2 review](redirect/r2-seams/review.md) and [41-boundary comparison](redirect/r2-seams/results.txt). JMP StopActor creates no local return frame. PickupCoordinates starts one byte later and unsigned indexing cannot extend it backward. No independent return convention or consistent separator pattern distinguishes retained RTS from non-code residue. Only the user's explicit waiver resolves the map disposition. Structure, use and reachability remain uncertain. [C3](../commentary/progress.md) supplies no new discriminator. No retry or further exploration. R1-B through E remain verified. No ready leads.
