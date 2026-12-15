# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly underway

Input is the initialized workspace, no prior checkpoint or ready leads. Baseline pending.

Verified baseline rebuild with configured binary, maps/baseline.json SHA256 8bc0a3b6793c1f8e6c5cd5a6cd3709586a7f046f6baa72c0c4246c325af6f6fb. Title and fixed-bank tag confirm The Magic of Scheherazade USA. Work in analysis/r1. scan.py builds candidate graph from verified vectors, MMC1 dispatcher, inline tables and actor state dispatch. No incoming leads. Mid-pass candidate inspection continues, counts pending annotation. Local [toolkit report](toolkit-issues.md).

### Round 1 · disassembly handed off incomplete

ROM classification: 99.85% (261768 / 262160 bytes classified; 392 bytes unknown).
Counter({'Data': 186295, 'Code': 75321, 'Text': 152})
|Slice|Classified|Unknown|
|---|---:|---:|
|Header|16|0|
|PRG 0|8192|0|
|PRG 1|8192|0|
|PRG 2|8002|190|
|PRG 3|8092|100|
|PRG 4|8192|0|
|PRG 5|8160|32|
|PRG 6|8192|0|
|PRG 7|8191|1|
|PRG 8|8192|0|
|PRG 9|8170|22|
|PRG 10|8186|6|
|PRG 11|8188|4|
|PRG 12|8188|4|
|PRG 13|8192|0|
|PRG 14|8191|1|
|PRG 15|8160|32|
|CHR 0|8192|0|
|CHR 1|8192|0|
|CHR 2|8192|0|
|CHR 3|8192|0|
|CHR 4|8192|0|
|CHR 5|8192|0|
|CHR 6|8192|0|
|CHR 7|8192|0|
|CHR 8|8192|0|
|CHR 9|8192|0|
|CHR 10|8192|0|
|CHR 11|8192|0|
|CHR 12|8192|0|
|CHR 13|8192|0|
|CHR 14|8192|0|
|CHR 15|8192|0|

Unknown physical ranges, hex half-open

0419e–041a5 04241–04243 04431–04437 055ed–055ee 05662–05664 05d90–05dcb 05ec4–05f35 0605d–06073 060e6–0611d 061f9–06210 0b7ef–0b80f 1000f–10010 13feb–14001 14474–14477 1482c–1482f 17056–17057 177de–177e1 18050–18051 19661–19664 1c010–1c011 1e1a9–1e1ab 1e7e5–1e7e7 1e968–1e96b 1e9f8–1e9fb 1ea8d–1ea8e 1f153–1f154 1f268–1f269 1f277–1f280 1f2d5–1f2d6 1f6c4–1f6ca 1f718–1f71b 
Natural 1466 artificial 4389 union 4621 outside primary starts: []

**Checkpoint** pass-001-final. Configured binary validated, saved internal state and exported maps/current.json. Both equal maps/pass-001-final.json SHA256 a845ea1244d43af83690d8d3305874a32cfc7544934b6a319c081cbde8bc4aa1. [Byte-identical verification](r1/final.log) for generated/pass-001-final returns ROM SHA256 14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a. pass-001 and pass-001-refined are earlier verified snapshots with the same byte counts, superseded by stronger evidence and more specific room annotations in this pass.

**Evidence** [investigation](investigation.md), [gameplay](gameplay.md), [scenarios](scenarios.json), [input sequence](r1/session.txt) and [driver](r1/play.py). Execute sequence in order with a fresh serve process through the driver, which fully reasserts buttons after each restore. Use a separate local replay output directory to preserve the captures. First exploratory attempts used the wrong button parameter and an unbounded final pagination condition before the clean replay. These contributed no classifications. A 160-frame all-traced experiment timed out at 30 s. Clean replay used zero detail capacity and short trace windows around events, with untraced waits. Final trace.summary recorded 135 traced frames, 1283311 Instruction events, 10823863 detail drops by design, zero aggregate drops and no budget stops on that timeline. [Contexts](r1/allcontexts.json) and [coverage](r1/allcoverage.json) distinguish artificial from natural. Coverage entries count provenance separately, union above counts each physical opcode once. All mapped structure Static, fetch claims only in the runtime evidence.

Normal title, password UI, new-game prologue. Artificial END dialogue, 5W class, portal, chapter card and town, movement, jump and inventory. Fire Division encounter and commands from a supported room-selector patch and bank call. Terminal $98 and $99 reloads matched CHR records, but boss identity and fight not established. Further probing requires event prerequisites. No ready leads to verify. Remaining work includes fragmented local code and tiny uncertain tails described in the investigation, plus commentary and editorial review. [Toolkit report](toolkit-issues.md) has one missing feature NES-001, zero suspected or confirmed bugs. $1000F/$1C010 are one logical split EOR immediate not representable as contiguous Code. Whole-ROM classification blocked there. Remaining independent work can proceed.

