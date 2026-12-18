# Disassembly progress

At initialization — Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no input checkpoint or incoming leads. Baseline and first classification pending.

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

## Round 1 — commentary active

Input pass-001, no incoming or outgoing lead IDs from disassembly. Full current-source review pending.

## Round 1 commentary • pass-001 • current-source readability complete

No incoming or outgoing formal lead IDs. Classification unchanged at 76.30% (200026 / 262160 bytes classified; 62134 bytes unknown). All 838 code regions (5,925 instructions), 333 classified data/text/image regions and 219 unknown intervals received source review. [Assembly](../commentary/source/game.asm), [review and limitations](../commentary/progress.md), [fresh byte-identical verification](../commentary/verification.json), [refreshed reading copy](../commentary/reading-after.asm). No classified readability backlog. Final editorial acceptance pending.

[Redirect questions](../commentary/uncertainties.md) give specific tests for the task decoder, script/native return paths and scene header lengths. Start with the RTS-biased table at $E3D1 and the $FC94 script seeds, then check PRG 0’s scene and screen formats. Scene IDs and field mechanics are documented where precise game meanings remain uncertain. No structural edits.

## Round 1 — redirect active

Verified pass-001 commentary source digest matches the fresh rebuild. No prior lead IDs. Investigate script handlers, scene records and other supported avenues from this checkpoint.

## Round 1 redirect • pass-001 • five ready leads

[Combined handoff](redirect/r1-vm/findings.md) and [exact ledger](redirect/r1-vm/ledger.json). No previous leads. Added R1-native, R1-scripts, R1-graphics, R1-tables and R1-overlap to [leads](leads.json). Input and output remain 200,026 classified bytes, 62,134 unknown across 219 gaps. No accepted changes in redirect. The proposal covers 62,129 bytes in disjoint units plus one additional byte through review of a previous PHP entry. If accepted, four bytes remain at file $47EE..47F0 and $1FC6F. Evidence for these isolated bytes remains ambiguous. Review connected native and VM flows together, then graphics, tables and alternate entry. [Observed](redirect/r1-vm/observed.json) includes 58 new physical fetch starts (126 instruction bytes) on debugger-edited [hurdle and medley routes](scenarios.json). Remaining proposals static. No new toolkit issues. [NES-001](toolkit-issues.md) remains a confirmed nonblocking input documentation mismatch, worked around using full arrays. Rebuild and validation remain with disassembly.

## Round 2 — disassembly active

Input pass-001. Independently review R1-native, R1-scripts, R1-graphics, R1-tables and R1-overlap from redirect/r1-vm.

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

## Round 2 — commentary active

Input pass-002 after all five R1 leads verified. Preserve pass-001 commentary before preparing changed baseline. Two isolated bytes remain unknown.

## Round 2 commentary • pass-002 • current source reviewed

Preserved [pass-001 commentary](round-1/commentary/) before fresh verified preparation. [Handoff](../commentary/progress.md) covers 3,420 physical ranges, 17,850 native instructions and 5,435 script commands. [Verification](../commentary/verification.json) reproduced the input byte-for-byte. [Reading copy](../commentary/reading-after.asm) refreshed. No pending classified ranges or new toolkit issues. Editorial acceptance still pending. [Redirect questions](../commentary/uncertainties.md) concern file $47EE and $1FC6F. These two single bytes remain unknown. The primary CMP and alternate operand entry are documented separately.

## Round 2 — redirect active

Input pass-002 after full current-source commentary and fresh matching rebuild. No open R1 IDs. Reassess the two residual bytes and alternate entry under evidence-policy.md.

## Round 2 redirect • pass-002 • one ready lead

