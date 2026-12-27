# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly
No incoming lead IDs. Baseline and checkpoint pass-001 verified. All structural annotations Static. Physical hex below includes header. Evidence in r1/static.py (bank-aware control flow and root list), r1/check.py (reference/format checks), r1/map1.py (applied decisions, do not rerun over existing state), r1/report.py (counts). Trace files are selected aggregate evidence with frames, see scenarios.json. No toolkit issues found, see toolkit-issues.md.

* Reset FF64, FE4B JMP ($FE), FE76 RTI in [0,1,14,15] fed discover_context with max 600 and use_observed false. Hardware entry, RAM clear and controller initialization inspected. FE4E/F26D selected via paired immediate stores at C049 and F17D. MMC1 control $1E, serial writes to $FFFF at FFE6. Switched 16 KiB page p means [2p,2p+1,14,15]. Fixed views intentionally leave first two slots open. 3F74 + $4000*p copies have local BFxx calls and identical tails, including replicated vectors. Structural BF64 view does not assert execution after switching or startup from these pages.
* Local direct branch/call/return-continuation walk from these and stage/driver contracts (static.py) produced 47,967 instruction bytes without overlapping instructions or rejected opcodes. Switched caller continuations require matching page on return. Fixed cross-window calls resolved separately. $C0C5 loads stage page from $C1EA,Y before JSR $8000, $E9E3-$EA3F selects audio page 4 with restoration at $EA3B, $F0CB onward selects 6 for intermissions and 5 for special stage. No propagation across arbitrary mapper writes. $8006/$8009 audio vectors have JMP to channel-state test and clear routines adjacent to four used vector slots.
* Stage actor loops use $0475,X, split low/high tables (B22,4C2B,8B69,CAEF) and synthesized RTS destination to resume iteration. Targets operate on the indexed actor arrays and terminate by returning or entering shared tails. Secondary table 12D8 serves two indirect jumps. Audio $F8 dispatch via high command ranges and effect offset drives handlers updating $F0/$F2 stream cursors and APU state. Boss tables 16E6D and 170E4 match slot initialization and update. Fixed 1C9F6 splits renderer vectors, each uses sprite offsets and OAM. Bounds checked against neighboring banks of high bytes, code and matching handler bodies, no claim every value selected.
* Independent static entries include 53F5/540F, 5B8B, 90E2/9104, 9265/9270, CF1A. They use neighboring object contracts, call the same helpers and restore slot X, allocate actors or branch to the same status returns. 1008E selects APU channels by shifted A and clears matching shadow/hardware state. 1DCFA sequences display disable after frame wait, complementary to the following enable. 1F235 uses frame wait and controller poll to loop on Start. Actual callers unresolved.
* Non-code review included direct operands, pointer sets, adjacent readers, gap endpoints, recurring fields and sample runs throughout large gaps. 1850/5C41/96FE/D45F repeat short records. Later area resources alternate tile runs with repeated attribute patterns and sparse bitfields. 1061F+ timer words, driver credit, dispatch vectors, streams and long FF runs. 14034 and 18021 begin tile screens with palettes. 1A149 gives 18 successive FF-delimited messages. Fixed arrays, masks, intermission and ending display data bracketed by code. Generic data where detailed schema unknown. CHR extent matches PPU-only pattern backing, 358–511 distinct 16-byte patterns per 8 KiB. No runtime claim on every tile.
* Open R1-RTS at D0DF ($90CF, page 3), 10434 ($8424, page 4), 15E2B ($9E1B, page 5). Isolated $60 after tail JMP or RTS. No direct edge or matching ordinary word in the corresponding page. Compare structural duplicates, handler end conventions and split references before deciding redundant return vs incidental data. R1-reset at 1DF1A–1DF1F ($DF0A fixed) STA $FC20 / JMP ($FFFC) between RTS and palette initialization. No ordinary word reference to DF0A. Redirect should test mapper reset under bit 7 of A and whether an independent vector-only suffix or complete entry is justified given competing boundaries. No concrete gameplay selection points at these nine bytes. Further play progressively overlapped established code. No reason for repeated startup.

### R1 disassembly checkpoint pass-001 — incomplete
Evidence, flow contracts and unresolved R1-RTS / R1-reset questions in analysis/investigation.md. No incoming lead IDs. All regions Static, reachability separately sampled. Physical unknowns 0xD0DF, 0x10434, 0x15E2B and 0x1DF1A–0x1DF1F inclusive. No full editorial review yet. River Rouge naturally, stages 7/10/12, three boss phases, ending/credits and two special screens artificially. analysis/scenarios.json and analysis/r1 contain routes, contexts and captures. Aggregates lost zero keys, detail capacity zero intentionally drops individual events. Execution sampled across 4,208 unique physical opcode starts spanning 9,394 bytes. Of these, 1,699 starts spanning 3,720 bytes on the unpatched route. Remaining gains in replay order below are newly sampled instruction bytes, not classification gains.

