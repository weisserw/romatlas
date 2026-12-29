# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace ad903097…fc9d with no baseline, checkpoints or leads.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 99.98% (163825 / 163856 bytes classified; 31 bytes unknown).

Internal state has 19066 code and 144759 non-code (13558 Data, 98 Text, 69663 Padding, 61440 Image). All annotations Static. CPU aliases below use effective MMC1 slots [0,1,2,3], physical offset = CPU minus $7FF0. Reset $F212 and NMI $F429 validated against vectors, stack and I/O. $FE72 shifts five bits per register and $FEB1 writes PRG zero. No PRG change in sampled execution. Header 16/0 classified/unknown. Physical 8 KiB banks follow.

|Bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|PRG 0|0|8192|0|
|PRG 1|5078|3106|8|
|PRG 2|7240|952|0|
|PRG 3|6748|1421|23|
|CHR 0 through 15 each|0|8192|0|

No incoming leads. Baseline and pass-001 map validation, generation and rebuild passed, both byte_identical true. See [baseline](baseline-verification.json), [checkpoint](pass-001-verification.json), ../maps/pass-001.json and ../generated/pass-001. State and current export saved. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

See [scenarios](scenarios.json) and [gameplay](gameplay.md). Natural play includes crash, restart, combat. Artificial edits exercised 16, 26, report, game over and HAPPY ENDING. Patching only the installer stalled in NMI, corrected via ED93. 2679 unique fetched ROM PCs, 1828 natural. Each r1-*.json records accepted contextual roots as CPU integers after checking physical identity and slots. Capacity zero intentionally discards all detail, aggregate_dropped zero. Cleared aggregates after each saved group. Natural branches pooled only for fetch identity. A separate initial 150-frame default-timeout probe timed out after 3 frames, discarded and restarted. A 4-frame traced neutral replay from fly confirmed contextual discovery still stops at indirect jumps. Inputs reasserted after restore. Further repeated early play unlikely to resolve short fragments.

Structural evidence and next tasks are detailed in [investigation](investigation.md). Physical unknowns, inclusive hex, are 3FF9–3FFE, 400C–400D, 745F–7467, 7FD8–7FDF, 8004–8009. Review overwritten code and alternative mapping before adjudicating.

## Round 1 · commentary active

Input pass-001 verified. No incoming or produced lead IDs. Five fragments deferred to redirect.

## Round 1 · commentary complete for pass-001