Replay command from workspace root using a fresh output location, with the same binary and unchanged input.

```sh
R1_OUTPUT=analysis/r1/scratch/replay python3 analysis/r1/play.py < analysis/r1/session.txt
```

## Round 1 · commentary underway

Input pass-001-final. Coordinator checked nonoverlapping classified coverage and matched current map and rebuilt image against the checkpoint and original. No lead IDs consumed or produced. All currently classified source needs review.

## Round 1 · commentary handoff

Input and output classification checkpoint pass-001-final unchanged. [Commentary handoff](../commentary/progress.md) covers all 609 entries including all unresolved boundaries. [Verification](r1/commentary-verified.log) byte-identical, reading copy refreshed, editorial acceptance pending. No lead IDs consumed or issued. [Questions for redirect](../commentary/uncertainties.md) include the apparent null selector reached from $6137, short actor jumps and displaced audio/display logic. The 392 unknown bytes still include the NES-001 split operand pair.

Round 1 commentary revision, same pass-001-final. Refined short and path-sensitive summaries across the listing. See [updated handoff](../commentary/progress.md) and [fresh byte-identical verification](r1/commentary-refined.log). Reading copy current. No coverage, toolkit findings or lead ID changes.

## Round 1 · redirect underway

Input pass-001-final and revised commentary (2190 units, verified). Investigate 31 intervals and commentary questions, including terminal progression prerequisites. No incoming lead IDs.

## Round 1 · redirect handoff

[Attempt r01-contracts](redirect/r01-contracts/findings.md), pass-001-final unchanged, 261768 classified, 392 unknown across 31 intervals. [Leads](leads.json) R01-CLASS, R01-WINDOW, R01-PACKET, R01-SCENE, R01-AUDIO, R01-ACTOR, R01-WRAPPER, R01-SPLIT and R01-RESIDUE propose 357 bytes, zero accepted here. Independent review should separate fragment boundaries and defer individual weak prefixes if warranted. The 35 unproposed bytes are listed by physical offset in the pass record. [Ledger](redirect/r01-contracts/ledger.txt) and findings give dispositions. NES-001 remains the only missing feature, no new toolkit issues. Later chapter fields, final boss and ending transition visited artificially. Exact input, snapshot and trace references in the attempt. No further supported gameplay or structural continuations identified before independent validation.

## Round 2 · disassembly underway

Input pass-001-final. Review the nine R01 proposals from r01-contracts. Prior commentary is frozen for carry-forward.

## Round 2 · disassembly handoff, pass-002 incomplete

[Independent review](r2/review.md) and [outcomes](leads.json). Verified R01-CLASS 6, R01-WINDOW 11, R01-PACKET 59, R01-SCENE 213, R01-AUDIO 32, R01-ACTOR 9, R01-WRAPPER 12, R01-SPLIT 7 and R01-RESIDUE 8. The paired +3 displacement at $1F6C5 and $1F718 also supports nine bytes including one isolated residue. Total gain 366, all Static. No outstanding ready leads. [Per-bank counts and exact complement](r2/report.md). [Checks](r2/verify.log), [validation and save](r2/apply.log), [byte-identical verification](r2/checkpoint.log). Internal state, current export and [checkpoint](../maps/pass-002.json) SHA256 85e0c223b33e2fa4e3365bb62f6bc493fcb73429cdf17c5973578ada69410122. Generated pass-002 ROM SHA256 14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a.

Reused [scenarios](scenarios.json) including normal title, menu and prologue, artificial later chapters, battle, boss and closing transition. No new runtime claims. [Prior contexts](r1/allcontexts.json) and [redirect contexts](redirect/r01-contracts/contexts.json) contain no fetch in the additions. Readability review still needed for current source. Preserve literal displaced targets. Remaining NOPs, isolated tails and short duplicates detailed in review. [Toolkit report](toolkit-issues.md) unchanged, zero confirmed or suspected bugs and one missing feature NES-001 blocking the noncontiguous $BFFF EOR pair.

ROM classification: 99.99% (262134 / 262160 bytes classified; 26 bytes unknown).

608 Static annotations with evidence, including all 578 prior annotations unchanged. {'Data': 186314, 'Text': 152, 'Code': 75668}

