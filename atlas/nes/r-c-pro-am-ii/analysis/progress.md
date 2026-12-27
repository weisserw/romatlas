# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no checkpoint or incoming leads. Baseline pending.

## Round 1 disassembly handoff — incomplete

[Baseline verified](baseline-verification.json) once from initialized workspace. [Pass-001](pass-001-verification.json) passed map.validate, saved [state](state.json), exported [current](../maps/current.json), validated the stock map and rebuilt [assembly](../generated/pass-001/game.asm) byte-identically. [Frozen map](../maps/pass-001.json) SHA-256 d14271b7898aa4e13c3671b3611f587341f5165a05529d11d2d1515102cf426e. ROM SHA-256 8b09b892d0623c223072a09a293de5d61d5a70e8fb4b6acddcf11c51b15598b6.

No incoming leads. [Investigation and methods](investigation.md) document replicated AxROM stubs, service vectors, split handlers, repeated data, references and boundaries. All 1,282 mapped regions carry structural evidence. 25,531 decoded instructions, 7,195 observed starts across [scenarios](scenarios.json) including ordinary racing and RAM-assisted challenges, model shop and final league screen. Full commentary and editorial review pending. Redirect should inspect the 26-byte split-table fragment in window 2 and 19 isolated return bytes. No toolkit blockers and [no toolkit issues found](toolkit-issues.md). No prior evidence removed.

ROM classification: 99.98% (262115 / 262160 bytes classified; 45 bytes unknown).

Physical 8 KiB PRG banks. Data includes Text and Padding. Observed is a subset of code, including RAM-assisted scenarios. Header counted separately.

|Bank|Code|Data|Classified|Unknown|Observed|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|5345|2846|8191|1|2093|
|1|4101|4088|8189|3|1128|
|2|7216|974|8190|2|1684|
|3|5736|2454|8190|2|1236|
|4|2590|5602|8192|0|1531|
|5|0|8192|8192|0|0|
|6|0|8192|8192|0|0|
|7|504|7688|8192|0|73|
|8|1391|6775|8166|26|1121|
|9|663|7529|8192|0|92|
|10|465|7727|8192|0|62|
|11|3774|4417|8191|1|887|
|12|2692|5500|8192|0|201|
|13|0|8192|8192|0|0|
|14|0|8192|8192|0|0|
|15|666|7526|8192|0|580|
|16|2338|5854|8192|0|506|
|17|2397|5795|8192|0|1054|
|18|0|8192|8192|0|0|
|19|125|8067|8192|0|22|
|20|1430|6762|8192|0|57|
|21|697|7495|8192|0|409|
|22|6556|1627|8183|9|2251|
|23|2019|6172|8191|1|76|
|24|4079|4113|8192|0|352|
|25|0|8192|8192|0|0|
|26|0|8192|8192|0|0|
|27|66|8126|8192|0|22|
|28|633|7559|8192|0|264|
|29|0|8192|8192|0|0|
|30|0|8192|8192|0|0|
|31|66|8126|8192|0|22|
|Total|55549|206566|262115|45|15723|

Remaining physical offsets (inclusive, hexadecimal) are $005FB, $031E8, $0356D, $03BDE, $048F5, $049AF, $0673B, $07D36, $1030F–$10328, $16D72, $2C19E, $2C24F, $2C847, $2CBEC, $2D268, $2DB08, $2DF36, $2DF55, $2DF83, $2E384.

## Round 1 — commentary active

Input pass-001, verified map d14271b7. Coordinator recounted unique physical bytes and checked checkpoint hash. No ready leads consumed.

## Round 1 commentary handoff — pass-001

