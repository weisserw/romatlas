# Investigation ledger

At initialization — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001

No incoming IDs in [leads](leads.json). Initial state was empty. [Verified baseline](baseline-verification.json) precedes this pass. [Checkpoint verification](pass-001-verification.json) confirms the exact rebuild of [map](../maps/pass-001.json). The [internal map](state.json) and [export](../maps/current.json) passed validation. No editorial claim.

### Structural checks

Coordinates w:PC below denote 32 KiB selection w, effective slots [4w,4w+1,4w+2,4w+3]. Physical offset = $10 + w*$8000 + PC - $8000. Each window has NMI $FF89, reset $FF80, IRQ $FF80 except w0 IRQ $CDF5 (RTI). Reset writes zero through $FFC2,X, w0:$FF86 jumps to $879D. NMI saves its window literal, selects w0 for $8010, then restores it before pulling registers and RTI. Replicated stub sections have the same instruction contract where physical execution is unconfirmed. Only instruction contexts in [saved samples](pass1/) mark Observed. [Static discovery](pass1/discovery.json) returned 476 candidates with one unresolved indirect at file $32. The map builder checked candidate lengths and all final instruction widths with analysis.decode.

[Graph construction](pass1/scan.py) followed official 6502 branches, calls and returns within each selection. Mapper stores stop traversal. Mirroring-only $10 or zero stores in w0 and replicated stubs have explicit continuation roots. 113 immediate X/Y service calls or tail transfers use $FFA7 to write X at $FFC2,X, select the Y-indexed service word at $8000/$8001 in the new window, JSR through $FFBF, then restore w0. [Dispatch expansion](pass1/grow.py) uses paired low and high loads into JMP pointers. [Additional entries](pass1/extra.py) include interleaved words in w1/w3/w6 through the shared indirect call and w2 sound commands at $A080. [Boundary review](pass1/finalscan.py) includes the last entries of one-based arrays where the load base overlaps the last operand of a preceding JMP. Matched consumer, table spacing and coherent handler bodies together support code. This does not assert every selector is produced.

Other static entries include parallel coordinate-clamp paths w0:$C0DA/$C1C3 ending in indexed coordinate updates and transfers to $B31D, direction-specific deltas at $DF91/$DFC8/$DFD7/$DFE6, repeated shift steps leading into $8777/$877A, and w5 state transitions that set $07F0,X and tail-call $D528 or return. Window 5 $C5A3 sets consecutive sprite attributes, dispatches via $C5C3/$C5C7, and all four handlers store consecutive tiles in $0201/$0205/$0209/$020D indexed by $03C7. Window 2 $A2B5 builds the $03B7 pointer to the ADC-adjusted DAC routine from $A2C6, with writes to $4011 and delay loop. No unofficial opcodes, interior targets or unresolved direct transfers in the accepted graph. Reachability of detached routines remains open.

[Gap inventory](pass1/gaps.py), [pattern screen](pass1/audit.py) and [map builder](pass1/map1.py) document checks of direct operands, repeated layouts, surrounding instruction exits, and bounded possible opcode runs. Long sequences resembling instructions in the graphics banks reduce to repeating tile patterns (e.g. w3:$DF2E, w4:$D6C4 and w7:$D592). Course data is supported by base pairs $8B7E/$DB7E and $9142/$E142 written to $0448/$0446 in w3/w6 and related offset headers. Window 7 uses four unpacking planes and doubled $03CB to select streams. w5 squares combine exactly for 256 inputs. Generic Data indicates bounded non-code, with internal object splits and semantics unresolved. No claim that every asset reference is known. [Mapper script](pass1/map1.py) is a historical first-pass builder for an empty store, not a resumption script. Do not rerun over later edits.

### Runtime scope and leads

[Routes, patches and evidence](scenarios.json) include unedited initial race and pause, plus separate edited drag and truck challenges and final race with ranking, title return and a second-track model shop branch. [Guide notes](gameplay.md) supplied hypotheses. Only RAM was changed, never registers or backing ROM. All patches started from clean session snapshots or explicit derivatives. Window 0 $8A79 reads $0750 through $8962, sets $FC and derives $0443. $88F5 advances to a ceiling of $28. $B6F0 waits for $044B=1. $F06E normally copies $057A,X to $076D,X. In w2 the search at $E7E8 requires one-based rank values. Forcing only completion or using 0..3 stalled, corrected to 1..4. Trace detail capacity zero intentionally discards events. Samples use aggregate contextual hits and inspected summaries had zero aggregate drops. Combined 7,195 accepted instruction starts. The two initial startup trace wall timeouts leave imprecise button timing only in obsBoot.json. Deterministic frame routes were separately run. The shop, later track and both challenges offered no direct evidence for the residual isolated bytes. No ready incoming leads, rejections or pending ID verification.

