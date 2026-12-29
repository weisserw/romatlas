# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 • disassembly underway
Empty initialized map, no leads. Inspect and baseline passed byte-identical, SHA-256 as in workspace.json, baseline map ad3d858f1fd8a579cc2427ccd4f4bcb1bfbdd8e6776c190e7a87977e84d34abf. Silver Surfer. Local d1/ includes compressed contextual execution windows and selected frames. Natural route in frames 34+480 idle, Start 8 idle 72, Start 12 idle 85, Right 6 idle 4 A+Start 8 idle 60 → chosen at 769. Artificial continuation from chosen with RAM $613=17 $668=17 $669=5 decimal, Start 20 idle 96, A+B+Right 6 Up 6 B 5 then $6D3=128 idle 96 reaches congratulations. Static graph pending. No classification from baseline alone.

## Round 1 disassembly handoff • incomplete

ROM classification: 100.00% (393220 / 393232 bytes classified; 12 bytes unknown).

Input initialized empty state and verified baseline. Output [pass-001 map](../maps/pass-001.json), [verification](pass-001-verification.json), [generated](../generated/pass-001/game.asm). Internal validate and checkpoint validation passed, byte-identical SHA-256 e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008. Map e85bae1486416b2380ca3c90d0c2572078928e4d793d20b4eb7369c84e528432. Internal state and current map saved. 979 structural annotations with evidence, 24940 code, 368280 data including header/text/image. 9841 code bytes annotated Observed. Sampled 4459 physical ROM instruction starts pre-checkpoint, 4076 natural. Additional smart bomb confirmation brought union to 4521 starts, 4262 natural. All starts in Code. No aggregate drops or budget stops. Additional sample did not change checkpoint.

No leads consumed or produced, [ledger](leads.json). [Routes](scenarios.json) and [structure](d1/structure.md) cover normal title/password, player mode, Firelord, Reptyl, artificial final section, boss and device ending. Most major section systems sampled. Long waits, remaining portrait variants and later credits deferred since no discriminator for residual title/IRQ fragments. [Investigation](investigation.md) gives exact unknowns $1D0CA and $1FE9A..$1FEA4 and deferred questions. Next phase round 1 commentary, entire classified source pending, preserve alternate BIT entries in [overlap record](d1/overlaps.json). No toolkit issues found in [report](toolkit-issues.md). Free space 21 GiB, scratch 12 KiB. Checkpoint complete, editorial work pending.

|Physical unit|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3656|4536|8192|0|
|PRG 1|2483|5709|8192|0|
|PRG 2|5134|3058|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|6299|1892|8191|1|
|PRG 15|7368|813|8181|11|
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
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|
|Total|24940|368280|393220|12|

## Round 1 • commentary underway
Input pass-001, 979 classified regions. No leads consumed. Full source pending.

Round 1 commentary complete, unchanged pass-001. [Handoff](../commentary/progress.md) covers all 981 entries, 1338 unit records. [Verification](../commentary/verification.json) byte-identical, source 4a39aace…, refreshed reading 513d322c…. No formal leads consumed or produced. [Text control table candidate and two residuals](../commentary/uncertainties.md) go to round 1 redirect now. Editorial audit deferred to acceptance.

Round 1 redirect underway. Unchanged pass-001, no prior leads. [Plan](redirect/r1-control/plan.md) compares tail conventions, IRQ suffix alignment and text dispatch claims.

## Round 1 redirect handoff • ready for round 2 disassembly

Pass-001 in and out unchanged, e85bae14…, prior byte-identical commentary verification retained. [Evidence and rejection review](redirect/r1-control/review.md), [leads](leads.json), [scenarios](scenarios.json). No leads consumed. R1-TEXT proposes 14 code bytes corrected to data via exhaustive carry and handler checks. R1-RASTER proposes 11 new generic data bytes via exact misaligned tandem copy and IRQ/NMI stack analysis. R1-TITLE blocked, isolated RTS still lacks independent structure. Accepted 0, 12 unknown unchanged, exact complement in review. Artificial THE END and credits verified by frames and contextual execution, optional exit interrupted. Further inputs have no identified discriminator. No classification edits. Free 21 GiB, scratch 12 KiB.

## Round 2 disassembly underway

Resumed pass-001 e85bae14… with R1-TEXT and R1-RASTER. Checking split dispatch and IRQ suffix against immutable bytes, source, and saved references. Reuse R1-TITLE rejection and progression evidence.

