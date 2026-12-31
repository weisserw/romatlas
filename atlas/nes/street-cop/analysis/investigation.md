# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.


### D1 structural checkpoint pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Internal](state.json), [export](../maps/current.json), [verified map](../maps/pass-001.json), [report](pass-001-verification.json), [source](../generated/pass-001/game.asm). Internal validation and stock map validation OK. Generated assembly rebuilt byte-identical. SHA256 of map 486215ac82e7eefe7bf1076d5919edb568d62ea1d671296c4166720c27d27a23. Input and rebuilt ROM SHA256 48ef2f7e9aff594ac51467251381fd8a6c6aa182c06a56f6d0556fd79865575e. No incoming leads, none attempted. Structural classification complete for this pass, subject to independent review. Commentary and editorial gates remain.

|8 KiB physical bank|Code|Other classified|Observed within code|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|2000|6192|1084|0|
|PRG 1|8|8184|0|0|
|PRG 2|27|8165|6|0|
|PRG 3|2733|5459|468|0|
|PRG 4|9|8183|0|0|
|PRG 5|134|8058|0|0|
|PRG 6|9|8183|0|0|
|PRG 7|266|7926|0|0|
|PRG 8|9|8183|0|0|
|PRG 9|189|8003|0|0|
|PRG 10|9|8183|0|0|
|PRG 11|272|7920|0|0|
|PRG 12|0|8192|0|0|
|PRG 13|1617|6575|241|0|
|PRG 14|7749|443|902|0|
|PRG 15|6939|1253|3054|0|
|CHR 0|0|8192|0|0|
|CHR 1|0|8192|0|0|
|CHR 2|0|8192|0|0|
|CHR 3|0|8192|0|0|
|CHR 4|0|8192|0|0|
|CHR 5|0|8192|0|0|
|CHR 6|0|8192|0|0|
|CHR 7|0|8192|0|0|
|CHR 8|0|8192|0|0|
|CHR 9|0|8192|0|0|
|CHR 10|0|8192|0|0|
|CHR 11|0|8192|0|0|
|CHR 12|0|8192|0|0|
|CHR 13|0|8192|0|0|
|CHR 14|0|8192|0|0|
|CHR 15|0|8192|0|0|
|Total|21970|240190|5755|0|

710 of 710 regions have structural evidence. 77 initial labels. 2754 distinct physical instruction starts, 5755 bytes fetched including operands in selected windows. Remaining 16215 code bytes Static. Other classified includes iNES header, PRG constants and padding, and CHR. No gaps. [Scenarios](scenarios.json) contain exact routes, edits, captured frame links and incremental coverage. [Gameplay](gameplay.md) records version and controls. [Toolkit report](toolkit-issues.md) NES-001 missing Power Pad support, no bugs or blockers. See [investigation](investigation.md) for structural review and uncertainty.

#### D1 decision record