[Current-source review](../commentary/progress.md) covers all windows, with 1,302 reviewed [regions](../commentary/review.json) and 1,876 unit records. The [source](../commentary/source/game.asm) rebuilt [byte-identically](../commentary/verification.json) after correcting replicated reset jump aliases. [Reading copy](../commentary/reading-after.asm) refreshed. All current-source ranges reviewed, editorial audit pending. Existing per-bank counts, ROM and map hashes, scenario scope and 45 unknown bytes unchanged. [Redirect questions](../commentary/uncertainties.md) cover transfer-source holes, paired exits, biased tables and the template endpoint. No new classification or runtime claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 1 [commentary handoff](../commentary/progress.md) on unchanged pass-001. All 1302 scaffold entries and 1876 units reviewed, [verified](../commentary/verification.json) source 6a9e8e5e included in reading copy. No lead IDs consumed or produced. [Two residual classes and biased indices](../commentary/uncertainties.md) for investigation.

## Round 1 — redirect active

Input pass-001 and current commentary. No incoming lead IDs.

## Round 1 redirect handoff — pass-001

[Review and rejection analysis](redirect/r1-contracts/review.md) and [internal complement with neighbors](redirect/r1-contracts/ledger.txt) for unchanged d14271b7. Added [R1-transfer-gap](leads.json) for independent validation of Static Data $1030F–10328, based on class writers, parallel shape holes and a truncated alternate instruction stream. Proposed 26, accepted here 0. All 45 unknowns and previous per-bank counts unchanged. Other 19 isolated $60s reviewed against targeted exits, paired paths and biased consumer bounds. Spare bytes and extra returns remain ambiguous. [Existing progression](scenarios.json) reused through league ranking. No new execution, edits to classification or rebuild claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — disassembly active

Input pass-001 and R1-transfer-gap from [redirect](redirect/r1-contracts/review.md). Prior commentary preserved in place pending baseline comparison.

## Round 2 disassembly handoff — pass-002 incomplete

[R1-transfer-gap](leads.json) verified. [Annotation](pass2/annotate.py) adds region 1283, 26 bytes Static Data in physical bank 8 at $1030F..10328 (w2:$82FF..8318). Paired frame planes, independent shape IDs and a truncated alternate load support generic data. All 1,282 earlier region records preserved exactly. All 1,283 have evidence. [Checks](pass2/verify.py) include comparison of all 7,195 saved instruction starts against pass-001 gaps. None intersected. Observed remains 15,723 bytes of 55,549 code bytes. [Scenarios](scenarios.json) reused ordinary driving and pause, edited challenges, shop, late race and terminal league ranking through title return. No further identified credits or boss route, new execution or state edits. Remaining 19 isolated $60 bytes lack a distinguishing structural contract. See [investigation](investigation.md) and [review](redirect/r1-contracts/review.md). Refresh commentary at the transfer plane and audit the current source before the next redirect review.

