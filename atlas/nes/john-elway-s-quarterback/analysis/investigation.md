# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Terminal assessment

[Redirect 2](redirect/r2/handoff.md) and [coordinator review](progress.md) close this investigation with one ambiguous byte at file $726F. The [editorial audit](../commentary/editorial-audit.md) supersedes previous pending commentary notes. The [lead register](leads.json) preserves the conditions for reopening S01.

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

[Round 3 closure](redirect/r3/handoff.md) retained S01 as structurally unresolved. The [final review](../commentary/editorial-audit.md) and [verification](../commentary/verification.json) passed against pass-003. No pending classification ranges remain under the user exception.
