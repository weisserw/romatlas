# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001

ROM classification: 97.72% (256185 / 262160 bytes classified; 5975 bytes unknown).

[State](state.json), [scenarios](scenarios.json), [verification](pass-001-verification.json). Header 16 data and each of CHR 8 KiB banks 0–15 8192 image bytes, no unknowns. Each row below is one PRG physical 8 KiB bank, start at file $10 + index × $2000.

|PRG|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|892|7300|8192|0|
|1|9|8183|8192|0|
|2|1763|6429|8192|0|
|3|1109|3502|4611|3581|
|4|1448|6744|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|0|7284|7284|908|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|547|7642|8189|3|
|12|5553|2638|8191|1|
|13|4112|4080|8192|0|
|14|5391|2801|8192|0|
|15|4132|2578|6710|1482|

No incoming redirect leads. D1-vector verified. analysis.pointers at file $2000A count 3 and initial [0,1,14,15] resolves $E8E3/$FFED/$EE40. Static analysis.discover_context max 5000 returned 25 candidates with no diagnostics before conservative bank barriers. Reset writes $9FFF then jumps $E800. Control $1E/$1F keeps upper pair fixed. Reset copies preceding vectors in each 16 KiB pair are classified in conditional high-slot views. Only final pair observed there. D1-flow verified graph in [flow.py](d1/flow.py), [annotations](d1/annotate.py). 12 trace windows with no aggregate drops or discovery budget stops, observed sequence plus direct branches/calls and stack dispatch. Only trace contexts used for Observed. Fixed helpers use $EAB3 and $EAE4 to bracket bank changes. $F0B1 selects bank with high nibble and service with low nibble. $EF23 and $F483 consume stacked return to index following words. $E9D1/$E9E9 discard the stacked return and use it for compressed screen bytes. Each of twelve streams decodes to 1024 bytes. Detached thirteenth at 5:$A640 also expands exactly. $9AC6 and $9FE0 in pair 6 follow known nonzero constants, $90C5 indexes nonzero bytes $9264–$92C3 so their BNEs terminate local code before data. No illegal-opcode continuation accepted. Detached 0:$9BB0–9CFC and 5:$A423–A63C groups share index-preserving loops, record RAM ($6250/$6400) and local subcalls, despite external targets overlapping current data. Their original environment and actual callers remain unproved. Generic data decisions use repeated field shapes, packed records, plateaus and tile patterns checked against calls, reference bases, closed paths and instruction runs via [gaps.py](d1/gaps.py) and [check.py](d1/check.py). Some banks retain fragments so broad interpretation as a single table was avoided.

D1-play verified artificial final dialogue, room loads and loss, see [gameplay](gameplay.md). Normal office exploration, map, password screen and alternate form/power experiments yielded common paths. Additional ordinary play unlikely to discriminate the remaining detached fragments. Boss identities and full natural progression unconfirmed.

### Questions for redirect, not accepted leads

Half-open file intervals, 16 KiB pair numbers below. D1-remnant blocked on fragment boundaries and ambiguous old CPU origins. Compare 1:$AEDA–BCD6 [$6EEA,$7CE7) with fixed $F70D–FCD6 [$1F71D,$1FCE7). In particular 1:$B810 and $F810 both process audio with $0600 state, unlike the active $0110 engine. Extract exact common runs, split tables from routines with handler stack contracts, test calls using high alias +$4000 for pair 1 without assuming mapper selection. Check $AEDA orphan $60 and $F70D partial instruction separately. D1-OAM blocked at both truncated boundaries [$10A24,$10DB0), 4:$8A14–8D9F. $8C07 save preamble, $8C31 onward OAM updates and $8D00 helper look promising. Branch preceding $8A22 likely jumps into now overwritten repeated pairs. Separate intact helpers/records from those edges. D1-tail blocked [$1664D,$16650) at 5:$A63D JSR $EFC3 before 1024-byte expansion, compare nearby old routines for inline-screen convention. D1-return blocked [$18C51,$18C52) 6:$8C41 isolated RTS after JMP $8E11. Seek shared exit contract or indirect target. None classified by legality alone. These are structural questions for a different method, not reasons to repeat gameplay.

## Round 2 disassembly · pass-002

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

860 annotations with evidence. 30,064 Code (22,191 Static and 7,873 Observed including artificial routes), 84,533 Data, 141,699 Image, 5,862 Text. Header 16 Data and each CHR 8 KiB bank 0–15 entirely Image. Physical PRG offsets start at $10 + bank × $2000.

|PRG|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|907|7285|8192|0|
|1|9|8183|8192|0|
|2|1763|6429|8192|0|
|3|4332|3859|8191|1|
|4|1448|6744|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|684|7508|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|550|7642|8192|0|
|12|5553|2638|8191|1|
|13|4112|4080|8192|0|
|14|5391|2801|8192|0|
|15|5288|2904|8192|0|

Rechecked [pass-001](../maps/pass-001.json) against internal store and ROM identity. Replayed [compare.py](redirect/r1-fragments/compare.py) before edits with exact [results](redirect/r1-fragments/results.txt), then inspected decoded consumers, data cuts and competing endpoints. [Application](d2/apply.py) records individual cuts with Static provenance. All ranges below are half open. No historical call across a replaced body is claimed to work here.

