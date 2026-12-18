# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 • Gun.Smoke USA • incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The rounded percentage hides two gaps. The 16-byte header plus the following banks contain 19,399 code and 111,687 non-code bytes. All 649 annotations have structural evidence. Retained trace samples cover 3,025 distinct instruction starts spanning 6,006 bytes, including artificial states. No prior leads in leads.json. [Scenarios](scenarios.json) records inputs, gains, patches and captures. Natural title, stage 1 action and menu, then all five later areas, final boss task, stage clear, narrative and terminal branch by RAM edits. Abbreviated initialization left stale graphics in boss and ending captures. Full route, later boss phases and correctly rendered credits unverified.
| PRG 8 KiB | Code | Data incl. image/text | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 1477 | 6715 | 8192 | 0 | 99 |
| 2 | 0 | 8192 | 8192 | 0 | 0 |
| 3 | 1860 | 6332 | 8192 | 0 | 264 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 535 | 7657 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 561 | 7630 | 8191 | 1 | 0 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 604 | 7588 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 444 | 7747 | 8191 | 1 | 90 |
| 12 | 2399 | 5793 | 8192 | 0 | 1830 |
| 13 | 2838 | 5354 | 8192 | 0 | 207 |
| 14 | 2952 | 5240 | 8192 | 0 | 1551 |
| 15 | 5729 | 2463 | 8192 | 0 | 1965 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically. map.validate succeeded, state.json saved and ../maps/current.json exported. Frozen map ../maps/pass-001.json SHA-256 0369dd771e3383238b9ad46c414ec3fc3a8cb0b6cc21461ca1b4901344e13a9d, source ../generated/pass-001/game.asm. No editorial review yet. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next review the two isolated $60 bytes at file $0E140 (page 3 CPU $A130, slots [6,7,14,15]) and $1612F (page 5 CPU $A11F, [10,11,14,15]). Both follow sleep and unconditional loop-back, immediately before a called helper. No direct branch or local word pointer to either. Compare task epilogues across pages and possible stack transfers. They could be redundant RTS epilogues or non-code separators. Their placement alone and absence of execution did not resolve this pass. [Investigation](investigation.md) gives the structural audit and unresolved selector caveat. Preserve all prior work.

### Structural audit

* Page i means a 16 KiB UxROM selector. File base $10+i*$4000, CPU $8000..BFFF, effective slots [2i,2i+1,14,15]. Fixed $C000..FFFF uses physical 14/15 independently of the low windows. The map deliberately leaves these lower slots unspecified for fixed code. In trace files, each start maps to the list of page numbers recorded with it.
* Initial static discovery via analysis.discover_context with reset $E651 and NMI/IRQ $E4C6, initial [0,1,14,15], max_instructions 1000, use_observed false, returned 192 candidates and no diagnostics. Reset waits on PPU then installs $E6AD and enters scheduler $C000. $E4C6 saves registers and services display. The conservative scheduler, page and inline-data boundaries require explicit flow review. [graph1.py](graph1.py) with [scan1.py](scan1.py) walks accepted fetches and audited entries. [map1.py](map1.py) holds the exact classification recipe for this original empty store. Do not reapply it to a populated map.
* Graph review checked all page crossings, conflicting instruction starts, unofficial encodings and fallthrough into constants. $C134 adjusts the stacked return by two for $C266/$C2CA/$C30C/$F788. Page 6 $8562 instead pops the return into $D4/5 and dispatches on doubled X. Its $85D1 and $87CF word runs end at their first handlers, whose stream reads and common continuations support the table interpretation. $F24F selects page 6, indexes $B000/B001 by doubled type minus $40, pushes $F278 and jumps through $F3. The 64 words lead to consistent indexed actor handlers terminating or joining common code, ending against $B080. $BAD4 follows a nonzero immediate and $E2E8 follows the signed loop exit, so their false fallthrough edges were excluded. $C0A0 exits to the scheduler.
* $C361 records the selected page in $40, $C363 uses identity bus bytes at $FFD9. $C040 temporarily selects audio page 6, calls $8003/$8000, then restores $40. Title/demo calls select page 1 and $E8A4 returns on page 0 before the poster or reward. $F64F selects 0 for $B800/$BD4E. $E8DB prepares patterns then selects page 1 before $B7C0. $FAE6 gates on $49 and registers $A000 as task 1 on the stage page. Each of the six tasks sets its own stack, then installs a second matched $90-stack task via $C06F. These contracts support unobserved stages and secondary entries. $E26F branches on $41=5 and $BA for a further phase, not tested separately.
* Page 1 $B0E3..B14F is statically recognizable stage selection logic from its display command $B226, mod-3 and mod-6 counters, $4E/$41 writes, tile queue, yield and $B0B2 exit. The $B143 BEQ targets $B12B inside the preceding store operand. Do not follow that alternate decode or infer a working cheat. The normal path jumps over this fragment. No observed start there.
* Inspected every intervening span against direct references, nearby code and layouts. Pages 0..5 repeat five-byte terrain records, rows, event triples from $8C00, pattern bitplanes and stage graphics. $FA30 reads a triple, $FAD8 advances three. The $E8C5 and $E918 selectors and $C266 loop bound stage image transfers. Page 6 audio sequences and page 7 sprite formats use repeated pairs, streams and related arrays. Large gaps were also scanned for runs of official instructions with multiple accesses/control transfers. Apparent runs in tile planes or recurring pitch bytes did not form coherent control flow. The stage selector above was separated as code. Section labels describe principal content, not complete schemas. Smaller data blocks use local indexed loads, command prefixes, repetition and neighbors as recorded in the map. $E4AB is a five-byte lookup via $E498 despite the initial $60. No equivalent indexed reader found for the two gaps.
* All pass-001 traces use aggregate roots, zero detail capacity and zero aggregate drops. Detail discards by design. play1.snapshot is a clean local same-build export. stage5.json means zero-based page 5. full1..5.png show the corrected second routes. The short artificial traces accompany the first routes. The menu is natural from the saved play snapshot. The exploratory unretained startup timeout and normal bounded runs are distinguished in scenarios.json. No unsupported structural lead was inherited or rejected.

