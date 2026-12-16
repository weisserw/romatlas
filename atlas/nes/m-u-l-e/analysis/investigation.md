# Investigation ledger

The [final rejection review](redirect/r2-seams/review.md) and [progress record](progress.md) supersede the first-round counts below.


## Round 1 disassembly handoff — incomplete

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

[pass-001-classified map](../maps/pass-001-classified.json) equals [internal state](state.json) and [current export](../maps/current.json). Internal map.validate, stock validation and [byte-identical verification](pass-001-classified-verification.json) passed for the [generated source](../generated/pass-001-classified/game.asm). ROM SHA-256 b924c76d441634c3cb31cdc6577ed62197a10e04b446a21118faf7ffe6d0ce18. The earlier pass-001 copy was taken before export completed and contains an empty map. Preserve it as superseded.

[Structural evidence](structural1.md) and [routes](scenarios.json) cover M.U.L.E. menus, landing, claim, artificial town/market and final summary with title return. [Trace evidence](execution1.json) has 2,451 distinct physical starts (4,995 instruction bytes), 2,008 natural starts and 1,573 artificial including shared addresses. All 912 regions have structural evidence. There are 77 labels. Full commentary and editorial review remain outstanding.

|8 KiB PRG|Code|Data incl. images, text, padding|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|0|8192|0|
|5|1348|6844|0|
|6|0|8192|0|
|7|0|8192|0|
|8|2115|6077|0|
|9|0|8192|0|
|10|7985|206|1|
|11|5028|3164|0|
|12|7769|418|5|
|13|7086|1106|0|
|14|4048|4144|0|
|15|1460|6731|1|
|Total|36839|94242|7|

No incoming leads. R1-flow verified by collision-free banked paths and inline barriers. R1-play verified with separate artificial provenance. No reason to repeat routine play for the isolated gaps. R1-residual deferred to redirect for alternate entries or table bounds. File $149C4 is DEX before the live indexed subtraction, but the entry accepting an incremented X needs support. $18B4B–$18B4D is STA $6447 after a JMP and before a branch target. Check its accumulator contract against stores to this flag. $183F5, $18768 and $1E076 are second RTS bytes after returns, with no independent routine evidence yet. Examine pointer or skip conventions and local boundaries. No ambient execution or ordinary branch frontier presently distinguishes these bytes from embedded constants. No claim of dead code.

[Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers for commentary.

## Round 1 redirect handoff

Checkpoint pass-001-classified, SHA-256 dd747ce1d3bd3c37b964170aa2b2246ae9b0a9e26d6cf6a5f4ff0c8b9ddfe461. Unchanged 131081/131088 classified (99.99%). [Exact complement and rejection review](redirect/r1-contracts/review.md) and [lead history](leads.json). Two new static proposals, 4 bytes total, none accepted in redirect. R1-price uses the same array’s high-to-low index convention at $149C4. R1-lock compares the gated visitor task with four matching stores around $18B4B–D. The double RTS comparisons include both hooks and data, leaving $183F5, $18768 and $1E076 ambiguous. Next phase is independent disassembly review.

[Artificial scenarios](scenarios.json) reached a 121200 success report, confirmed the title transition and visited month 11 market. Forced founder display overreads into subsequent code and stalls on $627B. [Coverage](redirect/r1-contracts/coverage.txt) adds 269 physical opcode starts (568 bytes) for a combined 2720 starts (5563 bytes), unchanged natural evidence. No gap fetches. No toolkit issues found. [Report](toolkit-issues.md).

## Round 2 disassembly handoff — incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

[Checkpoint](../maps/pass-002-classified.json), [current export](../maps/current.json) and [state](state.json) share SHA-256 ff950f0ea1503eafb340572d19710d6e3b09b29d5253c1a9206c738dfe73a08e. Internal and stock validation passed. [Byte-identical verification](pass-002-classified-verification.json) for [new source](../generated/pass-002-classified/game.asm). All 912 earlier regions preserved. All 914 carry evidence, 79 have labels. Commentary pending.

|8 KiB PRG|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|0|8192|0|
|5|1348|6844|0|
|6|0|8192|0|
|7|0|8192|0|
|8|2115|6077|0|
|9|0|8192|0|
|10|7986|206|0|
|11|5028|3164|0|
|12|7772|418|2|
|13|7086|1106|0|
|14|4048|4144|0|
|15|1460|6731|1|
|Total|36843|94242|3|

[Lead outcomes](leads.json), [review script](round2/check.py), [banked decode and results](round2/check.log). Both entries Static only. No actual caller established. Existing downstream flow is already classified, with no inline fields spanning either seam.

* R1-price verified at file $149C4, $89B4 [10,11,14,15]. After $89B3 RTS, DEX reproduces the $88B3 correction on the same array. X=2i+1 becomes 2i, preserving A/Y and stack. SEC and SBC replace carry and N/Z. Without correction, the subtraction would cross a pair boundary. Both this contract and the direct even-X $89B5 entry invert $8994 for the commodity base row $9A. Arithmetic model checked four step slots, bases 0..255 and distances 0..35, 73728 round trips with 8820 low borrows. A literal would lack both the independently demonstrated index conversion and inverse use.
* R1-lock verified at file $18B4B–D, $8B3B [12,13,14,15]. The time branch and JMP both bypass the store. With an active field task and A=0 or $0F as at the four other matching stores, STA $6447 controls the concurrent visitor test at $BDEC. No stack change. LDA $A2 replaces A and N/Z before the notice branch. Reward acknowledgment or ordinary movement reaches CheckTownBounds, then field or town. SRE $64 has no related consumer and the next NOP crosses $8B3E. The same gate, context and safe rejoin outweigh three unexplained constants. This establishes a code fragment without inferring original intent.

[Scenarios](scenarios.json) already include development, market, late months, both outcomes and title return. The forced founder attempt stalled, with no new prerequisite for a retry. [Recount](redirect/r1-contracts/coverage.txt) reproduced 2720 prior starts. [Natural Select and A test](round2/pause.log) added 118 starts (226 bytes), all mapped, zero aggregate drops. [Coverage](round2/pause.json) plus prior traces totals 2838 physical starts (5789 bytes), 2126 natural and 2338 artificial including overlap. No gap fetch. No map provenance changes from sampling.

R1-cursor $183F5, R1-mode $18768 and R1-pad $1E076 remain blocked. [Prior comparison and limits](redirect/r1-contracts/review.md) still apply. New ordinary cursor and pause returns reached $183F4 and $1E075, leaving hook versus literal unresolved for their neighbors. Further ordinary repetitions cannot identify a separate entry. Each isolated $60 lacks an independent record or slot. For commentary preserve those limits, identify PollWithPause and PollControllers at the pad boundary and explain the forced founder overread. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Redirect 002

[Current complement and rejection review](redirect/r2-seams/review.md) compares bank-switch continuations, indexed spans, solitary data and natural pause coverage. Three one-byte gaps remain blocked. No supported proposal or productive test remains on this evidence.

## Round 3 disassembly handoff — pass-003-manual

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized [manual fallback](manual-fallback.md) for the exact complement of pass-002-classified. R1-cursor $183F5, R1-mode $18768 and R1-pad $1E076 each received one byte of generic Data with Manual provenance and zero confidence. Each $60 could be a separate RTS or literal. The [prior review](redirect/r2-seams/review.md) leaves all three meanings unresolved. Coverage includes 131,085 evidence-backed bytes and these three exceptions. No leads reopened or new scenarios run. [Sampling](scenarios.json) remains at 2,838 physical instruction starts and 5,789 bytes.

The header has 16 classified bytes and zero unknown. Each 8 KiB PRG bank 0 through 15 has 8,192 classified bytes and zero unknown. Relative to round 2, bank 12 now has 7,772 code and 420 other bytes, bank 15 has 1,460 code and 6,732 other bytes. All other counts are unchanged. Total code 36,843 and other classified bytes 94,245.

Internal validation, export and [byte-identical checkpoint verification](pass-003-manual-verification.json) passed. [Checkpoint](../maps/pass-003-manual.json), state and current map match SHA-256 1cb4e140ffbfa63be40bfbdec244e7adeb97075534e234af8310b45b5cead3a3. All 914 prior regions are intact. Commentary should reconcile the three former gaps with IDs 915–917 and retain the uncertainty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