[Handoff, exact complement and rejection review](redirect/r2-returns/findings.md). Added [R2-menu-coordinates](leads.json). Four independent script stores assemble X and Y pointers. Their 1×2 grid and native attribute consumer support one additional static data byte at file $47EE. Proposed +1, accepted +0. Unchanged 262,158 of 262,160 classified, 40,304 code and 221,854 data. The fixed $1FC6F remains ambiguous after checking split transfers, stack adjustment and 17 analogous return boundaries. No new execution, map edits or toolkit findings. [NES-001](toolkit-issues.md) remains nonblocking. Return the lead to disassembly.

## Round 3 — disassembly active

Input pass-002. Review R2-menu-coordinates and adjacent data. Preserve the fixed-byte review.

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

## Round 3 — commentary active

Input pass-003, R2-menu-coordinates verified. Carry pass-002 review and update changed dependencies.

## Round 3 commentary • pass-003 • current source reviewed

Preserved [pass-002](round-2/commentary/). [Handoff](../commentary/progress.md) covers 3,420 ranges and 3,268 named units, including the new menu coordinates and shared script dependencies. No classified ranges deferred. Fresh [verification](../commentary/verification.json) matched the input byte-for-byte and [reading copy](../commentary/reading-after.asm) was refreshed. [One unknown](../commentary/uncertainties.md) at file $1FC6F. No new toolkit issues. Final editorial acceptance pending.

## Round 3 — redirect active

Input pass-003, no outstanding ready IDs. Reuse the R2 review where unchanged and check the final residual against current evidence.

## Round 3 redirect • pass-003 • incomplete

[Review and handoff](redirect/r3-fixed/findings.md) confirmed the unchanged transfer evidence and tested the aligned separator hypothesis against other PRG 15 region starts. No comparable fill found. Only file [$1FC6F,$1FC70) remains ambiguous. 262,159 classified, zero proposed or accepted, no ready leads. Both rebuilds verified. Pending coordinator review.

## Round 3 — coordinator rejection review and final acceptance

I inspected the [transfer evidence](redirect/r2-returns/results.txt), the [alignment checks](redirect/r3-fixed/results.txt), both rejection reviews and the actual scheduler, task clear and sprite loop. Reproduced the complement and alignment results before final editing. The final JMP reuses the stack. Its callee hides entries at stride four then returns, with no path back to the intervening byte. The independent entries for the 17 adjacent return examples explain why those were accepted. The word searches alone would miss a split address like the menu pointer, but the split stores, synthetic returns and indirect transfer families reviewed here provide no such contract. A separate or vestigial return remains possible. The aligned examples show ordinary reachable returns, without a consistent filler pattern. Neither a single opcode nor alignment distinguishes these alternatives. I accept [terminal incomplete](redirect/r3-fixed/findings.md) for structural work. Final editorial checks and verification follow on pass-003. No new leads.

## Terminal handoff • pass-003 • classification incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rounding hides the remaining byte at file $1FC6F, CPU $FC5F. The internal complement and evidence check confirms 40,304 code bytes and 221,855 non-code bytes. All six [leads](leads.json) verified. The [rejection review](redirect/r3-fixed/findings.md) stands. The historical redirect comparisons refer to the source before final editorial changes. No new structural lead arose. Natural tournament completion was not demonstrated. The [scenario checklist](scenarios.json) distinguishes ordinary input from artificial progression.

Both configured store and map validators passed. The [final checkpoint](../maps/pass-003.json), current export, internal store and frozen inputs share digest 9c0c0384de659498b5b2ebc16eca428f796e4259c0994094bbb177274b8d2b19. [Checkpoint verification](pass-003-verification.json) and [editorial audit](../commentary/audit.json) match the original ROM byte-for-byte. The [final editorial review](../commentary/editorial-audit.md) accepted 3,420 regions and 4,136 unit records. Confirmed [reading copy](../commentary/reading-after.asm) matches the [maintained source](../commentary/source/game.asm). [NES-001](toolkit-issues.md) remains the sole nonblocking documentation mismatch. [Options](../archive-options.json) select ten additional research and handoff documents and omit six superseded instruction copies. No archive, cleanup or publication performed.

