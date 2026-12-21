# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input initialized workspace, no checkpoint or incoming leads. Worker disassembly1 starts inspect and baseline.

## Pass 001 · incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

The percentage rounds up. Fixed CNROM PRG context [0,1,2,3], CPU address minus $7FF0 gives file offset. All 456 regions have structural evidence. Totals are 16,628 code and 48,923 non-code including header. Editorial work pending.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|4513|3679|8192|0|
|PRG 1|4707|3485|8192|0|
|PRG 2|3759|4433|8192|0|
|PRG 3|3649|4542|8191|1|
|CHR 0,1,2,3 each|0|8192|8192|0|

[Scenarios](scenarios.json) and [gameplay](gameplay.md) detail controller and artificial routes. Accepted physical instruction samples cover 3,269 natural starts (7,138 bytes), 3,388 combined (7,391 bytes). Sparse tracing only. The initial 150-frame all-event trial hit its 10 s timeout around frame 30 and was excluded, as was a standalone neutral 120-frame title check. Kept aggregate snapshots in traces. No incoming leads.

[Graph audit](r1audit.py) and [annotation recipe](r1map.py) document the initial empty-map pass, not resume scripts. Discovery from $FF87 SEI and $8087 PPU/DMA prologue found 357 candidates and unresolved indirect jumps at file $00B6 and $276F. Followed bounded decoder successors from vectors, sampled starts and explicit dispatch sets. $8077 installs frame vectors from $8069 into $34 for $80A6. Further selectors include $072A via $B1B3, $0738 via $B730, object $03C0,X via $BAEC and sound command offsets via $D99B. Indexed word loads into scratch pointers followed by indirect jumps, matching handler input state and coherent returns or tail transfers support these paths. No overlapping instruction bytes or suspicious unofficial sequences. Static paths do not establish natural selection. Two detached helpers at $91D6 and $EDFD mirror adjacent contracts as recorded in map evidence.

Reviewed gap boundaries, indexed references, nearby consumers, repeated encodings and candidate transfers into known routines. Title and team streams from $966F and $993D parse to exact successive ends $A952/$AB5C. Audio and sprite groups include repeated duration or component sequences. Generic spans need no exact internal subdivision. Uniform FF tails separately checked. CHR boundaries from iNES and mapper, with planar tile patterns. See [map](../maps/pass-001.json) for physical evidence.

Only file $726F (CPU $F25F) unresolved. $F25C jumps to $F1EC after the forward sprite loop. $F260 starts the reverse path selected at $F203. The intervening $60 has no observed entry, direct predecessor or little-endian address reference. Standalone RTS versus residual byte remains ambiguous. Redirect should compare analogous sprite loop epilogues and independently check alternate branch or stack entry contracts. Further football repetition has low prospect of resolving this.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte identical to workspace SHA-256. Internal validation, map.save, map.export and checkpoint succeeded. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary in progress

Input pass-001, verified. No lead IDs produced by disassembly. Open structural question at $726F for redirect.

Round 1 [commentary handoff](../commentary/progress.md) at pass-001. Verified source hash and byte identity report, 457 reviewed inventory records and 700 units, updated reading copy. No lead IDs changed. [Questions](../commentary/uncertainties.md) include title phase three and isolated return.

## Round 1 · redirect in progress

Input pass-001 and its reviewed source. Check title dispatch and related missed handler risk, sprite boundary and other productive continuations.

[Round 1 redirect handoff](redirect/r1/handoff.md) at unchanged pass-001. Reviewed dispatch destinations, adjacent data tails and sprite exits. T03 and T04 ready for independent verification, S01 unresolved.

## Round 2 · disassembly in progress

Input pass-001 with T03 and T04, preserve reviewed commentary until commentary migration. S01 has a prior rejection review.

## Pass 002 · incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounded up. 16,660 code and 48,891 data including header. All 463 regions carry evidence. CNROM PRG [0,1,2,3] fixed, CPU minus $7FF0 gives physical file offset. Ends exclusive.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|4545|3647|8192|0|
|PRG 1|4707|3485|8192|0|
|PRG 2|3759|4433|8192|0|
|PRG 3|3649|4542|8191|1|
|CHR 0..3 each|0|8192|8192|0|

