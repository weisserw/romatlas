# Disassembly progress

The current checkpoint is [pass-003-manual](../maps/pass-003-manual.json). See the round 3 handoff for the three manual exceptions. Earlier entries record the state at each phase.

## Round 1 — disassembly active

Input is initialized workspace b924c76d, no checkpoint or incoming leads. Inspection and baseline pending.

Inspection confirms mapper 1, eight 16 KiB PRG pairs and no CHR ROM. [Baseline](baseline-verification.json) verified byte-identical. M.U.L.E. USA title and Beginner landing reached. Bank-aware [graph](graph1.py) follows scheduler words and inline parameter formats. First lower bound before final review was 33,867 candidate instruction bytes, not a map metric. Packed samples terminate in 22 contiguous spans per $EA9A/$EAD8.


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

## Round 1 — commentary active

Input pass-001-classified, digest dd747ce1d3bd3c37b964170aa2b2246ae9b0a9e26d6cf6a5f4ff0c8b9ddfe461. Coordinator checked the map, store, checkpoint and counts and reported the percentage before commentary.

## Round 1 commentary handoff — current-source readability complete

[Commentary progress](../commentary/progress.md) covers all 36,839 code bytes and 94,242 classified non-code bytes. The [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [inventory](../commentary/review.json) include explanations for the remaining five unknown spans. All 917 entries were reviewed. The [fresh verification](../commentary/verification.json) matched the original image byte for byte. No classification changes, new emulator scenarios or editorial acceptance are implied. The [redirect handoff](../commentary/uncertainties.md) identifies possible alternate entries and the field-input lock. No toolkit issues found in this phase. See [toolkit report](toolkit-issues.md).

## Round 1 — redirect active

Checkpoint unchanged at pass-001-classified. Commentary consumed R1-flow and R1-play for context and passed R1-residual to redirect with five specific questions in commentary/uncertainties.md. Coordinator inspected representative source, verified the linked image and accepted current-source readability.

Coordinator spot check for the next commentary or final acceptance pass: correct the $1E076 boundary note and uncertainties link. The preceding return is PollWithPause_PollDone and the next routine is PollControllers, not screen loading. Preserve the original uncertainty about the byte's role.

## Round 1 redirect handoff

Checkpoint pass-001-classified, SHA-256 dd747ce1d3bd3c37b964170aa2b2246ae9b0a9e26d6cf6a5f4ff0c8b9ddfe461. Unchanged 131081/131088 classified (99.99%). [Exact complement and rejection review](redirect/r1-contracts/review.md) and [lead history](leads.json). Two new static proposals, 4 bytes total, none accepted in redirect. R1-price uses the same array’s high-to-low index convention at $149C4. R1-lock compares the gated visitor task with four matching stores around $18B4B–D. The double RTS comparisons include both hooks and data, leaving $183F5, $18768 and $1E076 ambiguous. Next phase is independent disassembly review.

[Artificial scenarios](scenarios.json) reached a 121200 success report, confirmed the title transition and visited month 11 market. Forced founder display overreads into subsequent code and stalls on $627B. [Coverage](redirect/r1-contracts/coverage.txt) adds 269 physical opcode starts (568 bytes) for a combined 2720 starts (5563 bytes), unchanged natural evidence. No gap fetches. No toolkit issues found. [Report](toolkit-issues.md).

## Round 2 — disassembly active

Input pass-001-classified. Independently evaluate R1-price and R1-lock. Preserve the rejection evidence on R1-cursor, R1-mode and R1-pad. No changes to the earlier source until commentary.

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

## Round 2 — commentary active

Input pass-002-classified, digest ff950f0ea1503eafb340572d19710d6e3b09b29d5253c1a9206c738dfe73a08e. Coordinator checked unique bytes and verified checkpoint identity and reported the rounded percentage and three unresolved bytes before commentary.

## Round 2 commentary handoff

Current-source readability complete on pass-002-classified, digest ff950f0ea1503eafb340572d19710d6e3b09b29d5253c1a9206c738dfe73a08e. [Prior commentary](round-1/commentary/) preserved. [Review and source](../commentary/progress.md) cover all 917 regions, 1,059 units and 16,966 instructions. [Location check](round2/check_commentary.py), [fresh byte-identical verification](../commentary/verification.json) and [reading refresh](../commentary/reading-after.asm) passed. No classified backlog. Final editorial audit reserved.

The two new static entries have no established caller. The founder text overread and pause boundary are documented. [Three ambiguous $60 bytes](../commentary/uncertainties.md) at $183F5, $18768 and $1E076 remain for redirect. Classification and execution counts unchanged from disassembly. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — redirect active

Input pass-002-classified. Current-source gate accepted for both static additions, controller boundary and founder evidence. Reassess R1-cursor, R1-mode and R1-pad from current evidence.

## Round 2 redirect handoff — incomplete

Input pass-002-classified, SHA-256 ff950f0ea1503eafb340572d19710d6e3b09b29d5253c1a9206c738dfe73a08e. [Ledger, primary checks and rejection review](redirect/r2-seams/review.md), [leads](leads.json). 131085/131088 classified. Bank 12 has $183F5 and $18768, fixed bank 15 has $1E076. All three are isolated $60 bytes. Natural pause confirms two adjacent exits. No switched continuation, indexed span or independent slot distinguished a stub from a literal. Representative late-game routes and the founder stall were reviewed. No promising test remains. Zero proposed or accepted, no ready leads. Coordinator review pending. Map, commentary, verification and execution totals unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Coordinator rejection decision and final acceptance

I accept [redirect 002](redirect/r2-seams/review.md) as terminal incomplete. I checked [the actual gap and bank scan](redirect/r2-seams/seams.txt) and its script, [the first comparison](redirect/r1-contracts/audit.txt), the source surrounding all three gaps, AskMarkers and ComputerWaitFlag, and [pause counts](round2/pause.log). R1-cursor and R1-pad have balanced established exits and independent next routines. The sampled first returns do not establish another one. R1-mode falls outside the unsigned rows. Other mapped predecessors cannot switch in a continuation. The $172F3 pointer only defeats a universal double-return rule. The $192BB flag demonstrates an independent single literal, not a match for these values. Unlike R1-price and R1-lock, the extra $60s lack a distinct supported transformation or selected slot. Both code and non-code remain plausible even without requiring a live caller. Replaying the exits or arranging an artificial stack cannot distinguish them. No supported corrected test remains. No change to pass-002-classified. Proceed to targeted final editorial acceptance on the existing inventory.

## Round 2 final editorial handoff

Unchanged pass-002-classified. [Editorial findings](../commentary/editorial-audit.md) cover the two mode rows, species and event checks, and corrected market erasure count. The [final audit](../commentary/audit.json) passed 917 regions and 1,061 units, rebuilt the original ROM byte-identically and refreshed the [reading copy](../commentary/reading-after.asm). Maintained source SHA-256 b93e35afd7f08cd7e9123db4c0cd7f5954beaebb43ccb651642f9facfc4a58fb. No editorial backlog. Classification remains incomplete at 131085/131088. R1-cursor $183F5, R1-mode $18768 and R1-pad $1E076 remain unknown. No new leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff — workflow finished, ROM classification incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

The rounded display includes 36,843 code and 94,242 non-code bytes. The three remaining physical offsets are $183F5, $18768 and $1E076. The [rejection review](redirect/r2-seams/review.md) and [lead ledger](leads.json) leave no ready lead. The [gameplay record](scenarios.json) distinguishes ordinary and forced visits. Sampled instruction coverage totals 2,838 physical starts and 5,789 bytes.

The configured release binary validated the store and portable map. [Checkpoint](../maps/pass-002-classified.json), current map, state and both frozen inputs matched. [Checkpoint verification](pass-002-classified-verification.json) and [final audit](../commentary/audit.json) passed. The coordinator independently checked the [maintained assembly](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), rebuilt image, inventory locations and exact complement. See [editorial findings](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md).

[Archive options](../archive-options.json) account for all 20 Markdown paths under the selection contract. Seven additional records preserve structural evidence, redirect plans and findings, and prior commentary handoffs. Only the three superseded copies of commentary instructions are marked for omission. The [release record](gameplay.md) supports the validated NES profile. No archive, publication or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 disassembly handoff — pass-003-manual

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized [manual fallback](manual-fallback.md) for the exact complement of pass-002-classified. R1-cursor $183F5, R1-mode $18768 and R1-pad $1E076 each received one byte of generic Data with Manual provenance and zero confidence. Each $60 could be a separate RTS or literal. The [prior review](redirect/r2-seams/review.md) leaves all three meanings unresolved. Coverage includes 131,085 evidence-backed bytes and these three exceptions. No leads reopened or new scenarios run. [Sampling](scenarios.json) remains at 2,838 physical instruction starts and 5,789 bytes.

The header has 16 classified bytes and zero unknown. Each 8 KiB PRG bank 0 through 15 has 8,192 classified bytes and zero unknown. Relative to round 2, bank 12 now has 7,772 code and 420 other bytes, bank 15 has 1,460 code and 6,732 other bytes. All other counts are unchanged. Total code 36,843 and other classified bytes 94,245.

Internal validation, export and [byte-identical checkpoint verification](pass-003-manual-verification.json) passed. [Checkpoint](../maps/pass-003-manual.json), state and current map match SHA-256 1cb4e140ffbfa63be40bfbdec244e7adeb97075534e234af8310b45b5cead3a3. All 914 prior regions are intact. Commentary should reconcile the three former gaps with IDs 915–917 and retain the uncertainty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 commentary handoff — pass-003-manual

[Prior commentary](round-2/commentary/) preserved. [Current review](../commentary/progress.md) covers all 917 regions, 1,061 units and 16,966 instructions. No readability backlog. IDs 915–917 describe the isolated $60 bytes after PlacePlotCursor, before the mode rows and between the polling routines as Manual Data of [unknown meaning](../commentary/uncertainties.md). No new interpretation or execution claim. [Location checks](round2/check_commentary.py), [fresh byte-identical rebuild](../commentary/verification.json) and [reading refresh](../commentary/reading-after.asm) passed. Final editorial audit remains pending. No new [toolkit issues](toolkit-issues.md).

## Round 3 redirect closure — pass-003-manual

The checkpoint, current map and state match SHA-256 1cb4e140ffbfa63be40bfbdec244e7adeb97075534e234af8310b45b5cead3a3. All 917 intervals cover 131,088 bytes exactly once, leaving zero unknown. [Commentary](../commentary/progress.md) introduced no new evidence or ready [leads](leads.json). Redirect proposed and accepted zero bytes. The [accepted round 2 review](redirect/r2-seams/review.md) still leaves the three [Manual Data](manual-fallback.md) roles and reachability unresolved. No research reopened. The existing byte-identical [checkpoint](pass-003-manual-verification.json) and [source](../commentary/verification.json) results match the unchanged inputs. Final editorial audit remains pending.

## Round 3 final editorial handoff — pass-003-manual

The [editorial review](../commentary/editorial-audit.md) confirmed all physical intervals, prior corrections and three isolated boundaries. The [strict audit](../commentary/audit.json) passed 917 regions and 1,061 units with a fresh byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). Source SHA-256 0ba5aa1c9a1a4814131f3b548dc8fd9ba32bc43cdf6faa53c8f9fdc83b3adeb0. No editorial backlog. The three [Manual Data bytes](manual-fallback.md) remain at zero confidence with unresolved meaning and reachability. No new [toolkit issues](toolkit-issues.md).

## Round 3 terminal handoff under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) retains 131,085 evidence-backed bytes. The user explicitly authorized generic Manual Data for the remaining one-byte ranges at $183F5, $18768 and $1E076. The [fallback record](manual-fallback.md) preserves the prior ambiguity between a literal and an independent return. Their meanings and reachability remain unresolved. [Redirect 003](leads.json) produced no ready leads. No execution coverage was added.

The configured release binary validated both store and map. I matched the [verified checkpoint](pass-003-manual-verification.json) to both frozen inputs, checked all source locations and confirmed the [audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the maintained assembly and original ROM. The reading copy matches the expanded source. The archive script's editorial status reports complete with no reasons outstanding.

[Archive options](../archive-options.json) account for all 27 Markdown files. Eleven additional documents retain the fallback, structural evidence, prior handoffs and reviews. Only six superseded instruction copies are marked for omission. The [game profile](gameplay.md) retains the verified US NES release year. No archive, publication or cleanup was performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
