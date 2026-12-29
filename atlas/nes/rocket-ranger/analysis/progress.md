# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 • disassembly started

Input is initialized workspace without baseline or incoming leads.

### Round 1 intermediate evidence

Baseline inspect and rebuild passed SHA-256 fbcb40053bb4601b8b03e641aaff412a54d6ef0b2d3e738011e9d808a35f68c7 (map ab2a944d956fa11615e54426a578f6410ebfa9d19b2614ab906833e8e3de97f7). Empty state loaded. Static reset/NMI/IRQ discovery in r1/vectors.json supplemented by direct flow and contextual opcode samples. No incoming leads. r1/route.jsonl records base choices and live launch through lunar encounter. First trials up to skip used singular input fields ignored by NES adapter, so reproduce as neutral. Launch edits set $02A8 and $0206 to 5 and 200. From lunar, skip remaining animation via PC $C63A with restored SP $FD (the orbit probe used SP $FB and was discarded). See forthcoming scenarios for precise replay.

### Round 1 disassembly handoff • pass-001 • incomplete

ROM classification: 100.00% (262147 / 262160 bytes classified; 13 bytes unknown).

Counts include the iNES header. Code 25,334. Non-code 236,813 including 105,456 Image and 28,944 Text. All 919 regions have structural evidence. No editorial audit yet. Sampled physical instruction starts 3,314, spanning 3,794 ordinary code bytes plus 3,162 additional bytes seen only under edits. Other code (18,378 bytes) static. Context aggregates checked against unique instruction counts per sample, zero aggregate drops. Detail intentionally discarded with capacity zero. Initial trace timed out, see scenarios.json for frame replay and budget.

Rocket Ranger, English, MMC1. No incoming leads. [Scenarios](scenarios.json) and [manual notes](gameplay.md) describe the menu, Atlantic battle and patches. File names under r1/ match routes, with PNG results and JSON contextual instruction evidence. Home snapshot r1/home.bin. Destination overrides set $029F after quoting Atlantic and before accept. Resulting battles exercised in banks 8/9/10, without claiming the quoted fuel or normal availability. Rocket Lab checks $C5C7..C5D8. From launch animation in lunar, exit to $C63A restoring SP $FD above nested waits and $C77B (stack bytes FC..FF = 39 C6 04 C1). The initial orbit trial retained one extra return and was superseded by landing. Guard and boss positive result countdown $02F1=1 tested via $88E4 and $A938, respectively. The latter interrupted the opening DAC clip sequence with a RAM edit while bank 13 was mapped. Victory led to The Girl and ending.png. Other encounter permutations unlikely to resolve skipped fragments.

Evidence scripts in r1/ use PRG-relative indices internally and include the 16-byte header in every map identity. Script bank shorthand is a 16 KiB pair number, lower pair [2b,2b+1] and fixed [30,31]. Fixed view omits variable low slots. See vectors.json, g.py, assets.py, review.py and propose.py. Inspect only, apply.py targets initial empty map. Vector discovery and manual direct flow through calls rely on reset MMC1 mode, $FB9C serial selector, NMI save/restore, and banked return contracts. $C10E menu table supplies the RAM JMP at $0700. The other RAM calls do not prove ROM execution. $D875 consumes inline records and alters the return address. Roles from $EAAC/$EB26 screen and $D679 stream readers, $D28C pattern pages, $FBF5 DAC, $D024/$D063 and report text. Some resources overlap in use, e.g. bank 8 $A4C0 upload ends inside the next screen and bank 9 $99C5 color reads straddle encoded tiles. Non-code gaps checked against neighboring flow, local references and record patterns. Generic data makes no claim to a complete layout.

Redirect candidates, physical offsets inclusive, no classified scope assumed. $25E09..25E10 (pair 9 $9DF9) has LDX #0 / STX $12 / AND #1 / BNE +0 directly before $9E01. $9DF4 branches around it, otherwise JMP $A4EC. Check analogous controller override paths and fall-in register contract. Isolated $60 bytes at $25693 (9:$9683 after two eight-value arrays), $280DE (10:$80CE), $2ED00 (11:$ACF0), $3C1B0 (fixed $C1A0), $3EC65 (fixed $EC55) have no supported direct entries. Compare homologous epilogues, skip branches, data lookups and indirect or computed returns. Single-opcode plausibility remains insufficient. No bank switch or gameplay route presently targets these gaps.