* D1-remnant verified for $6EEB–7CE7 and $1F71D–1FCE7. Conditional [*,*,2,3] high placement independently fits absolute $EF03/13 masks, $F2FC constructor words and repeated $F66D command jumps. $F14D–F17B equals current $EE40–EE6E except exactly the two relocated word operands at +6 and +14, supporting the RTI boundary. Nine explicit X values 0 to $C0 by $18 account for the $D8-byte clear. $F450 reads big-endian pairs at $F963. In [*,*,14,15] each $F5DE directory entry reaches its first $0F just before the next or at $F70D, consistent with the special whole-byte comparison. $6D $F6 then matches the operand of the displaced jump with opcode overwritten. Keep these two bytes as non-executable data. Aligned command handlers begin $F710. Matching record loops and frame tile references support both copies despite the changed $FB93 call. Exact physical splits and local contracts in [comparison](redirect/r1-fragments/handoff.md).
* D1-OAM verified $10A24–10DB0 [8,9,14,15]. $8A14 ADC immediate fits the following Y store and four increments. Branch back into $63 $09 pairs cannot recover a loop header. Following X-offset routine hides the Y field three bytes earlier. Four sequences repeat the same tile order with coordinates decreasing by eight. $8B61 words all align and $F1F4 consumes the caller return as verified from PLA pair and indexed indirect reads. $8D9F CLC directly matches the carry setup after a Y load in the first X-shift routine. Both second-helper skip branches land five bytes beyond the cut. No reconstruction in the zeros.
* D1-tail verified $1664D–16650 [10,11,14,15] and corrected $F3F–1BC0 [0,1,14,15]. $EFC3 consumes stack to $33/34. $F02D calls $EFB5 to add one, $F0D0 increments after each read and $F0A9 has four full page loops. All six JSR prefixes agree with this displaced convention and lead to exactly 1024 output bytes each ending before the next object. Changed 15 earlier data bytes to code, 3186 to Image. Retain clipped prelude as generic Data.
* D1-return remains blocked at $18C51 [12,13,14,15]. $8C35 BPL and alternate JSR paths share JMP $8E11. $8C42 has its own skip to $8C57. Unlike the independently targeted $8C57, the single $60 between them has neither fallthrough nor established dispatch. Also blocked at $6EEA, alias $AEDA [2,3,14,15] or conditional $EEDA [*,*,2,3]. Text FE before this $60 and a supported merge after it leave the prior routine unknown. Current merge's predecessor has two possible returns and no distinctive copied tail survives. See [negative tests](redirect/r1-fragments/handoff.md#rejection-review). Neither singleton has a non-code pattern. A new predecessor, independent dispatch or matching longer context would matter. Isolated opcode plausibility remains insufficient.

Reused [scenarios](scenarios.json), including the artificial chapter-ending handler and [gameplay review](gameplay.md). New play would need to distinguish clipped historical material or a specific bypass at $8C41. No such route suggested by the existing final boss, ending, gameplay or dispatch evidence. No new execution or patches. [Counts](d2/count.py) use unique internal bytes. map.validate, save, export and [checkpoint](pass-002-verification.json) succeeded with byte-identical rebuild. No toolkit issues found ([report](toolkit-issues.md)).

## Round 3 disassembly · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's exact two-byte exception. Evidence independently supports 262,158 bytes. Two bytes remain structurally ambiguous. The user authorized generic Data of unknown meaning with Manual provenance only for the physical complement `[[28394,1],[101457,1]]` (decimal file offset and length, including header). Loaded pass-002 via map.load. Both analysis.unknown and the complement of all 860 map.get regions agreed with independent sorted interval checks on the saved store, export and [prior checkpoint](../maps/pass-002.json). Exactly two bytes met the ten-byte limit. map.annotate added only these unlabeled regions with confidence 0 and no execution views. All prior annotations compare equal.

* ID 864, [$6EEA,$6EEB), PRG 3, $AEDA [2,3,14,15] or conditional $EEDA [*,*,2,3]. D1-remnant retains its earlier verified scope. The 76-byte spacing difference and changed register contract leave a displaced return and a clipped operand plausible.
* ID 865, [$18C51,$18C52), PRG 12, $8C41 [12,13,14,15]. D1-return remains unproved. JMP $8E11 bypasses this byte and all nine comparable classified returns have bypass branches into them. Spare return and data both fit.

Reused [rejection review](redirect/r2-adjacency/handoff.md), [lead history](leads.json) and [scenarios](scenarios.json) through artificial final encounter and ending. No ready leads, new play or new reachability claims. Natural victory unverified. Revisit only with independent predecessor, template or entry evidence.

862 regions cover 30,064 Code (22,191 Static and 7,873 Observed including artificial scenarios), 84,535 Data (84,533 Static plus two Manual), 141,699 Image and 5,862 Text. The header is 16 Data and CHR banks 0–15 each have 8,192 Image bytes, all Static. Other classified includes the exceptions in PRG 3 and 12.

|PRG|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|907|7285|8192|0|
|1|9|8183|8192|0|
|2|1763|6429|8192|0|
|3|4332|3860|8192|0|
|4|1448|6744|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|684|7508|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|550|7642|8192|0|
|12|5553|2639|8192|0|
|13|4112|4080|8192|0|
|14|5391|2801|8192|0|
|15|5288|2904|8192|0|

Store validation passed before and after annotation. [State](state.json), [export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) match SHA-256 e364a659edf254736e79fce5a3058c5044c9e6f46bcd6db525e479c90101e228. [Generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) to unchanged input 70a5fd4daea08f463ef772a5d63fe537d5242077120f1c302972c86c73eea2e5. Carry the two uncertainties into commentary. [No toolkit issues found](toolkit-issues.md). Free 19 GiB and scratch 115 MiB.

[Round 3 disassembly handoff](disassembly-3.md)
