# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input initialized empty state 3f10699d…07f9, no leads or prior checkpoints. Baseline pending. 20 GiB available, no scratch yet.

Baseline byte-identical, map SHA256 982bd4d995af01f2c5caed50cf48fc42f4676e5f9419dc1d55e7e2772e9ee620. Mapper 1 PRG 16 × 8 KiB, CHR 128 KiB, no trainer. Vector probe with slots 0/1/14/15 found 29 static candidates (budget 2000), no diagnostics. IRQ $C0C0 requires independent inspection. Initial 170-frame tracing timed out after 20s and was discarded. Use sampled aggregate tracing for subsequent routes.

Runtime batch 1. See r1/active.json (natural sampled instruction contexts across startup, menu, story and Floor 01), r1/combat.json and r1/f50.png. PRG slots 8/9/14/15 at $8032 derive $3F from $DBC1/$DBC5 then load ($3F),Y with Y=$73. $74 selects 256-byte pages with $D7F5, $D84F and $C6B8 selecting MMC1 pairs 0/1 and 2/3. $73=49 before skipping story selects Floor 50. $8433 gate $88=0 and timer $89=126 advanced to $74=FF and $6F=40. Artificial. Aggregate drops zero. No map edits yet.

Runtime batch 2. r1/stage9.png, stage26.png and stage39.png show the Floor 10 and 40 bosses plus mid-game enemies. r1/battle50.png shows the last arena and r1/ending.png and extraCredits.png confirm rescue and credits after the clear gate. r1/extraCourse.json adds alternate timed-mode execution. r1/extra2p.png confirms both players. No requirement to infer natural wins from these patches. Per-route RAM and sampled contexts under r1, recipes in scenarios.json. No ready leads. Graph batch inspection r1/graph.py and roots.py uses decoded direct successors, explicit dispatch contracts, checks for overlapping instructions and references. No conflict. Found embedded code in gaps at 14645, 15BE0 and 16571. Two isolated RTS remain ambiguous. $D55F copies four bytes immediately following the RTS, so physical 1D58F..1D592 are audio initialization data despite looking like a store/return. 20 GiB free, 204 KiB scratch.

## Round 1 disassembly handoff, incomplete

[State](state.json), [portable map](../maps/current.json), [checkpoint](../maps/pass-001.json), [verification](pass-001-verification.json), [source](../generated/pass-001/game.asm), [investigation](investigation.md), [routes](scenarios.json). map.validate succeeded and map.save and map.export match the checkpoint. python3 run.py checkpoint pass-001 passed with byte_identical true and no generation diagnostics. Map SHA256 95d4c75c8d989e4a78945db7109aacc9428f518dfcaba9f6763ee688c715caaa. ROM SHA256 matches workspace.json. 749 regions, all with structural evidence. 33,442 code and 228,716 other classified bytes. No commentary review or editorial completion claimed. Sampled fetches cover 7,821 code bytes, 5,784 natural and 2,037 exclusively artificial. No incoming leads. No further broad easy gains after bosses, rescue, credits, two-player and timed course. Remaining single-byte gaps $1679C and $1E6E8 need indirect return-contract investigation per ledger. Next phase full source commentary. 20 GiB free at handoff, scratch 204 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

|Physical bank|Code|Data incl. images, padding and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|7|8185|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|7|8185|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|7|8185|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|7|8185|8192|0|
|PRG 8|5421|2771|8192|0|
|PRG 9|7|8185|8192|0|
|PRG 10|7221|971|8192|0|
|PRG 11|5233|2958|8191|1|
|PRG 12|1057|7135|8192|0|
|PRG 13|2341|5851|8192|0|
|PRG 14|7045|1147|8192|0|
|PRG 15|5089|3102|8191|1|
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

## Round 1 — commentary in progress

Input pass-001, map 95d4c75c…caaa. No incoming leads. Two gaps remain.

## Round 1 commentary handoff

[Progress](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json), [verification](../commentary/verification.json), [redirect questions](../commentary/uncertainties.md). All 751 regions reviewed across the current source, no deferred readability ranges. Fresh byte-identical rebuild after naming and commentary, ROM SHA256 3f10699d…07f9. Current map and state unchanged from pass-001. Unknown bytes $1679C and $1E6E8 remain unexplained as code versus data. No new runtime scenarios or structural edits. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 1 commentary correction. Replaced opaque numeric branch conditions and fixed a console capture collision with the verifier's JSON output. All ten commentary JSON files parse after direct verification. The rebuilt ROM is byte identical and reading copy refreshed. [Details](../commentary/progress.md).

