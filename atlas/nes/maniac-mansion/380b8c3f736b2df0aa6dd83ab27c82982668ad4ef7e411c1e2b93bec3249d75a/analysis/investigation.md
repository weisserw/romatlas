# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## R1 · pass-001b

[Boundary ledger and rejection review](redirect/r1-boundaries/review.md), [evidence](redirect/r1-boundaries/detail.txt), [leads](leads.json) and [scenarios](scenarios.json). Three independent static proposals and three blocked singleton hypotheses. No classifications changed. Artificial final staff credit and replay screen confirmed. No toolkit issues found.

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

## Final conclusions · pass-004

The pass-003 complement consisted solely of file [$3C140, $3C141), offset 246080, length 1. In fixed PRG bank 30 this is $60 at CPU $C130. The frame loop jumps back and the next reset entry starts at $C131. Neither a detached RTS nor a literal is established by the [comparison cases](redirect/r3-detached/review.md). R1-LOOP remains unresolved.

The user explicitly authorized generic Data for at most ten residual bytes in this batch. The [fallback record](d4/handoff.md) applies this exception to that single byte with Manual provenance and confidence zero. Its meaning and use remain unknown. The other 262,159 bytes retain their evidence-backed annotations. The map covers all 262,160 bytes. The [final editorial review](../commentary/editorial-audit.md) and byte-identical audit passed. [Redirect closure](redirect/r4-closure/handoff.md) records the limits of the gameplay evidence.