- Sole initialization and baseline verified as logged in progress. No prior rejections or incoming leads. [scan.py](d1/scan.py) uses PRG-relative internal coordinates and adds 16 for physical offsets. In this review "page" means a 16 KiB PRG pair, not an 8 KiB bank. [build.py](d1/build.py) contains range boundaries, data exceptions and explicit views. [apply.py](d1/apply.py) checks candidate lengths against analysis.decode before annotation. These are historical scripts for the empty starting map. Do not rerun them over later work.
- The last page holds $FFD3 reset, JMP $F752 and $F942 NMI. $F75C sets control $0E through five stores. $E6CE serializes PRG into $FFFF. $E696 selects page 6 and $E6C8 reads the high nibble of scene descriptors. Every mapper write group runs in the fixed upper slots. Low slots are unresolved for static fixed code when the calling page is unknown. Do not continue fixed calls into the low window without a separate contract. Bounded [discovery](d1/discovery.log) stops on stores and diagnoses indirect jumps. An exploratory $E0F3 root with [0,1,14,15] incorrectly followed $ABAB into song data. The title path requires [12,13,14,15], supported by its descriptor and observed switch. Rechecked that context with 180 instruction cap. No stray candidates there. Static walk extended same-page flow, with each cross-window service seeded independently.
- $C000 JMP slots lead to coherent service bodies. $F7E1 loop tests twelve slots. $F7F2 scheduler selectors, $F839 split pointers, $F84B JMP ($0300), $C1AB workspace starts and $F852 initializer combine to support all task targets. Index 2 selectors use high nibble 1 on stage descriptors, placing common actor handlers in page 1. Stage-specific calls $D679/$D896/$D89C enter low stubs in pages 0–5. $C082/$C08C use selector 0 and the aligned page 0 $9800 audio JMP block. $999C masks five bits and pushes a word for RTS. All 32 one-less words target coherent state operations and rejoin stream parsing or return, including duplicated commands. $D658/$D87F use actor index and $DD6E/$DB6A use stage index with adjacent six-word tables. Pointers corroborated with matching RAM fields, branches and returns. No reachability assumption for untraced cases.
- Reviewed independent routines listed in build.py extra by control targets, operand use, stack and nearby shared exits. Page 3 $ACA5 stages the same lane test as $DD33, page 5 $BF0A compares actor positions and toggles $41. Page 6 $AF68 supported by $D542 and ending selector. $F247's loop calls task disable, consumes its result and branches to the same JSR, ending exactly at RTS before multiply. Y is clobbered by $F883 so no claim about useful iteration count. The 4-byte write template at $F84E is data copied to $01C6. Calls in the audio driver and traces at $01C6 are RAM execution, excluded from ROM coverage.
- Static review of gaps checked absolute references, neighbors, long runs of legal opcodes, opcode-rich spots and repeated tile, pointer, mask and stream patterns in all pages. Apparent clusters such as page 3 $A180 and page 6 $88C0 resolve into attribute patterns and repeated address pairs. $F0DB, $F343, $F84D and $F9A4 are biased indexed bases whose minimum indices move access past code. $D304 follows nonzero indexed loads and skips $D306. $B1C1 on page 1 is an isolated permutation of four high-bit pairs between unconditional jump and handler, no known consumer. Coarse blocks preserve unknown formatting, without inferring a complete table from a few reads. CHR is the declared pattern backing, with aligned repeats, blank tiles and 260–488 distinct 16-byte cells per 8 KiB block. No semantic claim about individual tile use.
- Page-end review distinguishes template code from padding. Across all eight pages the $FFD3 sequence has the same SEI, INC $FFDF, JMP $FFD0 and $80 operand source. In high-slot views, reset of MMC1 selects the last page before the JMP. Template copies are structural code, without claiming the copied JMP executes after the switch. Six earlier pages have $FFDE RTI exactly under paired reset and IRQ vector words plus the alternate $FFD3 word. This is an interrupt-return template, not evidence for working reset from those views. The actual fixed page has a ten-byte footer with both big-endian sums verified by build.py ($F1EB PRG excluding itself, $A5CE CHR). The IRQ alias $FFF0 enters checksum data and supplies no independent code contract.
- Zero detail capacity intentionally dropped all instruction details. No aggregate drops. Only contextual source roots from bounded trace windows were accepted, never pending successors. A 180-frame all-traced pilot exceeded 30 seconds and was discarded. [Scenarios](scenarios.json) records shorter windows, transition patches, timeout recovery and new bytes. Frame 3789 can be recovered by 1717 neutral frames from ending with the recorded cycle total. The parade reaches the final lineup and the Start path restores the title. No claims about natural mat progression. The only remaining work is independent classification review and the full source commentary and editorial gates.

### R1 structural challenge

[Independent review](redirect/r1/review.md) and [static results](redirect/r1/results.txt). No lead added. The sound tail at $BC28 is a truncated duplicate, which weakens the apparent need to move the FF boundary. All 30 distinct stage layouts fit the four directory extents. The isolated RTI templates, suspect loops and dispatcher targets retain static support. No map changes or runtime replay.