|Slice|Code|Data including Text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|1965|6227|8192|0|
|PRG 1|1512|6680|8192|0|
|PRG 2|6169|2022|8191|1|
|PRG 3|3974|4218|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|3687|4505|8192|0|
|PRG 6|3640|4552|8192|0|
|PRG 7|8151|40|8191|1|
|PRG 8|4513|3679|8192|0|
|PRG 9|12|8170|8182|10|
|PRG 10|7202|990|8192|0|
|PRG 11|7122|1069|8191|1|
|PRG 12|7024|1164|8188|4|
|PRG 13|6639|1553|8192|0|
|PRG 14|7598|593|8191|1|
|PRG 15|6460|1724|8184|8|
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

Unknown physical ranges, hex half-open

055ED–055EE 1000F–10010 13FEB–13FF3 13FFF–14001 17056–17057 18050–18051 19661–19664 1C010–1C011 1E968–1E96B 1E9F8–1E9FB 1F153–1F154 1F268–1F269 

Saved accepted physical opcode starts across both datasets, deduplicated by offset. Natural 1466 artificial 5656 union 5873 out of 35174 classified starts. All match the primary layout.

## Round 2 · commentary underway

Input pass-002, 366 new static bytes. Count, current map and rebuilt image independently checked. Carry forward the revised pass-001-final source and review by physical identity.

## Round 2 · redirect underway

Input pass-002, 12 intervals plus region-598 audio evidence correction flagged during commentary. Confirmed current-source rebuild matches input.

### Round 2 · redirect handoff

[Pass-002](../maps/pass-002.json), 262134 classified and 26 unknown. [r02-seams](redirect/r02-seams/findings.md) extends matching across gap boundaries and checks an independent event vector. [Ready](leads.json) for disassembly review of 7 proposed Static bytes across 3 seams plus region-598 evidence repair. No classification changes in redirect. [Ledger](redirect/r02-seams/ledger.txt) and findings cover the remaining 19 bytes if all accepted. Reused prior gameplay to the ending. No new toolkit issues.

## Round 3 · disassembly underway

Input pass-002, r02-seams proposals including region-598 correction. Review each independently.

## Round 3 · pass-003 incomplete

[Review](r3/review.md), [lead outcomes](leads.json), [validation](r3/apply.log), [checkpoint](../maps/pass-003.json) and [byte-identical rebuild](pass-003-verification.json). Verified R02-CURSOR 1 Code, R02-CLIP 3 Data, R02-TILE 1 Data and 2 Code, R02-AUDIO evidence only for region 598. Both shifted targets start INY. All additions Static. No ready leads remain. State, export and checkpoint SHA256 8d1327a805297134362b41b80fd764c514f16978d5b92d9adb20414833bac137. Rebuilt ROM SHA256 14bdedf0795eaa207e9e9346fd506b22d8035a7443779bfd87caeecd61bc408a.

Reused [scenarios](scenarios.json) from title and prologue through artificial chapter visits, encounters, final boss and ending. No new runtime claims. Commentary should carry forward the reviewed listing, integrate four new regions and correct AdvanceMessagePointer to advance by Y. Residual NOPs, isolated returns and $1E9F8 need a discriminating contract. [Toolkit issues](toolkit-issues.md) unchanged, one missing feature NES-001 blocking two split instruction bytes, no confirmed or suspected bugs.

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

612 Static annotations with evidence, including all 608 prior annotations preserved except evidence for 598. {'Data': 186318, 'Text': 152, 'Code': 75671}

|Slice|Code|Data including Text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|1965|6227|8192|0|
|PRG 1|1512|6680|8192|0|
|PRG 2|6170|2022|8192|0|
|PRG 3|3974|4218|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|3687|4505|8192|0|
|PRG 6|3640|4552|8192|0|
|PRG 7|8151|40|8191|1|
|PRG 8|4513|3679|8192|0|
|PRG 9|12|8170|8182|10|
|PRG 10|7202|990|8192|0|
|PRG 11|7122|1069|8191|1|
|PRG 12|7024|1167|8191|1|
|PRG 13|6639|1553|8192|0|
|PRG 14|7598|593|8191|1|
|PRG 15|6462|1725|8187|5|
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

Unknown physical ranges, hex half-open

1000F–10010 13FEB–13FF3 13FFF–14001 17056–17057 18050–18051 1C010–1C011 1E9F8–1E9FB 1F153–1F154 1F268–1F269 

Saved accepted physical opcode starts across both datasets, deduplicated by offset. Natural 1466 artificial 5656 union 5873 out of 35177 classified starts. All match the primary layout.

### Round 3 · disassembly handoff

Pass-003 verified, 7 new Static bytes plus corrected region 598. [Review](r3/review.md) includes all four outcomes and residuals. Integrate IDs 612–615 and correct AdvanceMessagePointer (Y) in commentary. 19 unknown bytes include the two blocked by NES-001. No new runtime evidence or toolkit issues.

## Round 3 · commentary underway