* T03 verified. [Title run](r2title.py) and [accepted starts](../traces/r2title.json) confirm natural state 3 and all 15 instructions at $989B..98B7 including timer cutoff, masked load, both returns. File $18A3..18CB splits into four actor words, 28 observed code bytes and four colors. $98D8 transition and further timer increment at $9909 explain state 3 timing. Supersedes old sequence description. No retry needed.
* T04 verified structurally. File $1868..1882 splits 16/6/4. Even mask and paired loads give eight coordinate pairs. Saved positive phase before increment excludes 7 and addresses $9868..986D inclusive. $986E sets $37 to four before $9872 in the same manner as $9782 sets $64 before calling it. $992C tail transfer to $FCE2 uses this cursor for indexed OAM writes. Independent table end, setup and consumer support code over further offsets. High confidence Static. No observed alternate entry or need to force one.
* S01 blocked, sole hole file $726F..7270. Reviewed [earlier comparison](redirect/r1/handoff.md#S01), [branch results](redirect/r1/full-results) and decoded both fixed loops. Capacity returns separately and $F25C transfers to cleanup. $F203 selects reverse directly at $F260. Other JMP/RTS adjacencies have independent branch targets. That excludes a parallel branch contract here, but the single $60 could still be a detached return or residual byte. Unlike T04 no setup or downstream effect distinguishes these roles. No independent data pattern. Reopen only with new entry or placement evidence.

[Scenarios](scenarios.json) retain match, scoring, later quarters and end return. Neutral title trace adds 66 natural starts, 65 new overall, zero aggregate drops. Cumulative sampled execution covers 3,335 natural starts (7,276 bytes), 3,453 including artificial routes (7,527 bytes). Earlier routes already reached the terminal transition. Repeating field play offers no specific way to resolve S01.

[Map edits](r2map.py) from pass-001 validated and saved internally and exported. [Pass-002 map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [verification](pass-002-verification.json) byte identical SHA-256 740857631e97010c4d4816164f8333b859dce7b99f3874c46d37196b0b44c44e. Commentary still at pass-001. Migrate title and updated provenance splits including audio before next review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary in progress

Input [pass-002](r2handoff.md), T03 and T04 accepted. Migrate prior work with changed title and audio boundaries.

[Round 2 commentary](../commentary/progress.md) verified byte identical to pass-002 with frozen map/state match, 464 reviewed inventory entries and 705 unit records. Prior commentary preserved under round-1. No new leads.

## Round 2 · redirect in progress

Input pass-002, T03 and T04 verified. Reassess S01 in light of changed evidence and check for other useful continuations.

[Round 2 redirect](redirect/r2/handoff.md) at unchanged pass-002. S01 assessed against new title paths and placement comparisons. No new leads. Coordinator reproduced [results](redirect/r2/results), checked the physical sequence 4C EC F1 60 A9 FF and both renderer tails, the [earlier decoder and branch comparison](redirect/r1/full-results) and the aligned examples. The two other aligned returns follow ordinary stores. The fixed loops have their own capacity exits and transfer to returning clear routines. None of the 13 branches-to-return comparisons supplies an independent exit here. This rules out their direct-entry pattern only. T04 had an independent array end plus consumed cursor setup, while this single byte has neither a distinguishing role nor non-code pattern. Accept terminal incomplete after rejection review. No productive follow-up on these premises.

## Round 2 · final editorial acceptance in progress

Frozen pass-002. S01 remains unknown, T03 and T04 accepted.

## Terminal handoff · pass-002 · classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounding hides S01 at physical $726F, CPU $F25F in fixed PRG bank 3. [Leads](leads.json) T03 and T04 verified. No ready leads remain after [rejection review](redirect/r2/handoff.md). Reopen S01 with independent entry or placement evidence. Historical redirect source line references use the preserved round-1 and round-2 commentary snapshots respectively. Current [gap explanation](../commentary/source/game.asm#L11261) retains the raw byte.

[Checkpoint](pass-002-verification.json), [current map](../maps/current.json) and internal store validated. The [editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed with 464 entries and 747 records spanning 556 distinct units. [Source](../commentary/source/game.asm) rebuilt byte-identically. [Reading copy](../commentary/reading-after.asm) refreshed. See [uncertainties](../commentary/uncertainties.md) for remaining interpretation limits. Sampled execution totals remain as in [pass 002](r2handoff.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Document selection](../archive-options.json) retains handoffs, plans and historical commentary findings. Only duplicate instruction templates from the two prior snapshots are marked for omission. No archive, publication or cleanup performed. 23 GiB free, no workspace scratch directory.

## Round 3 · disassembly in progress

Resuming pass-002 solely for the user-authorized S01 exception. Coordinator checked internal and exported physical coverage independently. Both complements are exactly [[29295,1]]. No new lead or gameplay investigation.

## Pass 003 · complete under the one-byte user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Checked](r3map.py) pass-002, internal state and current export against the physical ROM. The only gap was [[29295,1]] in offset/length form, file [$726F,$7270), CPU $F25F in fixed CNROM PRG 3 with slots [0,1,2,3]. The user explicitly authorized generic Data of unknown meaning for this byte only. Region 464 records Manual provenance and zero structural confidence. [S01](redirect/r2/handoff.md) remains ambiguous. The forward jump at $F25C skips $60 and reverse selection enters $F260. Neither independent entry nor a fill convention distinguishes a detached RTS from a residual byte. No new evidence, gameplay or research. Preserve this distinction in commentary.

All 463 evidence-backed regions remain unchanged (65,551 bytes). The single manual fallback brings totals to 16,660 code and 48,892 data including header, text and images. All 464 regions have rationale. [Sampled execution](r2handoff.md) remains 3,335 natural starts covering 7,276 bytes, 3,453 starts covering 7,527 bytes including artificial routes.

|Bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|4545|3647|8192|0|
|PRG 1|4707|3485|8192|0|
|PRG 2|3759|4433|8192|0|
|PRG 3|3649|4543|8192|0|
|CHR 0..3 each|0|8192|8192|0|

Validated and saved internal state, exported [current map](../maps/current.json) and froze [pass-003](../maps/pass-003.json). [Generated assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json) with ROM SHA-256 740857631e97010c4d4816164f8333b859dce7b99f3874c46d37196b0b44c44e. Commentary remains at pass-002 pending migration. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · commentary in progress

Input [pass-003](r3handoff.md). S01 is Manual Data by user exception. No new leads. Reconcile the pass-002 review and retain prior work.

[Commentary handoff](../commentary/progress.md) at pass-003 verified byte-identical with a refreshed reading copy. All 464 entries and 747 records cover the full source. Only the S01 note and label changed. No new leads.

## Round 3 · redirect closure in progress

Pass-003, S01 only. Retain the existing rejection review under the user exception. No new investigation authorized.

[Redirect closure](redirect/r3/handoff.md) retained S01 in the [lead history](leads.json). Its structural interpretation remains blocked, with no ready proposals. The coordinator checked the earlier branch and placement results and the adjacent renderer exits. The jump skips this byte and the following routine has its own entry. Neither those facts nor the comparison sites distinguish a detached return from a residual byte. The prior rejection stands.

## Round 3 · final editorial acceptance in progress

Frozen pass-003. Check review continuity, S01 boundaries, naming, source references, strict audit and fidelity.

## Terminal handoff · pass-003 · complete under the one-byte exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Pass-003](r3handoff.md) retains 65,551 evidence-backed bytes. The user authorized a structural proof exception for decimal [[29295,1]] alone. S01 is generic Manual Data of unknown meaning, with zero structural confidence. Neither its interpretation nor its reachability has been established. The [lead history](leads.json) records no new proposals. Execution coverage is unchanged.

The configured binary validated the [store](state.json) and [current map](../maps/current.json). The [checkpoint](pass-003-verification.json) and [commented assembly](../commentary/source/game.asm) both rebuilt byte-identically to input SHA-256 740857631e97010c4d4816164f8333b859dce7b99f3874c46d37196b0b44c44e. The [strict audit](../commentary/audit.json) passed for 464 regions and 747 unit records. The [reading copy](../commentary/reading-after.asm) is current. See [editorial conclusions](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve the exception, NES profile and 14 additional final documents. The nine omissions are duplicate instruction templates from historical commentary snapshots. All 33 Markdown files are accounted for. No archive execution, publication or cleanup. Disk free 23 GiB, no workspace scratch directory.
