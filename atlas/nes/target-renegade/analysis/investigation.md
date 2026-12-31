# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 disassembly handoff

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

Incomplete. 26069 code bytes, 236085 non-code bytes. All 1035 mapped regions have structural evidence. 97 labels, no full commentary review yet. Unique physical opcode fetch sites 3487, covering 7088 instruction bytes including operands. 7062 bytes carry Observed map provenance. Overlapping BIT instructions use conservative Static provenance. RAM execution excluded. Ordinary startup and combat contribute 2532 opcode sites. Later gameplay is artificial.

Physical banks below use 8 KiB units. CHR indices restart after PRG.

|Bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|6997|1192|8189|3|
|PRG 1|4276|3913|8189|3|
|PRG 2|489|7703|8192|0|
|PRG 3|21|8171|8192|0|
|PRG 4|407|7785|8192|0|
|PRG 5|21|8171|8192|0|
|PRG 6|4724|3468|8192|0|
|PRG 7|3178|5014|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|21|8171|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|21|8171|8192|0|
|PRG 12|4477|3715|8192|0|
|PRG 13|21|8171|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|1416|6776|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

The input passed inspection. The [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. Internal map.validate and stock checkpoint validation passed. [State](state.json), [portable map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Reload confirmed two physical gaps. No incoming leads in leads.json. See [routes](scenarios.json), [gameplay](gameplay.md), [evidence and remaining tests](d1/evidence.md) and [toolkit report](toolkit-issues.md). One nonblocking missing feature for overlapping instructions. No bug reported.

Normal startup and a motorcycle fight, then artificial samples of all later stages, three boss-wave shortcuts and the victory sequence. Two misaligned wave tests frozen without accepted instruction samples were superseded by corrected record offsets. No evidence of ordinary late-game reachability is asserted. Static work combined reset, NMI, IRQ, observed paths, RTS selectors, explicit barriers at bank-service selectors and screen scripts, bank recovery stubs, lookup tables, patterned data and separate CHR. Remaining physical gaps are $176F–1771 and $3AF4–3AF6 in PRG 0 and 1 respectively. Investigate a possible actor tail transfer and duplicated loop fragment respectively. Repeating normal fights has low prospect of resolving these isolated post-return gaps.

## Redirect round 1, pass-001

[Exact complement, evidence and dispositions](redirect/r1-motion-colors/handoff.md) from [internal state scan](redirect/r1-motion-colors/results.txt). PRG 0 $176F–1771 and PRG 1 $3AF4–3AF6 remain unknown in [0,1,14,15]. Both proposed, no map changes.

## Pass 002 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. 26072 code and 236088 non-code bytes. All 1037 regions have evidence, 98 map labels. All prior regions preserved. [Independent review](d2/handoff.md) verified [R1-MOTION and R1-COLORS](leads.json) as Static. PRG 0 $176F–1771 is a slot-preserving jump to the shared movement handler. PRG 1 $3AF4–3AF6 is a duplicated loop suffix ending at the matched graphics boundary. Conditional fill remains mechanically possible but lacks independent interface support. No entry claimed for either.

[Saved gameplay](scenarios.json) reused through rescue. No new execution or input changes. Prior 3,487 physical opcode sites include 2,532 ordinary startup and combat sites, later progression artificial. Instruction spans cover 7,088 bytes, with 7,062 carrying Observed provenance. [State](state.json) validated and reloaded with zero unknown ranges. Stock [checkpoint](../maps/pass-002.json) validated and [generated source](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) retains one nonblocking missing feature, zero bugs, no new findings. Next review the updated source and replace both stale unknown explanations in commentary.

|Bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7000|1192|8192|0|
|PRG 1|4276|3916|8192|0|
|PRG 2|489|7703|8192|0|
|PRG 3|21|8171|8192|0|
|PRG 4|407|7785|8192|0|
|PRG 5|21|8171|8192|0|
|PRG 6|4724|3468|8192|0|
|PRG 7|3178|5014|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|21|8171|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|21|8171|8192|0|
|PRG 12|4477|3715|8192|0|
|PRG 13|21|8171|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|1416|6776|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

## Round 2 redirect complete, pass-002

[Current-source check and contact route](redirect/r2-contact/handoff.md). Empty physical complement. No new proposals or lead updates. Direct type-ten contact bypasses StrikeWindow and explains the mask branch for final editorial review at game.asm line 3696. No new execution. NES-001 remains nonblocking.