## Round 2 disassembly • pass-002 incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

Resumed pass-001 e85bae14… through map.load. [Review and rejection evidence](redirect/r1-control/review.md), [reference results](redirect/r1-control/check.txt), [independent checks and edits](d2/apply.py), [ledger](leads.json). All intervals half-open with header, effective PRG [null,null,14,15] in MMC3 mode 0. Two Static edits via map.annotate, no changes to other records.

- R1-TEXT verified. PRG 14 [$1C6A2,$1C6B0) at $C692. Removed exact Code #589 and placed Data #980 TextControlVectors. BCC and BCS both loop with INC preserving carry, eliminating the discovery fallthrough. Excluding FF and values below F8 leaves carry set and SBC yields 0–6. The low/high indexed loads seven apart reconstruct C6A6/B7/C4/C1/B4/E7 and C701. From round 1 source lines 9701–9841 the handlers advance Y by 0/1/1/2/1/2/0 via direct reads or nested column/row setters. FE shares the tile-run RTS. Parsing from 52 inline pointers in low pair 0/1 or fixed PRG agrees on every width-derived endpoint and token list. FA and FE selection remains unconfirmed. No conflict in saved transfers or fetches. Fourteen corrected, zero gained. Handlers and supported streams already mapped.
- R1-RASTER verified. PRG 15 [$1FE9A,$1FEA5) at $FE8A. New generic Data #981, eleven gained. Checked both flanks of the exact repeat from $FE7F, first operand of STX $2005, across the $FE89 RTI barrier to irregular $FE95. Horizontal JMP $FE84 and vertical fallthrough consume the saved A/X/Y frame together. Disabled IRQ returns at $FD81. NMI calls its service with a separate return word before restoring registers. Compared all eleven starts in reference results. $FE8C and $FE8F could restore registers but those sequences follow directly from copying the misaligned block. Neither has a distinct stack producer or transfer. Partial pops require different frames, interior JSRs lack matching contracts. This supports residual data without asserting build history, purpose or nonuse. Reopen with independent entry or frame evidence.
- R1-TITLE remains blocked. Only gap PRG 14 [$1D0CA,$1D0CB) at $D0BA. Reused the prior comparison of ten JMP/RTS pairs and installed services. JMP $FD1F bypasses the RTS, title palette starts at $D0BB, and a redundant return or unrelated literal both fit. Neither a one-byte opcode nor an arbitrary return stack proves the role. Only revisit with independent callback or layout evidence. No unchanged retries or new leads.

[Count check](d2/count.py) confirmed all 980 regions carry evidence and all 4718 sampled ROM starts fall in Code, 4262 natural. [Scenarios](scenarios.json) already cover title, password, Firelord, Reptyl, artificial final section, boss, ending and credits. No new runtime claim. Further inputs or forcing a return have no identified way to distinguish the isolated byte. Internal validation passed. Saved state and current export match [pass-002](../maps/pass-002.json), SHA-256 6df54353ea5b1d3a812759da8530e1c47a702e5a3a01e6cfebfe1e1c910563bc. Checkpoint validation, [generation](../generated/pass-002/game.asm) and [verification](pass-002-verification.json) passed byte-identical SHA-256 e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008. [Report](toolkit-issues.md) lists no toolkit issues found. Scratch 12 KiB, 21 GiB free.

Next phase round 2 commentary on full current source. Round 1 commentary remains unchanged. Refresh both data entries, preserve alternate BIT starts, carry noise-stream finding from redirect and retain title uncertainty. Editorial acceptance pending.

|Physical unit|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3656|4536|8192|0|
|PRG 1|2483|5709|8192|0|
|PRG 2|5134|3058|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|6285|1906|8191|1|
|PRG 15|7368|824|8192|0|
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
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|
|Total|24926|368305|393231|1|

## Round 2 commentary handoff and redirect start

[Current commentary](c2/handoff.md) on unchanged pass-002 carries R1-TEXT and R1-RASTER corrections and leaves R1-TITLE open. No new leads. Prior tree preserved in round-1/commentary. All 981 entries and 1378 units reviewed. [Verification](../commentary/verification.json) byte-identical for 921e5a3a… with reading copy c847f0ca…. Frozen state and map equal current. Final editorial audit reserved. Round 2 redirect resumes at this checkpoint.

Round 2 redirect • [r2-title plan](redirect/r2-title/plan.md) tests indexed access and source versus RAM palette extents for R1-TITLE on pass-002. Initial scratch 12 KiB, free 21 GiB.