**Open for redirect.** A scan for exact duplications of ten or more known instruction bytes in data found one 26-byte overlap at w2:$82FF–8318 identical to w1/w3:$82FF and w6:$873D. This starts within the split address array at $82EE/$8378 used by $803C/$8041. The corresponding high bytes are zero and the sequence ends in a partial absolute load. Determine whether the compound layout proves overwritten or stale table storage as generic data, or a coherent alternate code contract. Compare both sides against w1/w3 and the matching high-byte holes. Nineteen remaining one-byte $60 gaps abut terminal branches, data or duplicate returns. A lone opcode does not establish a routine. Inspect branch-skip idioms, repeated templates, implicit selectors and precise consumer extents (notably the 22-byte copy at $8B99 before $FD26). No tested progression state discriminates these hypotheses. The full source is available for commentary before this review.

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

## Round 2 disassembly handoff — pass-002 incomplete

[R1-transfer-gap](leads.json) verified. [Annotation](pass2/annotate.py) adds region 1283, 26 bytes Static Data in physical bank 8 at $1030F..10328 (w2:$82FF..8318). Paired frame planes, independent shape IDs and a truncated alternate load support generic data. All 1,282 earlier region records preserved exactly. All 1,283 have evidence. [Checks](pass2/verify.py) include comparison of all 7,195 saved instruction starts against pass-001 gaps. None intersected. Observed remains 15,723 bytes of 55,549 code bytes. [Scenarios](scenarios.json) reused ordinary driving and pause, edited challenges, shop, late race and terminal league ranking through title return. No further identified credits or boss route, new execution or state edits. Remaining 19 isolated $60 bytes lack a distinguishing structural contract. See [investigation](investigation.md) and [review](redirect/r1-contracts/review.md). Refresh commentary at the transfer plane and audit the current source before the next redirect review.

Internal validation, [save](state.json), [export](../maps/current.json), stock validation and [byte-identical rebuild](pass-002-verification.json) passed. [Frozen map](../maps/pass-002.json) SHA-256 aa395cfb3c802cb454945e71c0dc58406f3061c889ce3fb2c9640236be3a05ff. [Generated source](../generated/pass-002/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Independent test](pass2/verify.py) reads the frozen pass-001 map, immutable ROM and saved fetch samples. In w5 [20,21,22,23], $C947/$C94A select 24 two-byte poses per class for all heading results. Slopes supply the remaining four IDs per class. The three 17-ID runs start at $00/$2B/$56. Recovery and event add $81..89. In w2 [8,9,10,11], $803C/$8041 index $82EE/$8378 with that shape. All 60 IDs correspond exactly to the ROM addresses among 138 entries. Five header choices select matching 128..64 byte descending copy tails, independently checked instruction by instruction. The 56 distinct payload starts span records from $8402 through $9D39. Only $56 at $8C53 overlaps the next ($8CB4) by 32 bytes, so disjoint record packing is unsupported. The first two 26-ID holes match null w5 composite pointers ($B527/$B60E). High cells are zero in all three holes. The first low hole alone interrupts the classified regions 558/559. Matching code in w1/w3/w6 includes preceding LDX #$F0 and completes LDA $04D3. Here it would instead take two populated pointer lows and read $9534 before INC $67,X. No corresponding computation or entry contract survives. This supports non-code at $1030F..10328 without assigning valid pointers, historical origin or actual selection.

[Residual review](redirect/r1-contracts/review.md) and [ledger](redirect/r1-contracts/ledger.txt) still apply. Checked the apparent $C99F target from w0:$DFFD. Index $90 combines unrelated bytes far beyond the four driver entries at $E00B/$E00F. Driver contact dispatch compares FrameCount & 3 to DriverSlot and uses the driver X, with the four valid results $E022/$E018/$E013/$E00A. No justified $90 call. The mirrored sprite skips and bend corrections jump around the spare byte, leaving both an extra RTS and a separator plausible. The recovery limit still excludes $C837 even after verifying the shape IDs. A distinct entry or storage contract could resolve these. Forcing PC or out-of-domain indexing cannot. No new actionable test or unclassified downstream structures identified.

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

[Round 2 redirect](redirect/r2-driver/review.md) checked the $049AF match against driver and handler contracts, event correction and unchanged R1 barriers. [Pass-002 complement](redirect/r2-driver/ledger.txt) remains 19 isolated bytes. No new supported classification or actionable recipe.
