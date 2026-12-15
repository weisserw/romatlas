# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 structural evidence and handoff

No incoming lead IDs in [leads](leads.json). This pass used a fresh empty store, identified the [game](gameplay.md), validated the reset code at $FA94 and interrupt register saves at $C002 and $C380, and checked [vector discovery](d1/discovery.json) with budget 900 and limit 1000. The adapter found 39 static and 97 observation-assisted candidates without truncation or diagnostics. The mapper breaks traversal even on a known control write, so [static.py](d1/static.py) follows separately reviewed paths with [the configured decoder's opcode table](d1/listing.py). A candidate start never supplies a classification by itself.

Physical offsets include the header. $C19A/$C19D double A, load MMC3 registers 6 and 7 with successive 8 KiB banks and shadow the pair in $0424. Fixed routines use [null,null,14,15] for variable lower slots, with explicit branches to banked code resolved separately. $DFFF crosses into $E000 for its displacement. The map keeps both bytes contiguous. Rows of [sample roots](d1/reset.roots) are file offset, CPU address, effective slots, hits. The local graph checks each sampled instruction address against the complete 16 KiB pair and does not propagate a fixed caller's arbitrary switchable banks. The [mapping recipe](d1/classify.py) gives physical bounds, evidence and labels. It was used only on the original empty map. Do not rerun it on a later state.

- $B895 bounds offsets below $36. $B8A7 indexes 27 addresses at file $2384. All descriptor IDs match their even offsets. $ECBD copies the pair and bytes 26–27 to $31/32 for $F006 with synthetic return $F009. The initializers make coherent actor, display and palette calls. City and castle extensions explain the extra bytes. $BC05 uses a separate 26-pointer directory and $FF-terminated five-byte control records. $BC6B pushes the predecessor of $BC6E. $B47A works analogously on the six tool pointers.
- Independent computed roots include $CC80 with inline immediate writes to $08/09 and A as pair, $F656/$F6AE with the $05F7 and $0600 timer slots, the biased three-byte actor table at $E20B and the $F994 encounter table into pair 5. Saved returns and register restores justify the continuation slices. $F34D selects pair 1 before $F3B4 calls $AF21. This distinguishes the short routine embedded in map lists from the unrelated pair 0 code at the same CPU address.
- Examined remaining stretches between terminal paths for state stores, matching callback slots, stack restoration, table consumers and data barriers. Examples include the paired velocity reversal and encounter timer setters, the triple panel builders embedded in high-bit dialogue, palette rotation ending before $E608 and separate signed arithmetic at $E638 and $E681. The $C233 self-jump targets its own start. The $C405 jump reaches the IRQ epilogue. $D108 reaches the local collision path. The unselected paths are structural claims only. Static code is unrolled up to direct control-flow joins or terminal instructions. The six isolated returns below lack comparable structure.
- Reviewed low-entropy lists, repeated records and boundaries with [scan.py](d1/scan.py), [sweep.py](d1/sweep.py), reference inspection and manual comparison. False instruction candidates within packed graphics, pointer directories and musical notation lacked corroborating branches and showed repeated field patterns across the same alignment. Several large composite regions are generic Data because their internal subformats are mixed. In particular pairs 2 and 3 mix text tokens, pointers and graphic data. Pair 6 contains period words and repeated musical events. No claim that every internal label, terminator, source object or table extent is known. CHR uses the independently declared header extent and separate pattern bus. Uniform $FF tails stop at the next pair or fixed vectors.

### Reproducible experiments

[scenarios.json](scenarios.json) contains branches, gains and evidence. In [route.py](d1/route.py), base '-' starts fresh. Other bases import d1/NAME.snap. Integers are frame counts with comma-separated held buttons, an empty set releases all buttons, '+' traces the segment, '@' writes hex RAM bytes and '%' sets the PC at an instruction boundary. For example use python3 analysis/d1/route.py street3 4,left 4 18,down +2 139 '!newCapture' with a fresh capture name. Reassert buttons every segment. Each entry's cumulative steps start from its base. For a multi-capture branch the saved .roots and .log trace summary cover only the interval since the previous capture, clearing between captures. The .ram, .png and .snap are final states. [api.py](d1/api.py) uses 100,000,000 CPU ticks and 120,000 ms per bounded frame request. Aggregate-only trace capacity zero deliberately discards instruction detail. All retained summaries have zero aggregate drops. One exploratory 110-frame all-event run hit the time cap and was replaced by short traced windows. No conclusion uses it. The first neutral input probe used unsupported individual button fields. Recorded routes use the documented NES buttons array.

The ordinary route reached menu, password editor, castle, door, two pipes and city entry. Edited branches reached city indexes 0 and 13, NPCs, phone/fax tools, final encounter (state 3) and terminal score. The direct $32 panel was empty, so the Start tool route replaced it. The final score was forced through $EC96 and was not won. Replaying more streets would not discriminate the isolated bytes. Map evidence counts describe the samples available before annotation. The last naturalCity and naturalWalk captures came after verification and [report.py](d1/report.py) confirmed all their sampled instruction bytes already lay in Code.

### Redirect frontier

The offsets $02DB7 ($ADA7, pair 0), $16916 ($A906, pair 5), $175F8 ($B5E8, pair 5), $1D6AC ($D69C), $1E156 ($E146) and $1E5D1 ($E5C1) are single $60s. None was sampled or entered by established direct flow. The first and last three follow tail transfers, $A906 follows an existing return, and $B5E8 follows the terminal scene jump. A raw word search found no $ADA7/$B5E8/$E146, isolated hits embedded in sprite or token data for $D69C/$E5C1 and many immediate LDA encodings for $A906. No standalone word proves execution. Investigate paired handler patterns, split immediate callbacks and repeated tail-call or return conventions, especially nearly identical selector chains ending at $D69C and $D6BC, before deciding whether coherent epilogues or non-code are warranted. Do not convert unreferenced bytes by opcode alone. Handoff is incomplete.

## Pass 001 — first disassembly, incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

29722 code and 232432 non-code. All 142 annotations carry evidence, with static structural provenance. Natural and edited sample windows are in [scenarios.json](scenarios.json). 5453 distinct instruction bytes in ordinary play windows and 5816 in artificial windows, 7478 combined. 2025 only in artificial windows. All sample starts and operands lie in Code. Counts are independent of static inference.

|Physical area|Code|Data including images and padding|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|5665|2526|1|
|PRG 2|0|8192|0|
|PRG 3|1015|7177|0|
|PRG 4|0|8192|0|
|PRG 5|84|8108|0|
|PRG 6|0|8192|0|
|PRG 7|1995|6197|0|
|PRG 8|0|8192|0|
|PRG 9|485|7707|0|
|PRG 10|0|8192|0|
|PRG 11|3711|4479|2|
|PRG 12|1801|6391|0|
|PRG 13|0|8192|0|
|PRG 14|8132|59|1|
|PRG 15|6834|1356|2|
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

Remaining physical offsets (hex) are 02DB7, 16916, 175F8, 1D6AC, 1E156, 1E5D1. All six are isolated $60 bytes. See [investigation](investigation.md) for boundary and callback questions. No incoming lead IDs. No automatic claim that isolated returns are executable.

The [baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both rebuilt byte-identically. map.validate, map.save and map.export succeeded, then python3 run.py checkpoint pass-001 validated [the exact map](../maps/pass-001.json), regenerated [game.asm](../generated/pass-001/game.asm) and confirmed SHA-256 0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f. No commentary or editorial review in this pass. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Pass 002 — disassembly incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

|Area|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|5665|2526|8191|1|
|PRG 2|0|8192|8192|0|
|PRG 3|1015|7177|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|84|8108|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|1995|6197|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|485|7707|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|3711|4479|8190|2|
|PRG 12|1801|6391|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|8133|59|8192|0|
|PRG 15|6834|1356|8190|2|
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

29,723 code and 232,432 non-code bytes across 143 evidence-backed Static annotations. [Independent checks](d2/verify.py) confirm all 142 earlier entries are unchanged. [Existing samples](scenarios.json) cover 5,453 ordinary and 7,096 edited instruction bytes, 8,742 distinct combined, 3,289 exclusive to edited windows. Rechecked every sampled offset against its effective slot and every instruction extent against Code. Reused ordinary castle, pipe and city routes and edited later city, tools, encounter, [ending and map movement](redirect/r01-tails/result.md). No new gameplay or fetch claims. More direction changes cannot change the two branch displacements.

[R01-01](leads.json) verified. The [prior check](redirect/r01-tails/check.py) reproduced [its output](redirect/r01-tails/check.txt) exactly. Independent inspection of the pose test and its +32 branch fixes starts $D67D/$D69D. Four tests each use masks 8/4/2/1. Corresponding destinations differ by 44 and install frames in two groups of four 11-byte routines, reusing the horizontal frame and reflecting left alone. The second selector ends in a targeted RTS immediately before the independently called three-marker test at $D6BD. Both groups leave the caller stack intact. These constraints predict the first selector's matching final RTS at file $1D6AC, fixed $D69C [null,null,14,15], more specifically than a coincidental data separator. Both failures at $D697/$D6B7 go to $D6BC and successful down tests tail-jump. No demonstrated entry to $D69C. Adjacent code, destinations and frame data already mapped.

R01-02 through R01-06 remain blocked respectively at file $02DB7, $16916, $175F8, $1E156, $1E5D1. Reused [sibling and setter comparisons](redirect/r01-tails/result.md). The door and animation siblings omit the extra return, hall callbacks bracket the byte, results transfers abandon the stack, and layer restoration requires PLA/TAX. None predicts a matching final slot. A separate exit or interstitial byte remains possible for each. Reopen for an independent handler pattern or address producer. No generic non-code run or other ready lead.

[Annotation](d2/annotate.py) loaded pass-001, added ID 143, validated, saved and exported. python3 run.py checkpoint pass-002 validated the [map](../maps/pass-002.json), generated [source](../generated/pass-002/game.asm) and [verified byte identity](pass-002-verification.json). Map SHA-256 4c633dd232dbd204c0f6a72129cf1c95d0e0b44afdaf8b6d12b2d5ea8fab473c. Next review current source including RoutePoseSpareReturn and revise the earlier unknown note. Editorial review outstanding. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk available 24 GiB, scratch 11 MiB before and after.

## Round 3 — pass-003 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch-only exception for the five residual bytes. [Preflight and annotation](d3/annotate.py) matched the pass-002 hash, ROM identity and exact physical complement below the ten-byte limit. Each entry below covers one byte including the header in file coordinates.

|File offset|Decimal|8 KiB PRG bank|Manual ID|
|---|---:|---:|---:|
|$02DB7|11703|1|144|
|$16916|92438|11|145|
|$175F8|95736|11|146|
|$1E156|123222|15|147|
|$1E5D1|124369|15|148|

All five received unlabeled generic Data via map.annotate with Manual provenance and zero confidence. Their meaning remains unknown. The [boundary review](redirect/r02-boundaries/result.md) could not distinguish a separate return from an interstitial byte. [R01-02 through R01-06](leads.json) remain unresolved as evidence questions. No new research, execution or reachability claim. The count includes 262,155 evidence-backed bytes plus five manual assignments.

All 143 earlier entries compare unchanged. The header has 16 classified and zero unknown bytes. PRG banks 0–15 and CHR banks 0–15 each have 8,192 classified and zero unknown bytes. Relative to pass-002, PRG 1 gained one Data byte and PRG 11 and 15 gained two each. Totals are 29,723 Code and 232,437 non-code, comprising 95,633 Data, 131,072 Image, 5,717 Padding and 15 Text.

Validation, save, export and [checkpoint verification](pass-003-verification.json) passed. The [source](../generated/pass-003/game.asm) rebuilt byte-identically. State, current export and [checkpoint map](../maps/pass-003.json) share SHA-256 90c4d16766de2db5c3699d5308f3a0bb6a8d4f94300456602b035a2ceab5bd19. Next phase should reconcile commentary with these five manual entries and preserve the uncertainty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