## Round 4 disassembly • pass-004 • user-authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Independently verified the exact pass-003 physical complement `[[130159,1]]`. At the user's direction, map.annotate added only file [$1FC6F,$1FC70), fixed PRG 15 $FC5F [*,*,14,15], as unlabeled generic Data, Manual, confidence 0. Meaning unknown. The [prior review](redirect/r3-fixed/findings.md) still permits a separate or vestigial RTS or a spare byte. The exception closes map coverage without new structural or reachability evidence. All 3,419 prior regions are unchanged. No new gameplay or research. All six [leads](leads.json) remain verified, none ready.

Verified contiguous coverage with 40,304 code and 221,856 non-code bytes, including the one manual exception. PRG 15 now has 5,811 code and 2,381 non-code bytes. Header 16/16, PRG 00–15 and CHR 00–15 each 8,192/8,192, zero unknown throughout. Internal and exported validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-004.json) share SHA-256 4d7928490ff99ab8ae63ea878860ecd259fce547b564bc38e1f5e30fa84c4957. [Rebuild](pass-004-verification.json) matched the unchanged input byte-for-byte. [NES-001](toolkit-issues.md) remains nonblocking. No new issues. Commentary handoff concerns only the manual byte and current coverage.

## Round 4 commentary • pass-004 • current source reviewed

[Handoff](../commentary/progress.md) covers all 3,420 ranges and 4,136 unit records. Preserved [pass-003 editorial findings](round-3/commentary/editorial-audit.md). Updated the source at file $1FC6F to explain the user-directed Manual Data classification and [unresolved role](../commentary/uncertainties.md). No review gaps, new leads or toolkit issues. [Rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial acceptance pending.

## Round 4 redirect

Verified pass-004 against pass-003 and the [commentary handoff](../commentary/progress.md). All 3,419 prior regions match exactly. The 3,420 current regions cover [0,262160) contiguously. Unknown complement `[]`. The sole addition `[[130159,1]]` is unlabeled Manual Data by user waiver only, confidence zero, meaning unknown. No bytes proposed or accepted in redirect. All six [leads](leads.json) remain verified, none ready.

The [rejection review](redirect/r3-fixed/findings.md) still applies at fixed PRG 15 $FC5F [*,*,14,15]. The [jump and return](redirect/r2-returns/results.txt) exclude fallthrough, and [alignment](redirect/r3-fixed/results.txt) supplies no fill convention. No independent entry distinguishes a separate or vestigial RTS from a spare byte. No structural premise or reachability evidence changed. Reused [late gameplay](scenarios.json) including marathon, hurdles, medley and torch to STAFF. No natural tournament completion claim, new actionable avenue or replay. Final editorial audit pending.

## Round 4 terminal handoff • pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [manual exception](manual-fallback.md) accounts for one byte of this total. Structural evidence covers 262,159 bytes. The user authorized generic Manual Data for exactly `[[130159,1]]`. The prior rejection stands because a tail jump rules out fallthrough but leaves a separate or vestigial return and a spare byte possible. No new reachability claim. No ready [leads](leads.json) or further research scheduled.

The configured store and map validators passed. [Pass-004](../maps/pass-004.json), export, store and both commentary baselines match. The [checkpoint](pass-004-verification.json) and [strict editorial audit](../commentary/audit.json) rebuilt byte-identically to the unchanged input, SHA-256 fbc97509e900f52142360e421b0773bcab6eea423186e2528ac4540f97272acd. [Final review](../commentary/editorial-audit.md) covers 3,420 ranges and 4,136 unit records. Verified the refreshed [reading copy](../commentary/reading-after.asm) against the [source](../commentary/source/game.asm).

Checked the archive script’s document selection rules. [Options](../archive-options.json) preserve the game metadata and fallback record, select 14 additional documents and omit nine historical instruction copies. All Markdown paths accounted for. [NES-001](toolkit-issues.md) remains one confirmed nonblocking API documentation mismatch. No new issues. Local handoff complete. No archive, cleanup or publication performed.
