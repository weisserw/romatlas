# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · disassembly · pass-001 · incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

[Verified rebuild](pass-001-verification.json) from [map](../maps/pass-001.json) b0c95f3d7ef755c84013d1938257c2cd503c02285a1d289b64579481db255e77. [Baseline](baseline-verification.json) verified once. Internal validation, state save, export, checkpoint validation, generation and byte comparison passed. [Source](../generated/pass-001/game.asm). 1127/1127 annotations have evidence. Editorial review pending. 5225 distinct traced opcode starts cover 11001 code bytes including operands, with natural and assisted scenarios combined. No incoming redirect leads. [Toolkit report](toolkit-issues.md) · no toolkit issues found.

### Route key and observations

[Scenarios](scenarios.json) list route segments from clean emulator.start or named end-state snapshots. Recreate snapshots by replay. Each comma-delimited step specifies decimal frames plus complete port 1 input (absent buttons released). Star indicates tracing enabled during those frames only. Use max_operations 90000000 and timeout_ms 120000 per call. Dollar edits are hex internal RAM via emulator.memory.write, space ram, consecutive hex bytes. All patch boundaries use PRG [12,13,14,15], with bank changes during play documented by context. Restore snapshots before alternate branches, clear trace aggregates, reassert input on every step. Named records in r1 are PNG end frames, .ram internal snapshots and JSON [trace.summary, rows] with [space,file offset,CPU PC,effective slots,hits]. Each window uses capacity 0, drops detail intentionally and has zero aggregate drops. An initial separate startup timing probe with tracing enabled requested 150 frames at 10s / 10M ticks, timed out near frame 11 and was discarded via emulator.start. A $42=01 test at rodney was immediately restored without stepping, no evidence. All recorded steps finished. See [gameplay](gameplay.md).

Navigation and assisted events cover all five distinct systems, practice replay, a bonus screen and the competition terminal transition. $8D12 in page 2 initializes the selected event from hub mode 4 phase 2, then $8D68 checks the delay and switches to $18 = 5 + $2D. Thus the park edit preserves initialization and shortens waiting. $3F marks completion in mode 9. $904B scores under $4A, $4C enables sequencing, $4F bypasses longer audio delays, $03CE supplies roster count. Synthetic blank score display and return to hub establish the tested mechanics only. No supported separate boss or credits milestone. Further park traversal would repeat these systems and no residual points to unvisited levels. See scenario IDs for exact results and unique gains.

### Static evidence

Page numbers here denote MMC1 16 KiB pairs, physical file start 16 + page * 16384. Pages 0..6 at $8000 map slots [2p,2p+1,14,15]. Fixed $C000 uses [null,null,14,15] when low pair is irrelevant to identity. Context records preserve every observed slot combination. Repeated high-window bootstrap copies are static equivalent routines under switch-high mapping only. INC $FFFF returns high bank to page 7 before the live JMP. Duplicate JMPs are structural copies, no independent fetch claim.

[Vector check](r1/check.py) using analysis.pointers and analysis.discover_context on $FFEA/$E43B/$E48E gave 17 static candidates and 9 references without diagnostics. $E3BE is the validated post-reset jump. [Traversal](r1/walk.py) with [entry contracts](r1/objects.py) used toolkit analysis.decode, contextual fetch aggregates, direct branches and calls, and separate handling of $E704 which pops the return address to read inline word pairs. No unhandled banked transfers in that walk. $E09E unconditional Z branch after loop excludes palette bytes. Fixed wrappers load an immediate MMC1 pair via $E0AF or save/restore via $E192/$E1A5. $E33F samples page 3 then restores page 4 before $9C01, supported by page 4 callers and $14..17 contact masks. $EC09/$EC39 follow $E2C2 selecting 4. $EEF0 onward uses mode 9 page 5. $E56C ends at $E582 page list. Inline dispatch bounds use adjoining handlers, including reordered first targets and the two display bytes at page 1 $84D8.

Object engine $E1B3 selects $21 from page 6 $81F6 mode rows. $F015 iterates 16 slots using nonzero even $0440,X class offsets and $0470,X substates. Its $F040,Y directory leads to bank-specific word lists on pages 2,4,5. Parallel state handlers use matching slot arrays, restore X via $4B, return or tail into shared updates. $9C82 masked contact combinations use sixteen word pairs before signed velocity tuples. $9D8E has five consistent words ending at handler $9D98, without claiming all masked values valid. $8615 and $8AA8 audio secondary tables feed $D2 jumps and resume stream decoding. Additional static sibling routines include paired sign clamps $9CB2/$9CC0, velocity helper $E989, counter service $B097 and bank wrappers. [Predecessor ledger](r1/predecessors.tsv) records one origin per opcode, with file offsets in hex and separate CPU aliases. Reachability limited to trace rows.

