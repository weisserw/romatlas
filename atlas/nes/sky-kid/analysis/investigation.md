# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Evidence and redirect questions

Static discovery from both vectors (10000 budget, then 15000 with observed context) supplemented with bounded recursive analysis.decode closure using the constant PRG mapping. All 9487 instruction starts rechecked against stored region boundaries with zero conflicts and all observed roots included. State annotations describe structure, including when sampled fetches informed entry selection. No claim all paths execute. Key contracts:

- F3BE dispatches eight RAM task words, F8FB replaces a task from $86/87 via saved stack slot, F97B clears scene state then F9AD/F9BC installs from $4D. F419, F9C7, F8EB, F9FB, FAAF/FAB1, A811, A878, A888, AB76/86, B51E, B59C, B644 have matching 16-byte task records. A7BD and B62B are countdown handlers replacing themselves. ED93 schedules ending.
- State selectors load low/high from adjacent indexed bases into $4B/C before indirect jump. Inline word lists end at matching handler bodies with repeated ($86),Y state accesses and shared exits. ADD4 stops before ADE2 PPU address pairs, not at ADFA. C014 has masked 16-state index through FED2. Sound dispatch FD17 uses $FD/E. CB95 draws counted parts, CBF0 loads constant 6 so CBF2 cannot fall into CBF4 coordinate data. 88C9 directory targets sprite records starting 89B5. All 13 distinct embedded drawing handlers resolve, including CD3F which mirrors tile fields and joins common drawing logic.
- 8000–A73A data separated by indexed consumer bases, directory targets and repeated records. A936/BAF0 and A93D/BAC7 families use the two 26-word mission directories at 8128 and 8529 (analysis.pointers and direct reads). 836D and 875E index subordinate record pools. 8BA9 consumed by ABE8. BB34–BC31 select display records. FC58 and FE35/3A address sound constants and streams. Generic gaps checked against memory references, gap patterns and neighboring handlers. F716 and FF4E point to counted PPU runs. FFD0–FFEF complement to staff names. CHR 4 KiB windows 0–14 have 204–228 distinct 16-byte tiles each, window 15 all FF, 16–31 all zero. Uniform backing role says nothing about use.
- BFFE–C004 duplicates FED7–FEDD exactly and rejoins C005 at the same point as FEDE. F65C–F662 duplicates FEE4–FEEA and feeds F663. Classified as static code fragments independent of original entry provenance.

Open questions for redirect after commentary, CPU addresses in hex:

1. BFE9–BFEE INC $8003 then JMP F212 and BFFC–BFFD word BFE9 line up like reset code and vector in a low 16 KiB mirror. Test MMC1 mapping before/after the RMW (backing 8003 has high bit set), and distinguish alias execution from physical structural stubs. No direct call found. BFFE onward matches displaced dispatch.
2. F44F–F457 follows new NMI JMP. Contains MMC1 write and loop tail branching to F44B inside JSR operand. Need test old loop alignment versus residual data. FFC8–FFCF follows license terminator, resembles truncated $2006 setup ending RTS. Compare idioms and replacement footprints. FFF4–FFF9 is six irregular bytes between FF fill and vectors. Check fixed metadata or checksum conventions, possible code fragments and extent. No indexed base or direct execution resolving these fragments yet. These require additional structural research beyond direct control flow.

### Round 1 commentary handoff

All current-source review complete on pass-001. See [commentary limitations](../commentary/uncertainties.md) for the five open ranges and the register mismatch in the post-license comparison. Static reading only. No superseding classification or execution claim.

## r1-fragments · redirect on pass-001 and ec683540
[Combined disposition and rejection review](redirect/r1-fragments/review.md) and [audit](redirect/r1-fragments/audit.txt). All five physical intervals have static proposals. [Scenarios](scenarios.json) extend coverage through the next campaign. No execution in residuals. No acceptance in this phase.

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
