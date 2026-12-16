# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input initialized workspace, no checkpoint or ready leads. Baseline pending. Disk 24 GiB available, scratch absent.

### D1 evidence checkpoint, before annotation

Raw baseline validated, byte-identical [report](baseline-verification.json). NES Maniac Mansion USA, PRG MD5 3905799e081b80a61d4460b7b733c206. [Resource checks](d1/rescheck.py) verify 225 room/script size words and all 42 tile streams. Adjacent title ranges in ScummVM overlap, use local boundaries. [Control-flow investigation](d1/scan.py) identifies 109 distinct handler targets from $C423 dispatch high/low arrays $FD97/$FE97 and its generated cartridge RAM JSR at $7EE1. [Runtime roots](d1/boot.ctx), [intro](d1/intro.ctx), [selection](d1/team.ctx), [routes](d1/routes.jsonl). Chose kids 3 and 4 and reached driveway naturally. Scripts 63 and 125 promising for artificial outcome/encounter on $C3FD scheduler entry via $C582 with A=script number. No incoming leads. Map annotation and pass checkpoint pending.

## D1 • pass-001 • incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

950 annotated regions with evidence. Code 21395, non-code 240759 including header. Execution separate: 5266 natural ROM opcodes (11886 bytes including operands), 141 further artificial-only ROM opcodes (328 bytes). [Scenarios](scenarios.json), [game sources](gameplay.md), [raw baseline](baseline-verification.json), [verified checkpoint](pass-001-verification.json), [map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [state](state.json). RPC validate/save/export and CLI validate/generate/verify passed, byte_identical true, map SHA256 0c78c28280569c6f95319c8017ecf609b8b991080c12d136c7621f9dd6fb57e1. Commentary and editorial audit pending. No incoming lead IDs or attempts. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk at handoff 24 GiB available, scratch 12 KiB.

Trace windows in analysis/d1/*.ctx contain roots and summary, capacity zero discards details deliberately, aggregate drops zero. Unique ROM opcode starts and incremental union in listed order: boot 386 (+386), intro 1871 (+1844), team 1975 (+534), start 3589 (+1783), walk 2303 (+719), room7 979 (+6), room51 979 (+0), script63 1822 (+77), script124 2346 (+58), script126 1431 (+0). Trace off for intermediate waits. The first startup timeout is partial evidence only, uninterrupted controller route independently recorded in scenarios. RAM execution excluded. Natural title, portraits, driveway, Go To, save menu. Artificial kitchen, Meteor chamber, Fred control room, front-door and talk-show ending sequences via scheduler contract. Purple encounter unresolved. See [routes](scenarios.json) for snapshots, exact edits, limits and remaining milestones. Interleaved d1/routes.jsonl is supplementary, not a single timeline.

[Static checks](d1/proof.py) and [resource checks](d1/rescheck.py) match ScummVM USA metadata against all populated room, script, costume, sound and tile addresses, 225 exact length words and 42 RLE streams. Counts derive from byte counts or 256 tiles for zero and high-bit literal versus repeated runs. Title metadata overlaps, so use two actual descriptors at $A437, local $9F5C control stream, distinct starts file $2711 and $325D, final palette then FF terminator/fill at $3C2B. Bank prefixes at $8000 are separated from their indexed $8001 starts. Uniform tails and repeated interstitial patterns classified after reviewing adjacent resources and code conflicts. [Annotations](d1/annot.py) are the exact range ledger. Scripts are interpreted data.

Reset $D799 with [0,1,30,31], NMI $E362 via ($72D9), IRQ word $FFFF not a code root. Static discover_context budget 3000 returned 10 candidates and indirect NMI diagnostic. [Observed-context sample](d1/discovery.json) from walk $C423 capped at 2000, unresolved paths not automatically accepted. [Local CFG](d1/cfg.py) and [reviewed roots](d1/scan.py) use configured toolkit opcode table, physical fixed pair 30/31 and switchable 0/1 for bank-zero helpers. $DF85/$FFA0 selects a physical pair, lower calls evaluated separately. $C423 writes a JSR and RTS in cartridge RAM using 256 split entries at $FD97/$FE97. 109 distinct coherent handler starts consume script operands, branch to shared paths or return. Related video, audio, input and title dispatches verified by indexing and matching handler contracts. Local branches include redundant jumps into the same routine at $81DD, $CC3A, $E00F. $9447 returns the selected index in X, $9F2B loads the title selector then falls into the record reader. Static contracts make no runtime claim. Selection and provenance checked by address against .ctx before annotation. Do not rerun annot.py on an existing map.

Remaining physical byte offsets, one each. $1456 ($9446) zero between RTS and X getter, possible data or BRK. $1E10 ($9E00) 62 after FF before NMI trampoline at $9E01, possible module prefix, no matching consumer. $3C140 ($C130), $3C36F ($C35F), $3C854 ($C844) and $3FCEC ($FCDC) are isolated RTS/RTI after unconditional transfers or duplicate returns. No direct incoming references or opcode observations found. Do not force these via PC edits. Redirect should test shared exit patterns against independently anchored alternate entries, split pointers, assembler conventions and module alignment. Residual issue is structural role, not natural reachability. Gameplay no longer discriminates these. This is an easy-gain handoff, not a terminal rejection.

|8 KiB PRG bank|Code|Data incl. padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|6079|2111|8190|2|
|1|1271|6921|8192|0|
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
|12|0|8192|8192|0|
|13|0|8192|8192|0|
|14|0|8192|8192|0|
|15|0|8192|8192|0|
|16|0|8192|8192|0|
|17|0|8192|8192|0|
|18|0|8192|8192|0|
|19|0|8192|8192|0|
|20|0|8192|8192|0|
|21|0|8192|8192|0|
|22|0|8192|8192|0|
|23|0|8192|8192|0|
|24|0|8192|8192|0|
|25|0|8192|8192|0|
|26|0|8192|8192|0|
|27|0|8192|8192|0|
|28|0|8192|8192|0|
|29|0|8192|8192|0|
|30|7362|827|8189|3|
|31|6683|1508|8191|1|

### D1 current checkpoint • pass-001b

[Title boundary correction](d1/title_stop.py) in this same pass supersedes pass-001. Final command 03 followed by 16 palette bytes and FF at $325C and $3C2B, so the second stream includes $3C2B and fill begins at $3C2C. Counts, execution, leads, unknown offsets and bank table above unchanged. [Current verification](pass-001b-verification.json), [map](../maps/pass-001b.json), [source](../generated/pass-001b/game.asm). RPC validate/save/export and CLI validate/generate/verify passed, byte_identical true. Map SHA256 62d827cf1378943e9ab878597561867fe3de95ce062f67df17931d55df33325c. Incomplete, commentary next. [Toolkit](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

## Round 1 · commentary active

Input pass-001b, byte-identical. No incoming lead IDs. Six unresolved singletons. Full classified-source review pending.

### Round 1 commentary handoff → redirect active

Input and output pass-001b unchanged, frozen files match. [Review](../commentary/progress.md) covers 956 entries, 892 distinct units, all classified source. [Verification](../commentary/verification.json) byte-identical and reading copy refreshed. No lead IDs consumed or assigned. [Questions](../commentary/uncertainties.md) include a split empty-string pointer at file $1456. Final editorial audit pending. Scratch 12 KiB, free disk 24 GiB.

## Round 1 redirect handoff

Input and output pass-001b unchanged. [Review](redirect/r1-boundaries/review.md) and [leads](leads.json). R1-EMPTY, R1-TITLE and R1-WAIT ready for independent disassembly review, one byte each at $1456, $1E10 and $3C854. R1-LOOP, R1-ACTOR and R1-MONITOR blocked at $3C140, $3C36F and $3FCEC. Zero accepted here. Artificial late music credit and replay prompt visited. No toolkit issues found. Disk free 24 GiB, scratch 12 KiB.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

## Round 2 · disassembly active

Input pass-001b. Review R1-EMPTY, R1-TITLE, R1-WAIT. Preserve R1-LOOP, R1-ACTOR and R1-MONITOR findings.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

[Independent review](d2/handoff.md) and [lead history](leads.json). R1-EMPTY verified Text $1456, R1-TITLE verified Data $1E10, R1-WAIT verified Code $3C854. Static only. R1-LOOP $3C140, R1-ACTOR $3C36F and R1-MONITOR $3FCEC remain blocked, one byte each. No comparable exit template or literal evidence. No unchanged retries. [Internal count check](d2/count.py) confirms 953 evidence-bearing annotations, 21396 code and 240761 non-code, retaining all 950 earlier annotations.

|Physical 8 KiB bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|6079|2113|8192|0|
|1|1271|6921|8192|0|
|2–29 each|0|8192|8192|0|
|30|7363|827|8190|2|
|31|6683|1508|8191|1|

[Scenarios](scenarios.json) reused including the artificial final credit and replay prompt, plus the targeted R1 box trace. No new execution merged. D1 windows contain 5266 natural opcode starts (11886 bytes) and 141 additional artificial-only starts (328 bytes). Puzzle progression and the attempted Purple event provide no discriminating test for the remaining isolated returns. No forced entry or replay.

[RPC checks](d2/results.txt) and CLI validate/generate/verify passed, [byte-identical](pass-002-verification.json), [map](../maps/pass-002.json) SHA256 d00d07aedfd5dd71c0ce5686551becf9a6405970824adca5f618f291fa7fbf11. [State](state.json), [current export](../maps/current.json), [generated assembly](../generated/pass-002/game.asm). Full current-source commentary next, including the three changed units. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 24 GiB free, scratch 12 KiB.

## Round 2 · commentary active

Input pass-002. Reconcile three changed bytes and dependencies with preserved round 1 commentary. No new lead IDs.

### Round 2 redirect active

Input and output of commentary pass-002, [handoff](c2/handoff.md), 956 entries and 895 units, byte-identical with refreshed reading copy. No new IDs. Check remaining R1-LOOP, R1-ACTOR, R1-MONITOR.

## Round 3 · disassembly active

Input pass-002. Reassess R1-ACTOR and R1-MONITOR from r2-exits, retain R1-LOOP rejection scope.

Round 2 redirect handoff [r2-exits](redirect/r2-exits/review.md) on pass-002 unchanged. Prior suffix comparisons reject only exact copies. Independent stack contracts and local fill comparisons reopen R1-ACTOR and R1-MONITOR as ready, zero accepted in redirect. R1-LOOP lacks that independent prediction. No toolkit issues found.

## Round 3 disassembly • pass-003 • incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

[Independent evidence and limits](d3/handoff.md), [lead history](leads.json). R1-ACTOR $3C36F and R1-MONITOR $3FCEC verified as spare RTS and RTI using frame contracts, duplicate exits and fill comparisons. Static only. R1-LOOP $3C140 remains blocked because the reset loop lacks a return contract or independent literal pattern. [Count check](d3/summary.txt) confirms 955 evidence-bearing regions including all 953 prior annotations, 21398 code and 240761 non-code.

|Physical 8 KiB bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|6079|2113|8192|0|
|1|1271|6921|8192|0|
|2–29 each|0|8192|8192|0|
|30|7364|827|8191|1|
|31|6684|1508|8192|0|

Reused [gameplay](scenarios.json) including artificial late rooms, endings, credit and replay. No new execution. D1 windows cover 5266 natural opcode starts (11886 bytes) and 141 additional artificial starts (328 bytes). Purple event and continuous puzzle progression remain unverified.

[RPC validation, save and export](d3/results.txt) and [CLI checkpoint](pass-003-verification.json) passed byte-identically. [Map](../maps/pass-003.json) SHA256 fbb2515f19d71e764589894329a98ae0547a592a73396f8cea0b8d984166f960. [Source](../generated/pass-003/game.asm), [state](state.json), [current export](../maps/current.json). Full current-source commentary next. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 24 GiB, scratch 12 KiB.

## Round 3 · commentary active

Input pass-003. Reconcile the two new static return annotations, preserve R1-LOOP ambiguity.

### Round 3 redirect active

Pass-003 unchanged, [commentary handoff](c3/handoff.md), 897 units, fresh byte-identical verification and updated reading copy. No IDs produced. R1-LOOP only.

### Round 3 redirect · incomplete

Input and output pass-003 unchanged. [Rejection review and handoff](redirect/r3-detached/review.md), [controls](redirect/r3-detached/windows-corrected.txt), [C3 byte-identical verification](../commentary/verification.json). R1-LOOP remains blocked after comparison with alternate reset exits and closed loops. No new IDs, ready leads, proposed or accepted bytes. File $3C140 is the entire unknown complement (1 of 262160). No further supported experiment identified. Coordinator review pending.

### Coordinator rejection decision · pass-003

Accepted the [R3 review](redirect/r3-detached/review.md) after inspecting and reproducing [corrected controls](redirect/r3-detached/windows-corrected.txt), comparing [D3 neighbors](d3/results.txt), [R2 controls](redirect/r2-exits/controls.txt) and inspecting RunAdventureFrame, RequestReset, SkipArrival, IgnoreOpcode5C and the reset jump in source. The six jumps delimit the next entry. Neither the unentered jump to EndArrival with an encoded destination nor the VM-selected return after the hardware transfer is an independent example of a spare one-byte exit on a closed reset loop. The duplicate returns match specific frame types, while the copied wait-handler suffix independently includes an RTS. None of these predictions applies to $C130. Lack of a reset frame only weakens that prediction, it cannot disprove detached code. The isolated $60 is also unlike local FF fill and lacks a supported literal layout. No corrected inference or discriminating experiment remains. Terminal structural decision is incomplete with one unknown. Final editorial acceptance in progress.

## Terminal handoff · round 3 · pass-003 · classification incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

The percentage rounds up. Internal region union contains 21,398 code and 240,761 non-code bytes. The sole gap is file $3C140, fixed PRG bank 30, CPU $C130. [Leads](leads.json) retain five verified decisions and the exhausted R1-LOOP question. No ready leads or pending phase work. See the coordinator decision above and [final rejection review](redirect/r3-detached/review.md). Artificial credit and replay visits do not establish a natural playthrough.

[Pass-003](pass-003-verification.json) and [final editorial audit](../commentary/audit.json) both rebuilt byte-identically. Store and portable map validate, match the checkpoint and frozen commentary inputs, and input SHA-256 still matches workspace.json. [Editorial report](../commentary/editorial-audit.md) covers 956 entries and 897 distinct units. [Reading copy](../commentary/reading-after.asm) matches [source](../commentary/source/game.asm) inside the reading wrapper. [No toolkit issues found](toolkit-issues.md).

Checked scripts/archive.py FINAL and recursive selection rules. [Options](../archive-options.json) select 16 additional research, review and handoff documents and omit six byte-identical copies of phase instructions. No unaccounted Markdown. [Game metadata sources](gameplay.md). Free disk 24 GiB, scratch 12 KiB. No archive, cleanup or publication performed.

## Round 4 disassembly · pass-004 · complete under batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized generic Data for up to ten residual bytes in this batch only. The [precheck and RPC results](d4/results.txt) confirm the entire pass-003 gap was file [$3C140, $3C141), offset 246080, length 1, value $60, bank 30, CPU $C130. Region 956 is unlabeled Manual Data at confidence 0.0. Its meaning remains unknown. R1-LOOP still cannot distinguish a detached RTS from a literal. No new evidence, observation, lead attempt or gameplay. All 955 prior annotations survive. The total includes 21,398 code and 240,762 non-code bytes, one by exception. [Handoff](d4/handoff.md) and [counts](d4/summary.txt).

|Physical 8 KiB bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|6079|2113|8192|0|
|1|1271|6921|8192|0|
|2–29 each|0|8192|8192|0|
|30|7364|828|8192|0|
|31|6684|1508|8192|0|

[Store](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-004.json) agree. Validation passed and [verification](pass-004-verification.json) rebuilt byte-identically. Map SHA-256 5a73d580f6b2dfdf39716c7dd0f9d9e4e86730679c537f96cf3b295a6d39cb33. [Source](../generated/pass-004/game.asm) ready for commentary and editorial refresh. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free 24 GiB, scratch 12 KiB.

## Round 4 commentary · pass-004

[Full review](c4/handoff.md) covers 956 regions and 898 units. File $3C140 remains unexplained under the manual Data exception. Corrected 151 blank-line references. Rebuilt byte-identically and refreshed the reading copy. No readability ranges deferred. Editorial audit pending.

## Round 4 redirect closure · pass-004

[Closure review](redirect/r4-closure/handoff.md) found zero unknown bytes, no ready leads and no outstanding gameplay prerequisite. R1-LOOP remains structurally unresolved under the sole authorized Manual Data exception at $3C140. Recorded an empty redirect pass without new experiments. Coordinator audit pending.

## Final handoff · round 4 · pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [fallback record](d4/handoff.md) and [final conclusions](investigation.md#final-conclusions--pass-004) supersede the pass-003 coverage decision. Of 262,160 bytes, 262,159 retain observed or static support. Under the user's explicit batch exception for at most ten remaining bytes, the sole remaining $60 at file [$3C140, $3C141), offset 246080 length 1, bank 30 CPU $C130, is Manual Data with unknown meaning. R1-LOOP remains ambiguous between a detached RTS and a literal. No new evidence or reachability claim follows.

[Commentary](c4/handoff.md) and [redirect](redirect/r4-closure/handoff.md) preserved pass-004. No new or retried [leads](leads.json). Late scenes and replay include artificial visits. The [checkpoint](pass-004-verification.json), current map, state and frozen commentary inputs agree. Store and map validation passed. [Editorial review](../commentary/editorial-audit.md) completed all 956 regions and 898 distinct units. [Strict audit](../commentary/audit.json) passed with a fresh byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). No toolkit issues found in the [report](toolkit-issues.md).

[Retention options](../archive-options.json) preserve the game metadata and select 22 additional documents including the fallback, earlier editorial findings and phase handoffs. Nine duplicate instructions are omitted. No archive, cleanup or publication performed. Free space 24 GiB, scratch 12 KiB.