[Region planning](r1/plan.py) and [annotation](r1/save.py) inspected reference operands, boundary bytes, repeats, directories, and adjacent contracts. Static generic data covers visible non-instruction records where exact schema uncertain. Large examples include page 0 audio stream patterns, page 1 packed displays, page 3 course runs, page 6 sprite components and fixed DMC streams indexed via $85AA. CHR is 16 physical 8 KiB pattern slices. Uniform tails meet repeated build tags and vectors. map.annotate used batches against empty initial store and combined only accepted regions under fresh sequential IDs via map.load and full validation. Scripts describe this one-time pass and require the original empty state for annotation. Do not rerun against current work.

### Residual handoff

Half-open file ranges in hex. $00240..00241 page 0 $8230 is a second RTS before $8231 audio request logic. $16251..16254 page 5 $A241 resembles JMP $A9A9 between tail JMP $96A4 and object table $A244. $1EF63..1EF66 fixed $EF53 resembles INC $3C / RTS after $EF46 reset, before phase $EF56. $1EFC5..1EFC6 fixed $EFB5 is RTS after tail jump to $9B2E. No ordinary control edges into these intervals from the walk. Redirect should compare object deletion tails and alternate phase exits, test stack/branch or table references and compare adjacent one-byte returns. Standalone plausible instructions and absent fetches insufficient. No claim of dead code or exhaustion.
|8 KiB bank|Code|Data incl. CHR|Classified|Unknown|Fetched code span|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|P0|3355|4836|8191|1|2128|
|P1|6|8186|8192|0|0|
|P2|1444|6748|8192|0|1203|
|P3|6|8186|8192|0|0|
|P4|4274|3918|8192|0|1826|
|P5|6|8186|8192|0|0|
|P6|536|7656|8192|0|15|
|P7|6|8186|8192|0|0|
|P8|4175|4017|8192|0|830|
|P9|3240|4952|8192|0|490|
|P10|4604|3588|8192|0|1242|
|P11|4682|3507|8189|3|557|
|P12|468|7724|8192|0|462|
|P13|6|8186|8192|0|0|
|P14|0|8192|8192|0|0|
|P15|3653|4535|8188|4|2248|
|C0|0|8192|8192|0|0|
|C1|0|8192|8192|0|0|
|C2|0|8192|8192|0|0|
|C3|0|8192|8192|0|0|
|C4|0|8192|8192|0|0|
|C5|0|8192|8192|0|0|
|C6|0|8192|8192|0|0|
|C7|0|8192|8192|0|0|
|C8|0|8192|8192|0|0|
|C9|0|8192|8192|0|0|
|C10|0|8192|8192|0|0|
|C11|0|8192|8192|0|0|
|C12|0|8192|8192|0|0|
|C13|0|8192|8192|0|0|
|C14|0|8192|8192|0|0|
|C15|0|8192|8192|0|0|
|Total|30461|231691|262152|8|11001|

## Round 2 · disassembly · pass-002 · incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Handoff and evidence](r2/handoff.md) · [checks](r2/checks.txt) · [map](../maps/pass-002.json) e1f2921e · [verified byte-identical](pass-002-verification.json). Restored pass-001, validated and saved state, exported current. 1129/1129 annotations supported. snow-slot-tail $16251 and snow-phase-tail $1EF63 verified Static 0.95, three bytes each. Distinct slot cleanup and phase increment contracts, no entry claim. pulse-return $00240 and round-return $1EFC5 still blocked as isolated possible RTS bytes. No ready leads. Reused all five events, terminal scoring and supplementary panel paths from [scenarios](scenarios.json). Fetched span below is round 1 full aggregate baseline (5225 starts), excluding redirect extracts. No new play. [Toolkit report](toolkit-issues.md) NES-001 unchanged. Commentary pending.