map.validate passed, state and current export match [pass-001 map](../maps/pass-001.json) SHA-256 ecd9af063242d13eb10cc60f8e6e6419140d9d382753b844f1f6dbe08963e004. [Verification](pass-001-verification.json) of [generated source](../generated/pass-001/game.asm) byte-identical SHA-256 fbcb40053bb4601b8b03e641aaff412a54d6ef0b2d3e738011e9d808a35f68c7. [Toolkit issues](toolkit-issues.md) NES-001 documents silent controller format mismatch and tested workaround.

|Physical 8 KiB|Code|Data incl. text and image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|0|8192|8192|0|
|11|0|8192|8192|0|
|12|912|7280|8192|0|
|13|0|8192|8192|0|
|14|0|8192|8192|0|
|15|0|8192|8192|0|
|16|3094|5098|8192|0|
|17|0|8192|8192|0|
|18|4700|3483|8183|9|
|19|1796|6396|8192|0|
|20|1531|6660|8191|1|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|1929|6262|8191|1|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|0|8192|8192|0|
|27|0|8192|8192|0|
|28|0|8192|8192|0|
|29|0|8192|8192|0|
|30|6750|1441|8191|1|
|31|4622|3569|8191|1|

## Round 1 • commentary started

Input pass-001 verified, 13 bytes unresolved, no incoming lead IDs. [Disassembly handoff](r1/handoff.md).

Round 1 commentary output on unchanged pass-001, byte-identical [verification](../commentary/verification.json), refreshed reading copy, 925 entries and 1,011 units. [Handoff](r1/commentary.md) passes six residual questions without lead IDs. Final editorial audit pending.

## Round 1 • redirect started

Input pass-001 and round 1 commentary, no incoming IDs.

### Round 1 redirect • pass-001 • r1-gaps

[Review](redirect/r1-gaps/review.md) and [handoff](redirect/r1-gaps/handoff.md). No map changes or accepted bytes. Counts, bank table, annotation and verification from pass-001 unchanged. [Leads](leads.json) adds R1-raid and R1-outcome ready (9 static bytes proposed), R1-airship, R1-box, R1-boss and R1-loss blocked (four isolated bytes). Compared mask/branch and outcome homologs, nearby operands and stack returns. Sampled active boss, attack, loss and flash paths artificially, 4,022 physical starts total across [scenarios](scenarios.json). NES-001 unchanged.

## Round 2 • disassembly started

Input pass-001. Review R1-raid and R1-outcome per [redirect](redirect/r1-gaps/handoff.md).

### Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

25,343 code and 236,813 non-code. All 921 regions have evidence. [Review and handoff](r2/handoff.md) and [leads](leads.json). R1-raid verified at $25E09–25E10 from sampled-pad suppression and timer mask with BNE +0. R1-outcome verified at $3EC65 from the identical eight-byte parallel story exit and its JMP to $EE11. Nine new Static bytes. Reachability unresolved. All previous annotations preserved. R1-airship $25693, R1-box $280DE, R1-boss $2ED00 and R1-loss $3C1B0 blocked individually. Inter-code interval comparison strengthens a repeated return interpretation without resolving the separator alternative.

Reused [progression](scenarios.json) through active boss, victory and defeat after edits, ordinary base and zeppelin. No new replay or state changes in the emulator. Observations still cover 4,022 physical starts and 8,431 bytes (3,794 ordinary, 4,637 additional artificial). No supported input or state selector for the residuals. Current-source commentary refresh and audit pending.

map.validate passed. State, current export and [checkpoint](../maps/pass-002.json) SHA-256 3c28eec771542057469edd09e0d0413d840987da1e9a940064b82253eb43e3ed. [Generated source](../generated/pass-002/game.asm) [verified](pass-002-verification.json) byte-identical SHA-256 fbcb40053bb4601b8b03e641aaff412a54d6ef0b2d3e738011e9d808a35f68c7. [Toolkit](toolkit-issues.md) NES-001 controller format workaround stands, no new findings.