## Round 2 redirect • incomplete, pending coordinator review

Pass-002 unchanged 6df54353…, commentary verification retained byte-identical. [Review](redirect/r2-title/review.md), [results](redirect/r2-title/results.txt), [lead history](leads.json). Reassessed R1-TITLE. Masked demo selector, independent RAM extras and two analogous unprefixed screen layouts undercut indexed and length-field alternatives. No independent return or data structure at PRG 14 $D0BA [$1D0CA,$1D0CB). Code 24,926, data 368,305, one unknown. No ready leads, zero proposed or accepted. Progression reused through credits. No toolkit issues found. Free 21 GiB, scratch 12 KiB.

## Coordinator rejection review • pass-002

I reproduced [the indexed scan and palette comparisons](redirect/r2-title/audit.py) against pass-002 with identical [results](redirect/r2-title/results.txt). I checked the [round 2 review](redirect/r2-title/review.md) against [round 1 transfer evidence](redirect/r1-control/check.txt) and the assembly in [game.asm](../commentary/source/game.asm). The only possible absolute indexed read requires X=$AC at DemoSections. ChooseDemo masks X's input to 0–7. This eliminates that route only. FadeInWithService caches Y=$1F down to zero from $D0BB. Its later $22 loop reads RAM. The error path also starts at $D0BB. DrawTitle reads the separate 64-byte attribute map. The preceding $60 equals the total length, but both analogous ordered layouts immediately follow JMP operands, and the consumers use separate fixed bounds. Neither a shared length field nor a ROM palette prefix is established.

SplitTitlePatterns loops back on both status tests and tail-jumps to WriteFirstPattern, which returns to the original caller or restarts on contention. The fade vector and explicit empty service point elsewhere. All ten other JMP/RTS pairs have local branches to the return. This comparison weakens an analogous return contract without ruling out a redundant RTS. No independent format or repeated block supports generic data here as it did for R1-RASTER. A stray literal and a redundant instruction remain materially ambiguous even without requiring observed execution. Forcing a stack frame would not distinguish them. The one-byte claim cannot be narrowed.

I accept exhaustion for R1-TITLE at file [0x1D0CA,0x1D0CB), CPU $D0BA in fixed PRG 14, effective [*,*,14,15]. Resume only on independent stack/entry or layout evidence. R1-TEXT and R1-RASTER verified, no ready leads. The [scenario evidence](scenarios.json) exists through artificial credits, with no post-credit exit claim. No further gameplay discriminator identified. Both configured store and map validations returned ok. Proceed to final editorial acceptance with ROM classification incomplete.

## Terminal handoff • round 2 • classification incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 byte unknown).

[Pass-002](../maps/pass-002.json) remains final at SHA-256 6df54353ea5b1d3a812759da8530e1c47a702e5a3a01e6cfebfe1e1c910563bc. [Per-bank counts](d2/counts.md) total 24,926 code and 368,305 data. Sole unknown at physical 118986 in PRG 14, CPU $D0BA. See coordinator review above, [rejection evidence](redirect/r2-title/review.md) and [leads](leads.json). No remaining actionable lead. Reopen if the documented evidence changes. Sampled execution is separate, with 4,718 ROM starts including 4,262 from natural inputs. Late boss and credits routes were artificial.

[Final commentary](../commentary/progress.md), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [audit](../commentary/audit.json), [verification](../commentary/verification.json) and [checkpoint rebuild](pass-002-verification.json) passed. Confirmed contiguous reviewed inventory including the unknown note, 981 regions and 1,379 units. Source 1fb38993237bece61d9939c8a6cd84a7371fed7e7c7ff5cb8302703a876dcdcb. Reading copy matched current source expansion. Input hash unchanged. Frozen state and map match pass-002. No toolkit issues found in [report](toolkit-issues.md). Scratch 12 KiB and 21 GiB free.

[Document selection](../archive-options.json) accounts for all Markdown under the toolkit selection contract, preserving 11 additional records and excluding only three duplicate round 1 instruction files identical to current instructions. Game profile validated. No archive, cleanup or publication performed.

## Round 3 disassembly • pass-003 complete under the one-byte exception

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json), state and export matched before the edit. Their sole uncovered interval was exactly the user-authorized batch exception [[118986,1]], physical [118986,118987) or [0x1D0CA,0x1D0CB) including header. PRG 14, CPU $D0BA in effective [*,*,14,15]. [API procedure](d3/apply.py) restored state and added only unlabeled generic Data #982 via map.annotate with Manual provenance and unknown meaning. The toolkit advanced next_id to 983. All prior records are unchanged.