|8 KiB bank|Code|Data incl. CHR|Classified|Unknown|R1 fetched span|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|P0|3355|4836|8191|1|2128|
|P1|6|8186|8192|0|0|
|P2|1444|6748|8192|0|1203|
|P3|6|8186|8192|0|0|
|P4|4274|3918|8192|0|1826|
|P5|6|8186|8192|0|0|
|P6|536|7656|8192|0|15|
|P7|6|8186|8192|0|0|
|P8|4175|4017|8192|0|830|
|P9|3240|4952|8192|0|490|
|P10|4604|3588|8192|0|1242|
|P11|4685|3507|8192|0|557|
|P12|468|7724|8192|0|462|
|P13|6|8186|8192|0|0|
|P14|0|8192|8192|0|0|
|P15|3656|4535|8191|1|2248|
|C0|0|8192|8192|0|0|
|C1|0|8192|8192|0|0|
|C2|0|8192|8192|0|0|
|C3|0|8192|8192|0|0|
|C4|0|8192|8192|0|0|
|C5|0|8192|8192|0|0|
|C6|0|8192|8192|0|0|
|C7|0|8192|8192|0|0|
|C8|0|8192|8192|0|0|
|C9|0|8192|8192|0|0|
|C10|0|8192|8192|0|0|
|C11|0|8192|8192|0|0|
|C12|0|8192|8192|0|0|
|C13|0|8192|8192|0|0|
|C14|0|8192|8192|0|0|
|C15|0|8192|8192|0|0|
|Total|30467|231691|262158|2|11001|

## Round 3 · disassembly · pass-003 · complete under user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

262,158 evidence-backed bytes (30,467 code and 231,691 other) plus 2 user-authorized Manual Data bytes. The new total includes the two exceptions to structural proof. Their meaning and code versus data status remain unknown. The first-round fetched span stays at 11,001 bytes.

[Preflight and validation](r3/checks.txt) via [one-time procedure](r3/verify.py) confirmed identical pass-002 e1f2921e, live state and current map, with physical unknown complement exactly `[[576,1],[126917,1]]` in decimal offset/length pairs. Two bytes met the user’s ten-byte ceiling. The user authorized generic Data only for those exact gaps. Both annotations used map.annotate with Manual provenance, confidence 0, no label and no execution view. No previous region changed.

* pulse-return ID 1130, file [$00240,$00241), P0, CPU $8230 [0,1,14,15]. RestorePulse exits at $822F, ServiceFade starts at $8231. Both word matches occur inside repeated music records.
* round-return ID 1131, file [$1EFC5,$1EFC6), P15, CPU $EFB5 [10,11,14,15]. The jump to DrawSnowPanel already handles the outer return. The next phase starts at $EFB6.

The [terminal review](redirect/r2-returns/review.md) favored RTS by placement but established neither a separate exit nor a data use. Both $60 bytes could be literals or spacers. The [lead history](leads.json) remains accurate for structural proof. No new reachability claim. Reused [scenarios](scenarios.json) through all events and competition finish with artificial progression recorded separately.

The configured binary validated the saved state and exported map on reload. [Checkpoint](../maps/pass-003.json) 8cf26a30 and [source](../generated/pass-003/game.asm) passed [byte comparison](pass-003-verification.json) against the unchanged input. [Bank counts](r3/banks.md) were [recomputed](r3/banks.py) and checked against round 2. [NES-001](toolkit-issues.md) remains nonblocking. No new toolkit issues. Disk free 20 GiB and scratch 616 KiB before and after. Editorial review of pass-003 is separate.

[Disassembly handoff](r3/handoff.md)

|8 KiB bank|Code|Other evidence-backed|Manual Data|Classified|Unknown|R1 fetched span|
|---|---:|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|0|
|P0|3355|4836|1|8192|0|2128|
|P1|6|8186|0|8192|0|0|
|P2|1444|6748|0|8192|0|1203|
|P3|6|8186|0|8192|0|0|
|P4|4274|3918|0|8192|0|1826|
|P5|6|8186|0|8192|0|0|
|P6|536|7656|0|8192|0|15|
|P7|6|8186|0|8192|0|0|
|P8|4175|4017|0|8192|0|830|
|P9|3240|4952|0|8192|0|490|
|P10|4604|3588|0|8192|0|1242|
|P11|4685|3507|0|8192|0|557|
|P12|468|7724|0|8192|0|462|
|P13|6|8186|0|8192|0|0|
|P14|0|8192|0|8192|0|0|
|P15|3656|4535|1|8192|0|2248|
|C0|0|8192|0|8192|0|0|
|C1|0|8192|0|8192|0|0|
|C2|0|8192|0|8192|0|0|
|C3|0|8192|0|8192|0|0|
|C4|0|8192|0|8192|0|0|
|C5|0|8192|0|8192|0|0|
|C6|0|8192|0|8192|0|0|
|C7|0|8192|0|8192|0|0|
|C8|0|8192|0|8192|0|0|
|C9|0|8192|0|8192|0|0|
|C10|0|8192|0|8192|0|0|
|C11|0|8192|0|8192|0|0|
|C12|0|8192|0|8192|0|0|
|C13|0|8192|0|8192|0|0|
|C14|0|8192|0|8192|0|0|
|C15|0|8192|0|8192|0|0|
|Total|30467|231691|2|262160|0|11001|