Internal analysis/state.json validated, maps/current.json exported. maps/pass-001.json SHA-256 d0d3b9c1c2215a0454058433c30a2953e22aaf0e1cebadd56fed154b085fbcae. generated/pass-001 verified byte-identical, analysis/pass-001-verification.json and baseline-verification.json both ok. Input SHA-256 unchanged. Disk 21 GiB free, scratch below 64 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

238 of 238 regions carry structural evidence. Code 47967, data including images/header/text 214184.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|5524|2668|8192|0|
|PRG 1|150|8042|8192|0|
|PRG 2|6683|1509|8192|0|
|PRG 3|460|7732|8192|0|
|PRG 4|5893|2299|8192|0|
|PRG 5|150|8042|8192|0|
|PRG 6|5246|2945|8191|1|
|PRG 7|150|8042|8192|0|
|PRG 8|1544|6647|8191|1|
|PRG 9|150|8042|8192|0|
|PRG 10|2588|5603|8191|1|
|PRG 11|4424|3768|8192|0|
|PRG 12|563|7629|8192|0|
|PRG 13|3449|4743|8192|0|
|PRG 14|6094|2092|8186|6|
|PRG 15|4899|3293|8192|0|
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

Sample, cumulative starts within route, new starts, new bytes (r1/report.py)
~~~
river 1699 1699 3720
boss 1766 908 2069
phase2 1937 50 119
phase3 2110 61 132
end 2154 5 12
post 2170 9 19
seven 2413 1136 2497
ten 1128 61 144
twelve 1207 62 147
range 415 31 65
face 415 0 0
target 759 186 470
4208 9394
~~~

### Round 1 commentary
The sixteen 22-byte rows begin at physical 457, 44A8, 8462 and C425 hex. Each contains six pointer words starting seven bytes into the row. Spawn lists from the sixth word divide exactly into ordered five-byte records and a single trailing zero up to the next list or code boundary. See commentary/progress.md and analysis/edit/build.py. The alternate motion read in the second stage program aliases CPU $8EF3, already code, without establishing a separate data role. The unknown complement and two redirect questions remain unchanged.

### R1 redirect — pass-001
[Review and exact complement](redirect/r1-boundaries/review.md), [primary comparisons](redirect/r1-boundaries/local-comparison.txt), [reference checks](redirect/r1-boundaries/results.txt), [lead statuses](leads.json). New fixed-bank reset contract and homologous return comparisons. Propose 1DF1A–1DF1F, D0DF and 15E2B as Static code for independent review, latter less certain. 10434 blocked. All nine still unknown pending review. No observed additions.

### Round 2 disassembly — pass-002 incomplete

Restored pass-001 via map.load. Independent bank-aware decode, fixed and switched source inspection, [physical comparisons](r2/checks.txt) from [verify.py](r2/verify.py) and [prior boundary tests](redirect/r1-boundaries/review.md). All offsets in hex include header. No entries to the additions established. Confidence describes structural inference only.

* R1-reset verified, 1DF1A–1DF1F at $DF0A [*,*,14,15]. Vector bytes 64 FF at 2000C point to the stack-resetting boot code at 1FF74. MMC1 implementation mmc1.rs lines 167–219 and 272–276 confirms STA $FC20 with A high bit set clears even partial serial state and preserves that view for JMP ($FFFC). With bit clear it shifts or commits the PRG selection and need not align boot writes. The search RTS and fade STX delimit two cooperating instructions, stronger than arbitrary data before the jump. No claim a caller delivers A.
* R1-RTS-roof verified, D0DF at $90CF [6,7,14,15]. The strike jumps away after a meter decrement. An independently targeted fall entry at D0E0 repeats the 15-byte opening following BMI-target returns 1216 and 55AE. The homologous event tails and matching terminal JMP / RTS junction support a retained return even without those extra throwing paths. Centrum at 927F omits one, so this is no mandatory marker.
* R1-RTS-hud verified at lower confidence, 15E2B at $9E1B [10,11,14,15]. The JSR-entered HUD supplies the frame. Reserve sets the digit fields and X=$31 then skips one byte to the writer ending in RTS at 15EC8. Among eleven transfers to this writer, the fight meter at 16812 has the matching four-byte call-and-return form with an independent branch to 16815. Other tail calls lack a return. A one-byte alignment pad would align the helper to four bytes, but multi-called routines here start at all four residues and even direct jumps to the immediately following instruction exist. The exact shared return slot and queue contract favor redundant code. No substitution history assumed.
* R1-RTS-sound remains blocked, 10434 at $8424 [8,9,14,15]. Preserved prior result without retry. Phase dispatch bounded below this byte. The BEQ following zero load/store bypasses even the first RTS. Neither the actor template nor the HUD call slot applies to consecutive returns. No discriminating comparator, consumer or non-code pattern. Reopen on independent evidence for this junction. No unchanged retries recommended for any lead.

