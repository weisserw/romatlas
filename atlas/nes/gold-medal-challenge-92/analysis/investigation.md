# Investigation ledger

At initialization — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 76.30% (200026 / 262160 bytes classified; 62134 bytes unknown).

Capcom’s Gold Medal Challenge ’92. 1,171 annotated regions cover 12,981 code bytes and 187,045 data bytes, including CHR and text. 3363 distinct physical opcode starts sampled. 7,151 observed instruction bytes including operands, 5,830 statically inferred code bytes. Execution and review are separate. No incoming leads. No full editorial review in this phase.

|Storage|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|1335|3837|5172|3020|
|PRG 01|285|3293|3578|4614|
|PRG 02|866|40|906|7286|
|PRG 03|718|176|894|7298|
|PRG 04|302|8|310|7882|
|PRG 05|143|5539|5682|2510|
|PRG 06|366|56|422|7770|
|PRG 07|877|126|1003|7189|
|PRG 08|101|6394|6495|1697|
|PRG 09|15|5646|5661|2531|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|1529|6422|7951|241|
|PRG 13|136|7710|7846|346|
|PRG 14|3360|210|3570|4622|
|PRG 15|2948|116|3064|5128|
|CHR 00–15 each|0|8192|8192|0|
|Entire image|12981|187045|200026|62134|