|Physical 8 KiB|Code|Data incl. text and image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|0|8192|8192|0|
|11|0|8192|8192|0|
|12|912|7280|8192|0|
|13|0|8192|8192|0|
|14|0|8192|8192|0|
|15|0|8192|8192|0|
|16|3094|5098|8192|0|
|17|0|8192|8192|0|
|18|4708|3483|8191|1|
|19|1796|6396|8192|0|
|20|1531|6660|8191|1|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|1929|6262|8191|1|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|0|8192|8192|0|
|27|0|8192|8192|0|
|28|0|8192|8192|0|
|29|0|8192|8192|0|
|30|6750|1441|8191|1|
|31|4623|3569|8192|0|

## Round 2 • commentary started

Input [pass-002](r2/handoff.md), R1-raid and R1-outcome now static code. Carry reviewed material from round 1.

Round 2 [commentary](r2/commentary.md) verified byte-identical on pass-002, 925 entries and 1,013 units, no new IDs. Reading copy refreshed.

## Round 2 • redirect started

Input pass-002, review residual R1-airship, R1-box, R1-boss and R1-loss in light of unbiased interval control and newly accepted evidence.

### Round 2 redirect • pass-002 • r2-exits • incomplete

[Rejection review](redirect/r2-exits/review.md) and [handoff](redirect/r2-exits/handoff.md). Compared branch skips, relocated loop endings and paired array extents after the pass-002 interval control. Pair 6 sound calls match the loss helper placement, but their trailing returns are the countdown exits. Loss returns early. Matched guard and boss win endings are single. No recurring branch over JMP plus one byte, no common coordinate trailer. [Lead history](leads.json) updates R1-loss, R1-box, R1-boss and R1-airship, none ready. No proposals or acceptance. Pass-002 annotation, bank counts, four unknown bytes, scenarios and both byte-identical rebuilds unchanged. No new toolkit findings, one nonblocking missing feature [NES-001](toolkit-issues.md). Final editorial audit pending.

### Coordinator rejection review and final acceptance started

I checked the [primary comparisons](redirect/r2-exits/layout.txt), [prior entries](redirect/r1-gaps/comparison.txt) and corresponding source at pass-002 against the [review](redirect/r2-exits/review.md). Accepted the exhaustion reasoning. The three isolated code gaps all being $60 favors an exit convention but does not separate intentionally redundant instructions from a repeated delimiter. The sound BMI consumes its final RTS whereas the loss countdown returns early. The call distance duplicates the gap measurement. The unique boss skip lacks a parallel call and return pattern, and the win analogues have only one return. These lack the same paired function and exact suffix present for R1-outcome. The airship mask and signed geometry stop the array claim at sixteen, leaving both a trailer and a separate return plausible. No entry requirement imposed. Direct bypasses and prior bank-aware operand checks give no further discriminating gameplay route or narrower interval. No ready IDs. Terminal classification incomplete, four bytes unresolved. Final editorial acceptance on pass-002 pending.

### Terminal handoff • round 2 • pass-002

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Incomplete after rejection review. [Terminal summary](terminal.md) records all six lead dispositions, four physical offsets and contexts. No pending phase or actionable leads. [Editorial audit](../commentary/audit.json) passed on the corrected source and source-relative inventory links, 925 regions and 1,013 units. [Reading copy](../commentary/reading-after.asm) refreshed. Both [checkpoint](pass-002-verification.json) and [commentary verification](../commentary/verification.json) byte-identical. Store and portable map validate. [Archive choices](../archive-options.json) preserve conclusions and handoffs and omit only superseded instruction copies. No archive executed. NES-001 remains nonblocking.

## Round 3 • disassembly started

Resumed [pass-002](../maps/pass-002.json) after the [terminal review](terminal.md). User authorized a batch exception to structural proof for the exact four residual bytes only. State and current map matched pass-002 byte for byte. Physical complement checked before annotation, including the header.

### Round 3 disassembly • pass-003 • complete under batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly waived structural proof for the exact final four bytes in this batch. Before map.annotate, the union of non-Unknown physical regions left exactly `[[153235,1],[164062,1],[191744,1],[246192,1]]` as decimal [offset,length] pairs including the iNES header, four bytes within the ten-byte cap. The saved state and current export matched pass-002. All four bytes are $60. Each could be a spare RTS or a non-code separator or trailer. Their meaning and code-versus-data status remain unresolved. IDs 922–925 use generic Data with Manual provenance, confidence 0, no label or execution view. No prior annotation changed.