Connected targets and continuations already classified. Reused [routes](scenarios.json) including stage 12, special stage 24, three boss phases and credits. No new selection hypothesis behind terminal transfers warrants replay or RAM edits. Execution sample unchanged at 4,208 physical opcode starts covering 9,394 bytes, including 1,699 starts covering 3,720 bytes naturally. Additions Static only. Commentary should refresh all current source including the three new intervals and retain the sound uncertainty for redirect.

[Applied annotations](r2/apply.py), map.validate ok, state saved and current map exported. [Checkpoint](../maps/pass-002.json) SHA-256 079f95ec24a1f5117a3522dc82b2f11d38138fc6ec2c6af8db2640f747c57738. [Verification](pass-002-verification.json) succeeded byte-identically for generated/pass-002. Input SHA-256 unchanged. Disk 21 GiB free, scratch 48 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

241 of 241 regions annotated. Code 47975, data 214184.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|5524|2668|8192|0|
|PRG 1|150|8042|8192|0|
|PRG 2|6683|1509|8192|0|
|PRG 3|460|7732|8192|0|
|PRG 4|5893|2299|8192|0|
|PRG 5|150|8042|8192|0|
|PRG 6|5247|2945|8192|0|
|PRG 7|150|8042|8192|0|
|PRG 8|1544|6647|8191|1|
|PRG 9|150|8042|8192|0|
|PRG 10|2589|5603|8192|0|
|PRG 11|4424|3768|8192|0|
|PRG 12|563|7629|8192|0|
|PRG 13|3449|4743|8192|0|
|PRG 14|6100|2092|8192|0|
|PRG 15|4899|3293|8192|0|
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

## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof for the exact pass-002 remainder. After map.load, map.get confirmed [[66612,1]] as the entire physical complement, one byte within the ten-byte limit. Region 242 covers [0x10434,0x10435), PRG 8, CPU $8424 with effective banks [8,9,14,15]. Applied map.annotate as unlabeled Data with Manual provenance, confidence 0 and unknown meaning. Of the 262160 bytes, 262159 retain structural evidence and one relies solely on authorization. All 241 previous regions are unchanged. All 242 regions have annotations. Totals are 47975 code and 214185 data.

R1-RTS-sound remains unproved. The [prior review](redirect/r2-envelope/review.md) supports a return at $8423 only. A redundant return and a spacer remain possible at $8424. No reachability claim, new research or replay. [Execution sampling](scenarios.json) remains 9394 bytes including artificial routes, 3720 naturally.

Internal and exported maps validated. Saved state, [current map](../maps/current.json) and [checkpoint](../maps/pass-003.json) share SHA-256 5c16d627be13667b15350ab5bcaa5ce46cc84b10279a6feb271e3448526a75cc. [Fresh verification](pass-003-verification.json) rebuilt generated/pass-003 byte-identically. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 21 GiB free and scratch 48 KiB before and after. Classification complete under the exception. Hand off pass-003 for current-source commentary and editorial verification. Preserve the uncertainty in the reading copy.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|5524|2668|8192|0|
|PRG 1|150|8042|8192|0|
|PRG 2|6683|1509|8192|0|
|PRG 3|460|7732|8192|0|
|PRG 4|5893|2299|8192|0|
|PRG 5|150|8042|8192|0|
|PRG 6|5247|2945|8192|0|
|PRG 7|150|8042|8192|0|
|PRG 8|1544|6648|8192|0|
|PRG 9|150|8042|8192|0|
|PRG 10|2589|5603|8192|0|
|PRG 11|4424|3768|8192|0|
|PRG 12|563|7629|8192|0|
|PRG 13|3449|4743|8192|0|
|PRG 14|6100|2092|8192|0|
|PRG 15|4899|3293|8192|0|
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