All 333 entries, including notes on five unknowns, and 607 units reviewed. [Source progress](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [redirect questions](../commentary/uncertainties.md). Final byte_identical true, reading refreshed. No change to the pass-001 structural counts, execution evidence, ROM, state or maps. No new lead IDs. Redirect should assess the reset-stub pair, NMI fragment, post-license bytes and pre-vector tail under evidence-policy.md. No toolkit issues found ([report](toolkit-issues.md)). Final editorial audit remains pending.

## Round 1 · redirect active

Input pass-001 and reviewed commentary ec683540. Five residuals, no inbound lead IDs.

## Round 1 redirect · r1-fragments · ready
Input pass-001 and completed ec683540 commentary. [Review](redirect/r1-fragments/review.md) tests mirror transition, displaced operands, paired PPU writes and trailer alignments. [Leads](leads.json) r1-mirror, r1-nmi, r1-ppu, r1-trailer propose 20 Code and 11 Data Static for independent review, 0 accepted here. Physical unknowns inclusive 3FF9–3FFE, 400C–400D, 745F–7467, 7FD8–7FDF, 8004–8009 unchanged. [Scenarios](scenarios.json) confirm artificial bomb release, grounded ending and Mission 27 READY. No residual fetches. Previous verification retained. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 · disassembly active

Input pass-001, r1-mirror, r1-nmi, r1-ppu, r1-trailer. Independent review required.

## Round 2 disassembly · pass-002 · structural classification complete

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

336 evidence-bearing Static regions in state.json. All 328 earlier entries preserved. 19,086 code and 144,770 non-code (13,569 Data, 98 Text, 69,663 Padding, 61,440 Image). No overlap, gap or explicit Unknown. Re-decoded all 9,496 starts in their recorded views to exact ends. Header 16/0 classified/unknown. Physical 8 KiB bank totals follow.

|Bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|PRG 0|0|8192|0|
|PRG 1|5084|3108|0|
|PRG 2|7240|952|0|
|PRG 3|6762|1430|0|
|CHR 0 through 15 each|0|8192|0|

Restored and validated pass-001 state, initially identical to its checkpoint map. map.annotate added eight regions. map.validate, save and export passed. [Checkpoint report](pass-002-verification.json) confirms validation, generation and byte-identical rebuild of [pass-002](../maps/pass-002.json) in ../generated/pass-002, with current map exported. No toolkit issues found ([report](toolkit-issues.md)).

All four [leads](leads.json) verified structurally after independent checks against physical bytes, contextual decodes, earlier source and [reference audit](redirect/r1-fragments/review.md). Inclusive hex physical ranges. CPU views [0,1,2,3] except where stated. No new fragment fetched. No repeat needed absent conflicting evidence.

* r1-mirror verified. 400C–400D Data is the only E9 BF pair in PRG. In mode 2 with PRG zero it supplies $FFFC, targeting 3FF9–3FFB Code at $BFE9 under [0,1,0,1]. INC reads $80 at physical 0013. Both RMW values have bit 7 set, resetting to mode 3. Same instruction at $F2D3. Low half persists at 3FFC–3FFE Code, JMP $F212 now in restored high window, matching real reset. Both islands abut independent steering and dispatch boundaries. No observed mode 2 producer.
* r1-nmi verified. 7460–7467 Code stores to $8001 and advances through eight slots as the $FBA3 preset copy does at $FBAF. Back edge from $F458 minus 13 gives $F44B inside JSR, five bytes before store and two after the replacement starts. Fits a displaced counter reset, three-byte index store and two-byte indexed load. 745F Data fits the surviving $38 base operand independently identified by preset writes. SEC has no carry consumer before CPX. Current five-write serial routine differs. Keep literal branch destination, no entry there or inferred original board.
* r1-ppu verified. Six counted records at $FF50/6B/81/8C/A7/C2 stop at $FFC7 FF. 7FD8–7FD9 Data matches the second $2006 operand five bytes later. Six analogous PRG pairs use LDA #0 and STA between like destinations. Here 7FDA–7FDF Code uses Y and returns precisely before inverted text. ASL $20 breaks the pair without local use of result or carry. JSR $00A0 has no supporting RAM routine. First opcode and purpose unknown.
* r1-trailer verified. 8004–8009 generic Data between FF fill and vectors. All six starts converge on ROL $29A9 or LDA #$29 consuming vector bytes without an exit. $B9C5 spans ApproachSpeeds and ApproachTags. $FFF2–9 sum modulo 256 is $1F. No validated header or more specific interpretation.

[Scenarios](scenarios.json) reuse later campaign, training, ending and bomb probes. New unpatched A, Start and resume test added 56 unique starts in already classified code, including the pause sprite copy and resume path. Across all saved groups 3,012 distinct CPU starts in normal slots (5,984 instruction bytes), including 1,959 natural starts. No aggregate drops. Additional stage permutations, multiplayer or continue would not distinguish these remnants. No claim of exhaustive play or natural victory. Commentary must refresh all changed ranges and verify current source before editorial completion. Keep conjectural operand origins qualified.

## Round 2 · commentary active

Input verified pass-002. Preserve pass-001 commentary, carry valid reviews and incorporate all four accepted leads.

## Round 2 · commentary complete and redirect active

Pass-002 retained. [Commentary](../commentary/progress.md) incorporated the four accepted leads with no new IDs. 336 regions, 615 units reviewed. [Verified](../commentary/verification.json) 5fc0d3f2 byte-identical, reading refreshed. Frozen state and map match current. Redirect input is this handoff with zero residuals.

## Round 2 · redirect complete

[Closure review](redirect/r2-closure/review.md) of pass-002 b5a51fd5 and source 5fc0d3f2. Internal complement [] with 163,856 classified, 0 unknown. Checked split reset views, all decoded direct successors, 162 handler words and 3,012 sampled starts. Two apparent edge conflicts resolve as constant branch and displaced tail. [Leads](leads.json) retain four verified Static proposals accepted in pass-002, no new or ready leads. Reused later progression and ending evidence. No new scenarios or toolkit issues. Final editorial audit and verification pending.

## Round 2 · final editorial acceptance active

Pass-002 and source 5fc0d3f2. No unresolved structural leads.

## Round 2 · terminal handoff · whole-ROM structural and editorial review complete

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

[Pass-002](pass-002-verification.json) remains final. Validated internal store and current map with the configured binary. Both and both frozen inputs match the checkpoint map SHA-256 b5a51fd50166d291b22749cac37ecd887976b235d543b2998eec1a34bf345c4b. The contiguous Static inventory covers 19,086 Code, 13,569 Data, 98 Text, 61,440 Image and 69,663 Padding bytes. All four [leads](leads.json) verified, none pending or newly produced. [Closure review](redirect/r2-closure/review.md) records the two apparent edge conflicts and sampled execution separately. Execution reached 3,012 distinct starts, including 1,959 in ordinary play. The ending route used artificial progression. Historical origins and natural use of displaced fragments remain uncertain.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed. Source faba617de5747bb27e24dbe9ee1ef46e407caa18f5bcdca7ba6694d0841a6214 matches [verification](../commentary/verification.json) and the [reading copy](../commentary/reading-after.asm) inside its wrapper. Checked all 336 regions and 615 unit labels against current source and inventory. Rebuild matches unchanged input ad903097edc49311ccc61f0b0c0530aab2326bec3137ee5448375a417ef7fc9d. See [limitations](../commentary/uncertainties.md). No toolkit issues found ([report](toolkit-issues.md)).

Reviewed scripts/archive.py selection rules. All 19 Markdown files accounted for. Six additional plans, reviews and handoffs selected, three superseded instruction copies omitted in archive-options.json. The game profile uses the US cartridge identification in [gameplay](gameplay.md). No archive, cleanup or publication performed. Handoff disk check showed 20 GiB available and 7 MiB of analysis scratch.