Internal validation, [save](state.json), [export](../maps/current.json), stock validation and [byte-identical rebuild](pass-002-verification.json) passed. [Frozen map](../maps/pass-002.json) SHA-256 aa395cfb3c802cb454945e71c0dc58406f3061c889ce3fb2c9640236be3a05ff. [Generated source](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

Physical 8 KiB PRG banks. Data includes Text and Padding. Observed is a subset of code, including RAM-assisted scenarios. Header counted separately.

|Bank|Code|Data|Classified|Unknown|Observed|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|5345|2846|8191|1|2093|
|1|4101|4088|8189|3|1128|
|2|7216|974|8190|2|1684|
|3|5736|2454|8190|2|1236|
|4|2590|5602|8192|0|1531|
|5|0|8192|8192|0|0|
|6|0|8192|8192|0|0|
|7|504|7688|8192|0|73|
|8|1391|6801|8192|0|1121|
|9|663|7529|8192|0|92|
|10|465|7727|8192|0|62|
|11|3774|4417|8191|1|887|
|12|2692|5500|8192|0|201|
|13|0|8192|8192|0|0|
|14|0|8192|8192|0|0|
|15|666|7526|8192|0|580|
|16|2338|5854|8192|0|506|
|17|2397|5795|8192|0|1054|
|18|0|8192|8192|0|0|
|19|125|8067|8192|0|22|
|20|1430|6762|8192|0|57|
|21|697|7495|8192|0|409|
|22|6556|1627|8183|9|2251|
|23|2019|6172|8191|1|76|
|24|4079|4113|8192|0|352|
|25|0|8192|8192|0|0|
|26|0|8192|8192|0|0|
|27|66|8126|8192|0|22|
|28|633|7559|8192|0|264|
|29|0|8192|8192|0|0|
|30|0|8192|8192|0|0|
|31|66|8126|8192|0|22|
|Total|55549|206592|262141|19|15723|

Remaining physical offsets (inclusive, hexadecimal) are $005FB, $031E8, $0356D, $03BDE, $048F5, $049AF, $0673B, $07D36, $16D72, $2C19E, $2C24F, $2C847, $2CBEC, $2D268, $2DB08, $2DF36, $2DF55, $2DF83, $2E384.

## Round 2 — commentary active

Input pass-002 aa395cfb after acceptance of R1-transfer-gap. Coordinator verified unique counts and checkpoint hash.

[Round 2 commentary](../commentary/progress.md) returned unchanged pass-002 with 1,302 reviewed intervals, 1,880 units, source hash verified and reading copy refreshed. No lead IDs produced or consumed. [Correction](../commentary/uncertainties.md) to the archived first review confirmed by w5 $C7C1 and $C8DC. Event type 2 selects $89, paired type 1 does not select it through this test. No change to transfer extent.

## Round 2 — redirect active

Input pass-002 and current commentary. R1-transfer-gap verified. Reassess the residual review on the updated evidence.

[Redirect 2](redirect/r2-driver/review.md) reviewed pass-002 aa395cfb and [refreshed the ledger](redirect/r2-driver/ledger.txt). Resolved the apparent w0 $C99F dispatch match as outside the four-driver layout. The event correction does not extend recovery or motion dispatch. Zero proposed or accepted bytes this phase. Incomplete with 19 remaining and no ready leads. Coordinator rejection review pending.

## Coordinator rejection review — pass-002

Inspected both linked reviews, the edge and paired-load ledger, current driver dispatch and operand bytes, event exits, recovery cap, standings fields, template, sprite skip, guidance and steering paths. The four handlers exhaust the independently supported driver combinations. The two operand bytes at X=$90 only reproduce a number. For the paired skips even the matching duplicated lengths fit both a spare and an extra return. The data tails lack a continuing pattern or a separate exit contract. The 85 supported neighboring returns give useful comparisons but their selection cannot establish a rule requiring a caller. No narrower byte subset or independent discriminator emerged. The final ranked route and both bonus routes are recorded. No supported untried later transition remains. Accept redirect exhaustion with 19 ambiguous bytes and no ready IDs. No change in classification. Proceed to editorial acceptance.

## Terminal handoff — incomplete ROM classification

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

Round 2 ends at [pass-002](pass-002-verification.json), map SHA-256 aa395cfb3c802cb454945e71c0dc58406f3061c889ce3fb2c9640236be3a05ff. Both map validators passed. The per-bank table and exact physical offsets above remain current. Code covers 55,549 bytes including 15,723 observed in the [scenarios](scenarios.json). Data including text and padding covers 206,592 bytes. All 1,283 classifications have evidence. [Lead history](leads.json) records R1-transfer-gap verified, no outstanding ready IDs. The [second review](redirect/r2-driver/review.md) and [first review](redirect/r1-contracts/review.md) explain why 19 isolated $60 bytes remain ambiguous. Reopen only on changed evidence or a discriminating inference. No toolkit issues found in the [report](toolkit-issues.md).

[Editorial acceptance](../commentary/progress.md) corrected the standings fields and adjacent results explanations. [Audit](../commentary/audit.json) passed for 1,302 intervals and 1,881 units, including explicit uncertainty for the 19 unknowns. [Assembly](../commentary/source/game.asm) SHA-256 649b2a9b96ea43a192296b2f987325de0bd121eac0e5af30da582de5088fb2a4 rebuilt byte-identically. [Reading copy](../commentary/reading-after.asm) refreshed. [Archive options](../archive-options.json) preserve both rejection reviews and the superseded commentary findings, excluding only duplicate round 1 instructions from the extra Markdown. No archive or publication performed.