[R1-TITLE review](redirect/r2-title/review.md) still leaves $60 ambiguous between a redundant RTS and a literal. JMP bypasses it, the palette begins at $D0BB, and neither an independent entry nor a layout establishes its role. The user waived structural proof for this byte alone. The [lead](leads.json) remains unresolved on evidence, with no remaining mapping gap. R1-TEXT and R1-RASTER remain verified. No new investigation or gameplay. [Counts](d3/counts.md) show 24,926 code and 368,306 data including the exception. [Recount](d3/count.py) confirms prior 4,718 sampled ROM starts in Code, 4,262 natural.

Internal validation and checkpoint validation passed. State, current export and [pass-003](../maps/pass-003.json) match SHA-256 947d4b8b6baf83fb657c1c809bb45edcd59752a0a21f3ae2d24dcd1b5dd69ba5. [Rebuild](pass-003-verification.json) byte-identical to unchanged input e29f1cb84391e799275059f3620cafe4ed40768e0eedfbaca08936ce9dce3008. [Report](toolkit-issues.md) lists no toolkit issues found. Next phase should refresh commentary against [pass-003 source](../generated/pass-003/game.asm), preserving this uncertainty.

|Physical unit|Code|Data incl. image/text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3656|4536|8192|0|
|PRG 1|2483|5709|8192|0|
|PRG 2|5134|3058|8192|0|
|PRG 3|0|8192|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|6285|1907|8192|0|
|PRG 15|7368|824|8192|0|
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
|CHR 16|0|8192|8192|0|
|CHR 17|0|8192|8192|0|
|CHR 18|0|8192|8192|0|
|CHR 19|0|8192|8192|0|
|CHR 20|0|8192|8192|0|
|CHR 21|0|8192|8192|0|
|CHR 22|0|8192|8192|0|
|CHR 23|0|8192|8192|0|
|CHR 24|0|8192|8192|0|
|CHR 25|0|8192|8192|0|
|CHR 26|0|8192|8192|0|
|CHR 27|0|8192|8192|0|
|CHR 28|0|8192|8192|0|
|CHR 29|0|8192|8192|0|
|CHR 30|0|8192|8192|0|
|CHR 31|0|8192|8192|0|
|Total|24926|368306|393232|0|

## Round 3 commentary handoff

[Commentary](c3/handoff.md) on pass-003 in and out. Prior [round 2 review](round-2/commentary/progress.md) preserved. Only the two comment lines over IsolatedTitleByte changed in the assembly. [Verification](../commentary/verification.json) passed byte-identically and the reading copy was refreshed. No unresolved readability gaps, no leads consumed or produced. R1-TITLE remains ambiguous. Proceed to redirect closure under the exception.

## Round 3 redirect closure

[Review](redirect/r3-closure/review.md) on pass-003 in and out. Exact unknown complement `[]` under the one-byte Manual Data exception. R1-TITLE remains structurally ambiguous. Zero proposals, no ready leads and no new experiments. Coordinator editorial acceptance pending.

## Terminal handoff • round 3 • pass-003

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Evidence supports 24,926 code and 368,305 data bytes. The remaining byte is the explicitly user-authorized Manual Data exception [[118986,1]], physical [118986,118987), PRG 14 CPU $D0BA. The $60 could be a literal or a redundant RTS. Structural proof remains unresolved for that byte. [Closure](redirect/r3-closure/review.md) confirms no ready leads in the [ledger](leads.json). No additional execution claims.

[Checkpoint](../maps/pass-003.json), [current map](../maps/current.json), saved state and frozen commentary inputs match. Both validators passed. [Checkpoint verification](pass-003-verification.json), [commentary verification](../commentary/verification.json) and [strict audit](../commentary/audit.json) all passed byte-identically. [Reviewed source](../commentary/source/game.asm) SHA-256 1eff38beb25d4111e28b9f4571c676f56d8a8064dc0c41a05943a06d36c15068. [Reading copy](../commentary/reading-after.asm) matches source expansion. All 981 regions and 1,379 units cover the image continuously. No pending editorial work. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) preserve the game profile and fallback. All 32 Markdown files accounted for, including 17 additional final documents and six omitted duplicate instruction files verified identical to current instructions. Editorial status complete. Scratch 12 KiB and 21 GiB free. No archive, publication or cleanup performed.
