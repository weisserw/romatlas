# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

### Round 1 disassembly checkpoint pass-001 · incomplete

ROM classification: 97.80% (256400 / 262160 bytes classified; 5760 bytes unknown).

975 annotated regions, all with structural evidence. Code 23587, non-code 232813. Of the code, 14961 bytes belong to 7,228 distinct observed ROM instructions (7946 bytes in natural runs, 7015 additional in artificial runs), 8626 static only. Context and operand bytes checked separately from opcode counts. [Exact unknown complement](r1-unknown.json) contains 59 gaps.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|1079|7112|1|
|PRG 1|1537|6655|0|
|PRG 2|352|7835|5|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|5062|1705|1425|
|PRG 7|322|5056|2814|
|PRG 8|1566|6626|0|
|PRG 9|0|8192|0|
|PRG 10|1225|6967|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|7175|859|158|
|PRG 15|5269|1566|1357|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

No incoming [leads](leads.json). [Routes and gains](scenarios.json) cover natural jungle, artificial stage and boss selection, shell game and ending. [Evidence index](r1-predecessors.json) and [investigation](investigation.md) preserve static scope and unresolved scripts. Both [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical against input SHA-256 a9880bb4dc249b0d191c2e6deea0c61cfb8b52f5e4c86db21f26af354d328cb5. map.validate passed, state saved, [current map](../maps/current.json) exported, [checkpoint map](../maps/pass-001.json) validated and [assembly](../generated/pass-001/game.asm) rebuilt. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 evidence and review

* [Scenario checklist](scenarios.json) uses [RPC helpers](r1.py). Each cited traces/*.json holds accepted ROM contexts [physical opcode offset, CPU PC, effective 8 KiB slots] then trace summary. Capacity zero intentionally discarded detail, retained aggregates with zero aggregate drops. RAM execution excluded. Startup trace 28 frames separately. Initial neutral 260-frame trace hit timeout at 4,041,467 cycles in frame 135, then trace disabled and inputs started. Reproduce the exact prefix with cycle steps to that total, or use neutral 135 for a frame approximation. Untraced 260+300 sampled copyright and attract. No timed-out observations used for annotations.
* Traced windows are named by image. card covers s5 + 4s 26, init adds last 9 frames after untraced 4s 5. jungle first 13 frames and j3 last 11 cumulative, run2 final 12. visitN last 10, bossN last 14, late2 last 13 cumulative with visit39. end2 last 9 before the 110 wait, final2 last 8, credits2 last 6. shell2 last 11 before 90, shell4 adds last 12. bonus2 last 12 before 82, bonus4 adds last 9. Restored snapshots reassert full pad. No PC edits. [Jungle](s6.png) and [tumble](run2.png) add natural gameplay, follow-on course work used shortcuts when gains diminished. [Boss](late2.png) and [reunion](end3.png) are separate branches. No full victory claim.
* Validated header, vectors and reset SEI/CLD, stack and PPU startup, NMI register saves and PPU status. Static analysis.discover_context with max_instructions 3000, use_observed false at FF80 [0,1,14,15] and C003 [null,null,14,15] yielded 20 and 42 candidates respectively without diagnostics. C6EA selects effective even/odd pair via MMC3 R6/7; fixed windows 14/15. C0B4 doubles mode into C0C5, matching C0E3 pairs. B6FB in pair 0 increments $04, sign in B7DE selects cutscene, B897 tests $29 and B8E7 dispatches modes $0B/$0D. C18D enters pair 3 at 8006. Boss command handlers at 8D96 via 8F33 share stream Y, A6/A7 and continuation contracts. Audio handlers via 99F6 and 9A1F consume E4/E5. Only trace-backed instructions marked Observed. Static roots include services, handlers and matching bounded sibling routines, not claims of normal entry.
* [Traversal](r1cfg.py), [decoder](r1decode.py) and [annotations](r1map.py) are pass-specific records against the original empty state, not resume scripts. [Index](r1-predecessors.json) maps hex file offset to trace, root explanation or hex predecessor. Switchable callers assume local banks restored on normal return. No propagation to unknown lower pair from fixed banks. Reviewed collisions, direct destinations and no unofficial paths. [Screening](r1screen.py) flagged possible instruction runs before data decisions. Regular sprite, palette, pointer and tile sequences explain plausible accidental opcode runs. All counted records $84EE–BE50 file exclusive walk exactly and directory targets align. For course and music blocks the evidence is repeated non-code organization and abrupt irregular residue, not exact track or compressed-format boundaries. Reopen on any conflicting code. CHR classified by iNES section and pattern storage role.
* No incoming IDs. Title code confirmed flag and extra lives. Mode 3 alone skipped due to AA28, superseded by adding $07, succeeded with shell shuffle. No need to repeat unchanged. For redirect, inspect pair 3 actor scripts in file E204–E92F and E937–EA75. Command operands alternate with real routines, e.g. E3EA and E9F9 vicinity. Derive advances from 8F33 handlers and follow callback operands to isolate exact boundaries. Compare fixed copies [1ECD3,1F310), [1FE32,1FF90), [1FFD8,2000A) to bytes $12544 earlier. Calls there retain lower-slot targets and local branches may require distinct treatment. Data duplicates included, mixed code requires contract review. Short fixed-bank PPU and math siblings remain promising. These require per-entry tracing or static contract analysis beyond this first direct pass. No terminal exhaustion claim.

### Round 2 disassembly checkpoint pass-002 · incomplete

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).

1086 annotated regions with evidence. Code 26891, non-code 235254. Unchanged execution coverage of 14,961 bytes in 7,228 observed instructions (7,946 natural and 7,015 additional artificial). Static code 11930 bytes. Restored pass-001 and preserved all 975 annotations. Added 111 Static regions, including 1,618 instructions. No new reachability claims.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|1079|7112|1|
|PRG 1|1537|6655|0|
|PRG 2|357|7835|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|6377|1811|4|
|PRG 7|807|7385|0|
|PRG 8|1566|6626|0|
|PRG 9|0|8192|0|
|PRG 10|1225|6967|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|7326|859|7|
|PRG 15|6617|1572|3|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

[Lead ledger](leads.json) and [review by gap](redirect/round1/review.md). Each verified under the recorded static contract. Reopen only for contrary boundary, bank or consumer evidence.

* R1-SCRIPT verified +3201. Action triples and contact records walked for 24 types. 791 aligned tokens. Type 20 aliases a list. Five trailing zeros classified as data. Callback contracts and signed arithmetic checked.
* R1-ACTOR verified +1034. Paired fields, branch exits, input and display siblings checked. Floor index zero continues the +2 slope.
* R1-SYSTEM verified +302. Mode and PPU entry contracts, mapper and coordinate effects agree. Mode zero inherits the dispatch return.
* R1-COPY verified +1154. Camera pairs, blank loop and duplicate instructions agree including absolute lower calls. Truncated branch operand retained as generic data.
* R1-ROW verified +54. All 32 stored returns land at the predicted suffix lengths through the common RTS. Nine additional cells.

[Independent checks](r2check.py) reconstruct directories and streams from ROM, test callback and direct edge alignment across the union, compare duplicates at delta $12544 and verify the 32 return suffixes. [Annotations](r2map.py) split contact damage at the $A000 instruction boundary in [6,7,14,15]. Fixed windows use 14/15. Lower calls in duplicate code assume pair three, row writer assumes pair four. No transfer to the copies established. $ECC2 matches only the displacement of $877D BPL, separated from executable code by the missing opcode. No standalone use identified. Type 20 action zero at $A494 remains a list alias with no script claim. [Saved gameplay](scenarios.json) already covers natural jungle, patched bosses, shell game, reunion and epilogue. The [ending row review](redirect/round1/review.md#residual-review-and-progression) found no separate roll selector. No replay or forced entries would distinguish the remaining short fragments.

[Eight remaining gaps](r2-unknown.json), physical hex. $1EE2, $D705, $D93A, $D95A–5B and copies $1FE7E, $1FE9E–9F are isolated return candidates or surplus. The spin at $96F2 has no exit to $96F5. The type zero width byte lacks the profile's numeric continuation. Unlike $A405 and $C105 these have no established dispatch slot. $1C0B9–BD could introduce timing before $C0AE but LDY is overwritten and known calls skip it. $1C1E4–E5 resembles CLI/RTI without the interrupt stack contract. Redirect can review timing and possible alternate return contracts against these exact bounds. No ordinary successors or mismatched script destinations remain to follow. Commentary should review all new code and data, especially duplicate lower calls, the contact bank transition and mixed actor records.

map.validate passed. Saved [state](state.json), exported [current map](../maps/current.json), validated [pass-002 map](../maps/pass-002.json) and [rebuilt assembly](../generated/pass-002/game.asm) [byte-identically](pass-002-verification.json) against unchanged input a9880bb4…8cb5. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

### Round 2 redirect · pass-002 incomplete

[Rejection review](redirect/round2/review.md), [primary tests](redirect/round2/check.log), [ledger](redirect/round2/ledger.json) and [pass history](leads.json). Existing five verified leads unchanged, no additions. Compared timing suffixes, synchronization sites, page-one writes and interrupt frame exits, return runs and guarded trait callers including bank restoration. No independent discriminator for eight return-shaped bytes, five possible delay bytes or two possible interrupt bytes. No separate ending selector identified. No new execution. Proposed and accepted 0. Residual 15 bytes in eight gaps unchanged. Coordinator review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