## Round 1 — redirect in progress

Input pass-001. Verified commentary SHA256 4d82faf4…53f2, readable source and 751 reviewed regions. No lead IDs pending. Investigate both remaining singletons.

## Round 1 redirect handoff — incomplete

[Pass-001](../maps/pass-001.json), SHA256 95d4c75c…caaa, [verification](pass-001-verification.json), [commentary](../commentary/verification.json), [per-bank counts](r1/counts.md). [Plan](redirect/r1-returns/plan.md), [bounded static checks](redirect/r1-returns/check.py), [results and exact complement](redirect/r1-returns/check.txt), [rejection review for coordinator](redirect/r1-returns/review.md), [empty lead pass](leads.json). No proposed or accepted bytes. 749 evidence-bearing regions, 33,442 code, 228,716 other classified, two unknown. Prior fetch coverage 7,821 bytes including 2,037 artificial-only. [Broad scenarios](scenarios.json) through rescue and credits reviewed, no new runtime edits. ROM, map and source unchanged.

$1679C ($A78C, PRG 11) has no matching vector even across all 256 split indices. $1E6E8 ($E6D8, PRG 15) follows BCC +0 and RTS, unlike the BCC +1 pair at $1EB00. Stack, inline callbacks, nearby indexed reads and analogous exits supplied no independent structural role for either byte. No credible new test survives on current evidence. Final editorial acceptance pending. 20 GiB free, scratch 204 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 coordinator rejection review and final acceptance in progress

I inspected the [primary results](redirect/r1-returns/check.txt), [checker](redirect/r1-returns/check.py), [rejection review](redirect/r1-returns/review.md) and both source boundaries. The split state and kind pairs miss $A78C even with unrestricted byte indexing. The story target uses another bank and the STY bytes are not a vector. Neither the adjacent flag rows nor the dispatcher tail defines this single byte. At $E6D8 the similar pair at physical $1EB02 has a distinct +1 branch. Here +0 supplies only the first return. The signed push contract begins after the gap. Neither a spare return nor a separator has independent structural support in either case. These exclusions concern those paths alone. No forced PC or repeated gameplay would settle the roles. Accepted terminal incomplete assessment on unchanged pass-001, no leads consumed or produced. Final editorial verification pending.

## Round 1 final editorial handoff

[Final review](../commentary/editorial-audit.md), [audit](../commentary/audit.json), [verified source](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). Targeted naming, mechanism and alias review passed. 751 regions, 1,495 unit fragments, byte-identical true. Source SHA256 50ba9511…d434. Frozen map and state match pass-001. All commentary JSON parsed. Whole-ROM classification remains incomplete at $1679C and $1E6E8. No toolkit issues found in [report](toolkit-issues.md). Free disk 20 GiB, scratch 204 KiB.

## Terminal handoff — round 1, incomplete classification

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounding hides the two isolated bytes in PRG 11 and 15 at $1679C and $1E6E8. No ready leads after [r1-returns](redirect/r1-returns/review.md). Reopen if evidence distinguishes a return contract or data pattern. [Per-bank totals](r1/counts.md), [gameplay](gameplay.md), [routes](scenarios.json), [lead history](leads.json). No natural boss victory claim.

Final checkpoint [pass-001](pass-001-verification.json). The configured binary validated the internal store and portable map. Both match the checkpoint and frozen commentary inputs. [Editorial audit](../commentary/audit.json) passed and [current source](../commentary/source/game.asm) matches the [reading copy](../commentary/reading-after.asm) and [verification](../commentary/verification.json). A separate ld65 link of the freshly verified object with layout.cfg compared equal to input/game.nes via cmp. No toolkit issues found. [Archive options](../archive-options.json) preserve all three additional Markdown records. No scratch Markdown required omission. No archive or publication performed.

## Round 2 disassembly handoff for pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a structural evidence exception for exactly the remaining two bytes. Loading and validating pass-001 and scanning physical offsets including the header for gaps and explicit Unknown regions yielded exactly [[92060,1],[124648,1]] in offset and length form, within the ten-byte limit. The saved pre-edit state matches pass-001. Only these two map.annotate records were added as generic Data of unknown meaning with Manual provenance, confidence 0.5 and no label or execution view. The original 749 records are unchanged. The two exceptions remain ambiguous between an isolated return and noncode.