Input pass-003, count and byte rebuild checked. Round 2 redirect produced R02-CURSOR, R02-CLIP, R02-TILE and R02-AUDIO, all verified in round 3 disassembly. Carry forward pass-002 commentary with the changes listed in r3/review.md.

### Round 3 · commentary handoff

[Pass-003 readability complete](../commentary/progress.md), 621 entries and 2,208 units including nine explained Unknown intervals. [Byte-identical verification](r3/commentary-verified.log) passed and reading copy refreshed. [Limitations](../commentary/uncertainties.md) retain 19 unresolved bytes, including the NES-001 pair. No new toolkit issues or runtime claims. Editorial audit pending.

## Round 3 · redirect underway

Input pass-003 after commentary verification, 19 unknown bytes in nine intervals. Round 2 commentary handoff used pass-002 unchanged, 620 entries and 2207 units, verified byte-identical, no lead IDs, region 598 correction forwarded (see analysis/round-3/commentary/progress.md).

### Round 3 · redirect handoff

[r03-contracts rejection review](redirect/r03-contracts/review.md) on verified pass-003. [Ledger](redirect/r03-contracts/ledger.txt) retains 19 unknown bytes in nine intervals. No ready leads, zero proposed or accepted. New tests of return-address encoding, overlapping pair-six slot 32, shared coordinate tails, NOP incoming paths and APU store endings do not distinguish 17 bytes. Two more are the supported EOR blocked by the existing [NES-001 missing feature](toolkit-issues.md). No new toolkit issues found. Reused gameplay through ending. [Lead history](leads.json) updated. Incomplete pending coordinator review.

### Coordinator rejection review · pass-003

Accepted the [r03 review](redirect/r03-contracts/review.md) after checking its [physical ledger](redirect/r03-contracts/ledger.txt), [decoded comparisons and selector tests](redirect/r03-contracts/check.txt), the current assembly and [actual rejected annotations](r1/boundary.log). The repeated coordinate suffix ends before the EA run. FF follows it in other banks, but the displaced wrapper here gives the eight EAs a viable delay path. Accepted inline NOPs and the branch to $1D325 show why neither uniformity nor a preceding return is decisive in these particular gaps. The independent entries after the fixed singletons leave prefix use possible. A complete mask domain rules out the ordinary 17th mask. Slot 32 overlaps the next opcode and enters the second increment at $A560 with no established packet contract. Neither result separates an isolated RTS from residue. The audio ending lacks the matched store/return layout used to accept the tile tail. Seven real $4015 stores continue, which weakens that analogy without refuting a clipped store or proving ORA. Minus-one word matches are accounted for by other operands and data. No natural caller requirement applied. Finally the $BFFF opcode and $C000 immediate join the signed adjustment under [6,7,14,15]. Substituting contiguous file $10010 would read the wrong byte. Both supported annotation trials failed. Keep two Unknown for NES-001 and 17 for ambiguity. No remaining improved method or ready leads. Terminal structural outcome incomplete. Final editorial acceptance in progress.

### Final editorial handoff · pass-003

[Editorial review](../commentary/editorial-audit.md) complete. [Audit](../commentary/audit.json) passed for 621 entries and 2,208 units, including fresh byte-identical verification and the [refreshed reading copy](../commentary/reading-after.asm). All nine unresolved intervals explained. Structural classification remains incomplete with 19 unknown bytes. No new toolkit findings.

## Terminal handoff · round 3 · incomplete ROM classification

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

[Pass-003](../maps/pass-003.json) is current. [Per-bank counts and exact physical residuals](r3/report.md), [rejection review](redirect/r03-contracts/review.md), [lead history](leads.json), [scenarios](scenarios.json), [reading copy](../commentary/reading-after.asm), [editorial audit](../commentary/audit.json) and [verification](../commentary/verification.json). All 13 leads verified, none pending. Structural counts are 75,671 Code, 186,318 Data and 152 Text. Execution evidence covers 5,873 of 35,177 instruction starts including debugger-assisted visits. Natural completion is unverified. [NES-001](toolkit-issues.md) is one missing feature, with no suspected or confirmed toolkit bugs recorded.

Coordinator confirmed store and map validation, matching frozen and current map hashes, byte-identical baseline, checkpoint and commentary builds, current source digest and reading copy, and review status and locations for all 621 entries and 2,208 units. The [document selection](../archive-options.json) preserves 14 additional analysis and handoff documents. The only six omissions are duplicate phase instructions in the two historical commentary snapshots. US release evidence is in [gameplay](gameplay.md). No archive, cleanup or publication performed. Reopen structural work if evidence distinguishes the 17 ambiguous bytes or a supported representation becomes available for the split instruction.