[Verified baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both rebuilt byte-identically. map.validate passed, [state](state.json) saved, [current export](../maps/current.json) and [checkpoint](../maps/pass-001.json) SHA-256 063cddcb7bf83a9d0dbdcb40be945537bd8d6c9335677f7c19c91b1bcbbdd81f. [Assembly](../generated/pass-001/game.asm). Input SHA-256 unchanged. [Unknown half-open file intervals](r1/unknown.json), 219 gaps. [Toolkit report](toolkit-issues.md) has one confirmed NES input documentation mismatch, worked around, no blocker.

[Scenarios](scenarios.json) and [trace summaries](../traces/r1/routes.jsonl) record frames, banks, effective inputs and artificial branches. Natural relay reached [FOUL](../traces/r1/dash.png), retry added no sampled PCs. Tournament reached backup selection. Artificial page/row branches confirmed high jump, freestyle and vault. Transition through $CDF7 after patching $8D reached [marathon](../traces/r1/latecommentary.png) and [STAFF credits](../traces/r1/closing2.png). No natural completion claimed. Details discarded by design, zero aggregate drops in recorded steps. Each .ctx row stores file offset, CPU PC, effective PRG slots and hits. Overlapping cumulative captures are unioned by physical offset.

[Discovery](r1/vectors.json) returned 34 candidates without truncation or diagnostics. [Static review](r1/study.py) and [predecessors](r1/paths.json) combine vectors, fetches and paired 46-word $C7E4 scene dispatches. $C36E installs X/Y into the low slots. $C80D adjusts the outer return by two, separating inline words at 279 callers. Bank 10/11 sprite directories resolve 446 words to exactly 405 counted record boundaries. [Checks](r1/records.py). [Additional data review](r1/finish.py) checked audio driver indexed bases, timer periods, palette phase, repeated map rows, adjacent routines and conflicting control-flow evidence. Generic data retains unresolved layout. A final boundary check excluded LDA at $D2B3 from EventGroups. Scripts document this pass, do not rerun annotation on populated state.

Next investigate $FC94 task words and $FC11 scheduler, especially PRG 6/7. Many task scripts embed native callbacks and selectors. Distinguish VM records from code before continuing through these barriers. Recover exact continuation contracts for unproved JSR returns and inspect screen records and English text in 2/3. Remaining unreviewed gaps mix code, scripts and data. This is an easy-gain handoff, not terminal exhaustion.

## Round 1 redirect • pass-001 • five ready leads

[Combined handoff](redirect/r1-vm/findings.md) and [exact ledger](redirect/r1-vm/ledger.json). No previous leads. Added R1-native, R1-scripts, R1-graphics, R1-tables and R1-overlap to [leads](leads.json). Input and output remain 200,026 classified bytes, 62,134 unknown across 219 gaps. No accepted changes in redirect. The proposal covers 62,129 bytes in disjoint units plus one additional byte through review of a previous PHP entry. If accepted, four bytes remain at file $47EE..47F0 and $1FC6F. Evidence for these isolated bytes remains ambiguous. Review connected native and VM flows together, then graphics, tables and alternate entry. [Observed](redirect/r1-vm/observed.json) includes 58 new physical fetch starts (126 instruction bytes) on debugger-edited [hurdle and medley routes](scenarios.json). Remaining proposals static. No new toolkit issues. [NES-001](toolkit-issues.md) remains a confirmed nonblocking input documentation mismatch, worked around using full arrays. Rebuild and validation remain with disassembly.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

All 3,418 mapped regions carry structural evidence. Gained 62,132 bytes. 3,435 distinct physical opcode starts sampled across saved routes. Observed regions cover 7,277 instruction bytes including operands. 33,027 more code bytes are static. New commentary review and final editorial acceptance pending.

|Storage|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|2755|5437|8192|0|
|PRG 01|1557|6635|8192|0|
|PRG 02|2956|5235|8191|1|
|PRG 03|3048|5144|8192|0|
|PRG 04|3100|5092|8192|0|
|PRG 05|939|7253|8192|0|
|PRG 06|5292|2900|8192|0|
|PRG 07|4803|3389|8192|0|
|PRG 08|716|7476|8192|0|
|PRG 09|1171|7021|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|1628|6564|8192|0|
|PRG 13|136|8056|8192|0|
|PRG 14|6392|1800|8192|0|
|PRG 15|5811|2380|8191|1|
|CHR 00–15 each|0|8192|8192|0|
|Entire image|40304|221854|262158|2|

[Five lead outcomes](leads.json), [independent checks](r2/check.py), [annotations](r2/apply.py), [original ledger](redirect/r1-vm/ledger.json) and [consumer evidence](redirect/r1-vm/findings.md). No unchanged retries warranted.

- R1-native verified (+27,750). Independent toolkit decode agreed with the lengths of all 11,925 proposed instructions. Branches, calls, 214 inline words and synthetic returns agree with the control graph. PRG 2/3 precedes the three new fixed-to-low jumps. Isolated routines match neighboring field, stack and continuation contracts.
- R1-scripts verified (+15,593). All 5,435 commands fit handler operand widths and successor boundaries. $E497 uses 78 biased words. Selector lists stop at independently supported targets. $F35E switches to 0/1 for the $8C3B and $8D25 callbacks, then $F387 restores the saved pair.
- R1-graphics verified (+11,989). All 46 scene pointers resolve to compatible split counts. Checked indexed rectangles, row repetition and terminated screen writes against the PPU consumers. The final event name uses the first $FF of the adjacent uniform suffix.
- R1-tables verified (+6,797). Directory destinations, 18 score groups, five-byte parameter strides and both additive checksums agree. Indexed patterns retain generic Data where subdivision or use remains unclear.
- R1-overlap verified (+1). Replaced the primary PHP decode at file $901E with the operand of CMP at $901D. Script $8506 invokes $9004, and the repeated load, store and CMP at $9012 confirms the boundary. Kept the alternate PHP entry in the map comment. Its unmatched push before RTS leaves actual use in doubt.

Connected gain of two bytes at file $47EF..47F0 in PRG 2/3. A0 B0 matches the suffix at $43DB and the sequence at $4A7C. LDY falls into a $22 jam at the independently addressed screen record. BCS would consume that record's high byte and branch into the last operand of a child command at $4814. Neither address has a direct or branch entry. Generic static data suffices without assigning a particular coordinate layout.

[Two unresolved single bytes](r2/unknown.json) are $47EE (pair 2/3 $87DE) after RTS and $1FC6F (fixed $FC5F) after JMP $FD09. Each is $60. Neither has fallthrough, a direct branch or a matching address word. The first might extend the positions or supply a separate return. The second could be an orphan return or placeholder. No calling convention distinguishes them yet. Redirect should challenge these alternatives against comparable tail-transfer and table boundaries. Forced PC tests would assume the missing entries.

Reused the [progression checklist](scenarios.json) including relay, tournament, varied event families, marathon and STAFF credits. The [hurdles and medley routes](redirect/r1-vm/routes.jsonl) added 58 newly classified fetch starts (126 bytes) under debugger edits. No natural selection inferred. Further event permutations offer no identified path to the isolated bytes. No new emulator edits.

map.validate passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) agree. [Verification](pass-002-verification.json) rebuilt [assembly](../generated/pass-002/game.asm) byte-identically. Map SHA-256 7b201053c409e27e3a3d53831fa85db06d418b54c11c95d4c84917375eaba1c5. Prior commentary preserved separately. [Toolkit report](toolkit-issues.md) retains one confirmed NES input documentation mismatch, no blocker or new issue.

