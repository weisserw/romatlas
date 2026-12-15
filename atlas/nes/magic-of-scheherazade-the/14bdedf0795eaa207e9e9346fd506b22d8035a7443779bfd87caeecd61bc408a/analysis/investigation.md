# Investigation ledger

At initialization — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · structural evidence

* See [graph reconstruction](r1/scan.py), [decoder helper](r1/read.py), [reviewed regions](r1/candidates.json), [annotation procedure](r1/build.py) and [verification](r1/checkpoint.log). File offsets include the 16-byte header. Bank pairs 0 through 6 in these scripts mean physical slots [2b,2b+1,14,15]. Pair 7 denotes the permanent high half with the low pair left unasserted. The $E871 startup writes the MMC1 reset then control $1F. $E596 serializes the PRG value. $E11E saves the previous pair selector, calls through $E16A, and restores it. NMI selects pair 0 for the audio tick at $8000 and restores $39. This supports following local direct calls while treating fixed-to-low transfers separately.
* [Static discovery](r1/vectors.json) from reset/IRQ $E19B and NMI $E3C9, 60 candidates with no diagnostics, seeded the engine paths. Runtime contextual roots and ordinary control flow plus fixed bank-call gates and slot-specific dispatch expanded these. $E17B pops a return word and consumes selector and bank bytes. $E97D pops the return and dispatches through following LE words indexed by 2A. The reviewed slices end at code or a format change. Null holes and all physically supported handler contracts count structurally, no implication all indices occur. $E000–$E11D increment ladders select entries through $3A. Pair 5 $803A tests live actor state, uses type times two to select a row at $80E5 and state low nibble to load ($02), then $8090 exits via that vector. [Type](r1/pointers140f5.json) and [title](r1/pointers1a8bd.json) pointer checks are hypotheses corroborated by these consumers and coherent handler flow, shared state fields and exits.
* Additional routine contracts in scan.py include matching actor fields and tail calls, frame waits and PPU queues, companion battle services and paired arithmetic helpers. Primary code layout at $4B9B uses STY $0E. A call to $8B8C would overlap it (ASL $00A9), no second physical classification. $5BF6/$5BF9/$5BFC use BIT abs to skip LDA immediate alternatives at +1. Preserve alternatives in commentary. Confirmed branch barriers include LDX #0 then BEQ at $16EA8 and BCS then complementary BCC at $14E63. The $BFFF noncontiguous immediate is tracked as [NES-001](toolkit-issues.md).
* Data review compared graph occupancy and references to [gap scan](r1/gaps.py), candidate opcode runs, adjacent bytes and matching layouts. Long packed stretches include audio periods and command streams, marked-up strings ($2C space, $30=A), menu tile packets, battle tuples, sprite and screen records. CHR combines planar tiles, repeated fonts, message data, room records and compressed blocks. The PPU backing slices are generic data because image-only boundaries are not established. Data evidence and exact limits are in the annotated map. No execution inferred for untraced blocks. Observations cited separately, all map classifications conservatively Static.
* No incoming leads. Redirect should inspect fragmented paths in the $5D90–$6210 switch-pair gaps. $605D calls into a current $E97D table and $5DBE jumps into tile data, which argues against following stale absolute targets but does not refute the local routines. Compare the aligned palette queue builder near $6160 to the current bank-6 fade, and $61F9 to $1BF61. Compare $B7EF–$B80E to the preceding $20 bytes (local operands shift). Check tiny alternate entries and tails against independent contracts. At $13FF3 the calls resolve mid-instruction in current fixed code, so inspect the NOP prefix, tail return and candidate old service separately. These need targeted review beyond the direct graph.

### R1 verification and evidence refinements

[Refinement](r1/refine.py) rechecked the five single-byte Data classifications and nearby short fields. $0013 sits between JMP and even bank vectors, $800F is at the pair end after RTS, $1E00F and $1F6AF are stranded $FFs after RTS before independent code, and $1F076 follows BNE after $E85D returns with NZ from LDA #$F8. No filler purpose inferred. [Final edits](r1/precision.py) correct two explanations in the intermediate refined map (addition at $C9C1 and the SLO decode at $FCD2) and remove an unsupported position interpretation. [Final verification](r1/final.log) supersedes both earlier checkpoints. The graph file and candidates describe the first build. Consult state.json for final annotations.

$37010 is the effective CHR directory base. Its +$18 word addresses $3968B with five offsets and the following word supplies the end $3C4C5. Pair 8/9 $82A1 uses chapter Y, A=$18 via $EE93 and 16*$AB to fetch 16 bytes into $B0–BF. Chapter bases $39695/$39EC5/$3A755/$3B0E5/$3BB25 yield 131/137/153/164/154 rooms. All four +4..7 links per record are valid within chapter or $FE/$FF. The RAM evidence in [gameplay](gameplay.md) corroborates chapter 5. CHR is mixed noncode storage, with these records distinguished explicitly from tile arrays. No conflict found in [last physical coverage check](r1/report.txt).

[Per-bank counts, residuals, natural and artificial totals](r1/report.txt) apply to pass-001-final. No incoming lead IDs. One missing feature, no confirmed or suspected toolkit bugs. See [NES-001](toolkit-issues.md).

## Round 1 redirect · r01-contracts

[Plan](redirect/r01-contracts/plan.md), [31 physical gaps and trial decodes](redirect/r01-contracts/ledger.txt), [static comparisons and gameplay](redirect/r01-contracts/findings.md). [Nine ready proposals](leads.json), 357 bytes for independent review. No classifications changed. The changed methods include reconstructing separate immediate pointer halves and matching interleaved, displaced instruction streams by call contracts. The imported snapshot and every altered run are artificial. [Runtime checks](redirect/r01-contracts/check.log) and [scenarios](scenarios.json) supersede earlier deferrals, adding chapters 2 through 4, final boss, movement and closing dialogue via the postfight path.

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