## Pass 002 • structural classification complete, editorial review pending

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

651 evidence-bearing regions, 19,400 code and 111,688 non-code including the 16-byte header. [Independent check](check2.py) and [output](check2.txt) use frozen pass-001 boundaries and the original ROM. [Application](apply2.py) applies only to the old state. Verified C1 (one code-to-data correction), R1-Final and R1-Fourth (one Static RTS each). [Lead history](leads.json) and [redirect evidence](redirect/r1-boundaries/review.md). None of these three bytes has a saved fetch. Neither return is a fallthrough from the task or a proven entry.

|8 KiB PRG bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|1477|6715|8192|0|
|2|0|8192|8192|0|
|3|1860|6332|8192|0|
|4|0|8192|8192|0|
|5|535|7657|8192|0|
|6|0|8192|8192|0|
|7|562|7630|8192|0|
|8|0|8192|8192|0|
|9|603|7589|8192|0|
|10|0|8192|8192|0|
|11|445|7747|8192|0|
|12|2399|5793|8192|0|
|13|2838|5354|8192|0|
|14|2952|5240|8192|0|
|15|5729|2463|8192|0|

[Scenarios](scenarios.json) reused without new patches. The union of 29 retained trace samples covers 3,319 starts and 6,611 instruction bytes, including artificial states. All starts match classified instructions. Natural opening, action and equipment menu plus artificial later stages, final second phase, reward, both scenes, scrolling and hold cover the relevant milestones. [Playback](redirect/r1-boundaries/phase-route.txt) skips dialogue and rows and leaves stale text. More play would not discriminate the unreferenced return positions. No continuous victory or working stage selector established.

map.validate succeeded, analysis.unknown returned zero. Saved state.json, exported ../maps/current.json and verified [pass-002](pass-002-verification.json) byte-identical. [Frozen map](../maps/pass-002.json), state and export SHA-256 f1b8d5cc63c4f36e60451b8ee1183424ad84799876a04f340495f16676206a8b. [Generated assembly](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next refresh full commentary against pass-002 and perform editorial verification. Prior commentary remains unchanged.

* **C1** Moved file $121F7, page 4 $A1E7 [8,9,14,15], from code 123 into data 124. LDY #$80 then STY guarantees BNE $A1A4. The unshifted RandomA & 3 at $A022 feeds LDA $A1E7,Y and STA $05EE. The four columns match the final arena and end at the separate 16-way $A1EB read. No interrupt-stack entry in the reviewed indirect routes.

* **R1-Final** Added Static RTS 651 at file $1612F, page 5 $A11F [10,11,14,15]. Compare 30 bytes at page 1 $A0E7, 2 $A157 and 4 $A101. Only BMI displacement +26 changes from E5 to 03. This variant continues to $A13D and can return at $A18F. JSRs at $A040/$A0EA enter at +1 as in the other gait helpers. A separator would duplicate the return in an otherwise preserved instruction sequence. Observed 142 stays separate.

* **R1-Fourth** Added Static RTS 650 at file $0E140, page 3 $A130 [6,7,14,15], lower confidence. Locate the first yield/backward jump and nearest following local JSR destination called from each principal task. Remove independently indexed entry columns on pages 0 and 1. This predicts exactly one position on each page before inspecting the byte. Four receive return branches, including from the attacks on pages 0 and 4. The fourth action is related independently of placement. Its 46 bytes at $A1A1 match fifth $A1B0 except six operand bytes, down to the max-axis reduction, capped path class and split pointer stores. The $A127 call supplies a return to $A12A. Current exits use $A17B/$A1DB or tail jump $C796. An isolated data constant or alignment pad is less consistent with the family, unaligned helper, and separately read entry arrays at $A1DC/$A1E0. No indexed reader covers the slot.

The previous negative reference tests ruled out direct callers in the reviewed graph. Reopening rests on predicting exit positions across independently selected task loops and comparing the actual subroutines. The alternate page 1 $B12B decode remains as detailed in the redirect review. It rejoins at $B131 without normal counter updates and supplies no new separate range.