Of 72 additional distinct sampled PCs, 14 were already inside pass-001 static code. Those regions retain their original Static provenance. The other 58 starts account for the new Observed regions.

## Round 2 redirect • pass-002 • one ready lead

[Handoff, exact complement and rejection review](redirect/r2-returns/findings.md). Added [R2-menu-coordinates](leads.json). Four independent script stores assemble X and Y pointers. Their 1×2 grid and native attribute consumer support one additional static data byte at file $47EE. Proposed +1, accepted +0. Unchanged 262,158 of 262,160 classified, 40,304 code and 221,854 data. The fixed $1FC6F remains ambiguous after checking split transfers, stack adjustment and 17 analogous return boundaries. No new execution, map edits or toolkit findings. [NES-001](toolkit-issues.md) remains nonblocking. Return the lead to disassembly.

## Round 3 disassembly • pass-003 • incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

|Storage|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|2755|5437|8192|0|
|PRG 01|1557|6635|8192|0|
|PRG 02|2956|5236|8192|0|
|PRG 03|3048|5144|8192|0|
|PRG 04|3100|5092|8192|0|
|PRG 05|939|7253|8192|0|
|PRG 06|5292|2900|8192|0|
|PRG 07|4803|3389|8192|0|
|PRG 08|716|7476|8192|0|
|PRG 09|1171|7021|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|1628|6564|8192|0|
|PRG 13|136|8056|8192|0|
|PRG 14|6392|1800|8192|0|
|PRG 15|5811|2380|8191|1|
|CHR 00–15 each|0|8192|8192|0|
|Entire image|40304|221855|262159|1|

[R2-menu-coordinates](leads.json) verified (+1 static data byte). [Independent check](r3/check.py) and [annotations](r3/apply.py) agree with the [redirect evidence](redirect/r2-returns/findings.md). Scene 6 maps [2,3,14,15]. The $885C script writes each pointer byte separately, explaining why the prior word scan missed $87DE. $8329 resets the cursor via $C839 and draws before any movement. $C847 wraps at width one and height two. $83A4 reads Y through $D5 and X through $D3, with the column transferred to Y. Thus file [$47EE,$47EF) is X and [$47EF,$47F1) is Y. The BCC at $47E4 targets the distinct prior RTS. Independently, both text runs at $47F1 fit the four 16-pixel blocks painted by $C6F5 from X=96. RESULT starts at tile (13,20) and RANKING at (12,22), matching Y=160 and 176. Named both axes and the write list. No natural scene selection inferred. Revisit only on conflicting evidence.

[Only gap](r3/unknown.json) is file [$1FC6F,$1FC70), fixed bank 15 $FC5F [*,*,14,15]. Rechecked [tail bytes and comparison set](redirect/r2-returns/results.txt) against RunTasks, HideUnusedSprites and ClearTasks. JMP $FD09 leaves no return here and the sprite loop returns to the earlier caller. Unlike the 17 mapped examples there is no separate entry contract. A leftover RTS and a spare byte remain plausible. No pattern justifies generic data. Retain the [rejection review](redirect/r2-returns/findings.md) unless new evidence discriminates them.

All 3,419 classified regions have evidence. Reused [progression](scenarios.json) including later marathon, STAFF, hurdles and medley. No new shortcut targeting the gap or distinct unvisited milestone identified. No new execution or edits to emulator state. 3,435 sampled opcode starts, 7,277 Observed code bytes and 33,027 Static code bytes unchanged. Commentary should refresh $87DE–$87F4 and ScriptFill30 at $885C, reusing prior review elsewhere. No commentary files changed. Editorial acceptance pending.

map.validate passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) match with SHA-256 9c0c0384de659498b5b2ebc16eca428f796e4259c0994094bbb177274b8d2b19. [Verification](pass-003-verification.json) rebuilt [source](../generated/pass-003/game.asm) byte-identically. [NES-001](toolkit-issues.md) remains one confirmed nonblocking input documentation mismatch. No new issues.