- ID 750 covers [$1679C,$1679D), CPU $A78C with PRG [10,11,14,15]. Neither split dispatch selects it and the flag rows start one byte later.
- ID 751 covers [$1E6E8,$1E6E9), CPU $E6D8 with PRG [*,*,14,15]. BCC +0 reaches the preceding return on either outcome. The push routine starts one byte later.

No new leads, scenarios or execution claims. Round 1 covered bosses, artificial rescue and credits. Sampled fetches remain 7,821 bytes including 2,037 artificial-only. Of 751 annotated regions, 749 have prior structural support and two use the user exception. Totals are 33,442 code and 228,718 other classified bytes. Classification is complete under that exception. Current-source commentary and editorial verification remain pending.

Internal map.validate passed. map.save, map.export and the validated pass-002 map match SHA256 5eedd21f0a32d928a441c1254f3bd88417129255234b66c451b416ea99b877b1. python3 run.py checkpoint pass-002 returned byte_identical true. Input SHA256 remains 3f10699d1d0b39451c80dfd0fd78ceb1205e767ae53197b159b59206839f07f9. Disk free 20 GiB, scratch 464 KiB. There were no toolkit issues found.

[Prior state](r2/state-pass-001.json), [rejection review](redirect/r1-returns/review.md), [routes](scenarios.json), [state](state.json), [map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [verification](pass-002-verification.json), [toolkit report](toolkit-issues.md).

|Physical bank|Code|Data incl. images, padding and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|7|8185|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|7|8185|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|7|8185|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|7|8185|8192|0|
|PRG 8|5421|2771|8192|0|
|PRG 9|7|8185|8192|0|
|PRG 10|7221|971|8192|0|
|PRG 11|5233|2959|8192|0|
|PRG 12|1057|7135|8192|0|
|PRG 13|2341|5851|8192|0|
|PRG 14|7045|1147|8192|0|
|PRG 15|5089|3103|8192|0|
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

## Round 2 commentary handoff and redirect closure in progress

Input and output [pass-002](pass-002-verification.json). [Commentary handoff](r2/commentary.md) and [review](../commentary/progress.md) cover 751 regions and 1,497 unit fragments. The [verification](../commentary/verification.json) passed and the [reading copy](../commentary/reading-after.asm) was refreshed. Previous commentary preserved in [round 1](round-1/commentary/progress.md). No pending readability ranges or lead IDs consumed or produced. Redirect scope is limited to closing the ledger under the user exception. Final editorial acceptance pending.

## Round 2 redirect handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Closure](redirect/r2-closure/review.md) confirmed the internal map matches pass-002 with no gaps or Unknown regions. Input and output remain pass-002. The two Manual Data exceptions retain unknown meaning. [Lead history](leads.json) has no added, updated or ready IDs. Zero additional bytes proposed or accepted. No new experiments or toolkit issues. Free disk 20 GiB, scratch 464 KiB. Final editorial audit pending.

## Round 2 terminal handoff — complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Of these, 262,158 bytes retain structural evidence from pass-001. The remaining two bytes at [[92060,1],[124648,1]] are user-authorized Manual Data of unknown meaning. Neither $60 is proven to be code or noncode. See the [retained rationale and bank totals](r2/counts.md) and [prior review](redirect/r1-returns/review.md). There are 33,442 code bytes and 228,718 other classified bytes. Sampled execution remains 7,821 bytes including 2,037 artificial-only. [Scenarios](scenarios.json) include an artificial ending route. No natural boss victory is claimed.

Final review entered and left [pass-002](pass-002-verification.json) unchanged. No lead IDs consumed or produced after [redirect closure](redirect/r2-closure/review.md). The [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [inventory](../commentary/review.json) agree across all 751 regions. [Editorial review](../commentary/editorial-audit.md), [strict audit](../commentary/audit.json) and [fresh verification](../commentary/verification.json) passed for 1,497 reviewed fragments. The configured binary validated the store, portable map and checkpoint. Both generated and commented objects independently linked with the toolkit's ld65 and matched input/game.nes by cmp.

[Archive options](../archive-options.json) retain the exception, final documents and US game profile. All 22 Markdown paths are accounted for. Only three duplicated round 1 instruction files are listed for omission. No archive, publication or cleanup performed. Free space 20 GiB, scratch 724 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