|Lead|ID|File offset|CPU alias|Effective PRG banks|Reason ambiguity persists|
|---|---:|---|---|---|---|
|R1-airship|922|$25693|$9683|18 19 30 31|Both signed axes end before it.|
|R1-box|923|$280DE|$80CE|20 21 30 31|The win path already returns.|
|R1-boss|924|$2ED00|$ACF0|22 23 30 31|One path jumps away and the other skips it.|
|R1-loss|925|$3C1B0|$C1A0|variable variable 30 31|The timer exits early and the flash loop jumps away.|

Evidence-backed classification remains 262,156 bytes, comprising 25,343 code and 236,813 non-code. The other four count only by user authorization. All 925 regions have evidence fields. The [prior review](redirect/r2-exits/review.md) and [lead history](leads.json) stand. No new control or consumer evidence, gameplay, or reachability claims. [Execution coverage](scenarios.json) remains 4,022 instruction starts and 8,431 bytes, 4,637 only with edits. [Toolkit issues](toolkit-issues.md) unchanged, NES-001 nonblocking, no new findings.

Internal validation passed before and after annotation. Saved state and exported map both passed stock validation and match [pass-003](../maps/pass-003.json), SHA-256 `3e0f919e3da21bf29d1ed7377f66c0a83794310f752df62871edcc6e526d4db5`. [Generated rebuild](pass-003-verification.json) byte-identical to the unchanged input. Commentary and editorial review must use this checkpoint.

|Physical 8 KiB PRG|Code|Supported non-code|Manual exception|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|0|8192|0|8192|0|
|1|0|8192|0|8192|0|
|2|0|8192|0|8192|0|
|3|0|8192|0|8192|0|
|4|0|8192|0|8192|0|
|5|0|8192|0|8192|0|
|6|0|8192|0|8192|0|
|7|0|8192|0|8192|0|
|8|0|8192|0|8192|0|
|9|0|8192|0|8192|0|
|10|0|8192|0|8192|0|
|11|0|8192|0|8192|0|
|12|912|7280|0|8192|0|
|13|0|8192|0|8192|0|
|14|0|8192|0|8192|0|
|15|0|8192|0|8192|0|
|16|3094|5098|0|8192|0|
|17|0|8192|0|8192|0|
|18|4708|3483|1|8192|0|
|19|1796|6396|0|8192|0|
|20|1531|6660|1|8192|0|
|21|0|8192|0|8192|0|
|22|0|8192|0|8192|0|
|23|1929|6262|1|8192|0|
|24|0|8192|0|8192|0|
|25|0|8192|0|8192|0|
|26|0|8192|0|8192|0|
|27|0|8192|0|8192|0|
|28|0|8192|0|8192|0|
|29|0|8192|0|8192|0|
|30|6750|1441|1|8192|0|
|31|4623|3569|0|8192|0|

[Round 3 handoff](r3/handoff.md) • [Historical pass-002 terminal assessment](terminal.md)

## Round 3 commentary • pass-003

[All 925 entries and 1,013 units reviewed](r3/commentary.md). Rechecked the four Manual Data boundaries and their neighbors. Roles remain unresolved. Preserved round 2, rebuilt byte-identically and refreshed the reading copy. Final audit pending at handoff.

## Round 3 redirect • pass-003

[Closure verified](redirect/r3-closure/handoff.md). All 262,160 bytes covered, zero unknown. Four Manual Data bytes count by user exception only. Their roles remain unresolved. [Lead history](leads.json) preserved with an empty pass, no ready leads and no new execution claims. Final audit pending.

## Round 3 • terminal handoff • pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Final conclusions](r3/terminal.md) supersede the historical round 2 coverage count. 262,156 evidence-backed bytes and four user-authorized Manual Data exceptions. All prior regions preserved. No new or ready leads. [Checkpoint](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) passed byte-identically. All 925 physical entries and 1,013 units reviewed, reading copy refreshed. Store and portable map validated. [Archive selections](../archive-options.json) retain the exception and phase handoffs. No archive performed. [Toolkit report](toolkit-issues.md) unchanged, one nonblocking missing feature NES-001.
