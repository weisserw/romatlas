# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 counts from internal regions

|Physical group | Code | Data incl. images/text | Unknown |
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|2251|5941|0|
|PRG 5|6559|1633|0|
|PRG 6|0|8192|0|
|PRG 7|0|8192|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|5966|2224|2|
|PRG 15|3714|4476|2|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|Total|18490|243666|4|

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

3411 distinct sampled opcode offsets, 7061 instruction bytes with Observed provenance, including operands. 681 annotations carry evidence. No execution claim for Static bytes.

## Pass 001 investigation and replay

No incoming lead IDs. First disassembly, nonterminal handoff. [Checkpoint verification](pass-001-verification.json) passed. [Ledger of routes and incremental opcode gains](scenarios.json) follows [play.py](d1/play.py) and [play.json](d1/play.json) in order from power-on. Each decimal number advances that many frames with exactly the comma-separated P1 buttons, otherwise released. Prefix t enables sampled trace. Each step budget is 100000000 ticks and 60000 ms. # saves named frame and RAM, + saves a session snapshot, ! exports it, - restores it and clears trace. * records aggregates then clears. Detail capacity zero intentionally discards detail, no aggregate drops or budget stops on saved route. A preliminary two-frame probe and 30-frame default timeout were discarded. A paging probe showed next_offset stops at total, so read only while below total. All branches restart from [clean frame 1160](d1/entry.snap), next input explicit. @ writes hexadecimal bytes to internal RAM. % disables trace, steps one operation to an instruction boundary and sets PC in hex with stack $FF, retaining other registers. The main loop is top level after reset TXS. $E56B reloads $C3 and initializes work counters before its indirect JSR, $E5A4 begins post-job adjustment and advances day, $7A=1 single player, $7C=30 forces day 31 check. Branches preserve banks 4/5/14/15 at entry. These bypass presentation or work and show artificial execution only. Frames quiz.png and slap.png were named before inspection and actually show slap and trivia respectively. Extended pie revisit gained zero, other game modes unlikely to resolve residuals. [Research](gameplay.md).

[Static reconstruction](d1/scan.py) and [annotation script](d1/build.py) retain physical endpoints, helper contracts and bank-specific evidence. For provenance these scripts describe the initially empty map and the live saved captures. Do not reapply over a populated map. $FFFA vectors on fixed 14/15 yielded 71 static-only discovery candidates with max_instructions 1200, no diagnostic or exhaustion. Extended via bounded finite worklist on unique PCs, lengths from toolkit decoder, audited direct transfers, controller tables and traced contexts. The reset path writes MMC1 control $1E then bank 2 via $E331. Normal code uses CPU $9654–BFFF on physical 4/5 and $C000–FFFF on 14/15. Fixed-only static views leave low slots unspecified, including around mapper writes. Temporary PRG switches for screens, text, actors and voice run in fixed code and restore bank 2 before resuming lower code. Typical fixed restores at $C646, $E82D, $E3B4, $E96B. Observed views retain the recorded tuples. No overlapping instructions, unofficial opcodes or opcode/script collisions. $B3A3 pulls return address, consumes inline VRAM destination and terminated bytes, pushes adjusted return. $D40E BNE always taken after ORA #$40, excludes $D410 script. $BE4B ending dispatch points to delay and scene handlers ending in shared $BDED, $C05F or related flow. $D9C0 controller index below 16 gives direction handlers sharing $DA62. $E585 job cases independently supported by the common $E7C2 job introduction and role-specific loops, financial operations or board interaction. Isolated helper contracts documented per region, natural use unresolved.

Animation engine loads split pointers from $ABFD/$AC59. $A9D2 masks motion bit, frame duration follows low IDs, IDs $68 through $7F select 24 triples at $AEF9. Argument bytes copied to $E0+, $76/$77 indirect callback via $B16D and $B17B. Conditional script jumps, loop continuation and callback state contracts separate 2120 script bytes from CPU instructions. Common coordinate fields, velocity and actor-index use and RTS/condition flow support callback identity. Static bytes are inferred. [Annotation evidence](../maps/pass-001.json) includes tables and generic data after checking consumers, repeated runs and adjacent boundaries. $E347 sample descriptors give 25 sequential distinct starts, then two aliases. Stored lengths one short of next spacing, so no assertion on use of intervening bytes. $C5EF screens decode from actual source addresses, not assumed consecutive stream starts. $1EC94 physically contains D2 D9 in a big-endian _car5 descriptor targeting $D2D9, not a pointer to $D9D2.

### Redirect questions

Physical half-open gaps [1D9E1,1D9E3), [1F889,1F88A), [20009,2000A) only. At CPU $D9D1 00 0C lies after JMP ($1F), before CLC/RTS. Indexed dispatch table begins at $D9D5, no observed read of disputed pair established. Test whether they represent a mask pair or a discarded instruction sequence using input handling comparisons. $F879 is a second RTS after $F878 before $F87A. No direct little-endian reference identified. Check computed dispatch/return stubs, adjacent audio entry contracts and data reads before inferring code. $FFF9 is a single zero after final sound init RTS before fixed vectors. Assess structural data/alignment inference versus BRK, including vector and IRQ behavior. Literal address matches in screen and sample data don't establish control. No direct evidence for these bytes from sampled play. No unsupported dead-code, reachability or fill claims. These are open questions, not rejections.

## Round 1 redirect from pass-001

[Audit and rejection review](redirect/r01-fixed/review.md) and [exact complement](redirect/r01-fixed/results.txt). Four bytes unknown, no map change. R1-ring and R1-vector propose three generic data bytes on independent structural evidence. R1-sound blocked at $F879 because the comparable paired returns all have specific branch contracts missing here. No other actionable gap-linked route after checking dispatch, callbacks, stack, audio control, IRQ, data references and progression milestones. [Ledger](leads.json).

## Pass 002 — incomplete

|Physical group|Code|Data incl. images/text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|2251|5941|0|
|PRG 5|6559|1633|0|
|PRG 6|0|8192|0|
|PRG 7|0|8192|0|
|PRG 8|0|8192|0|
|PRG 9|0|8192|0|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|0|8192|0|
|PRG 14|5966|2226|0|
|PRG 15|3714|4477|1|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|
|Total|18490|243669|1|

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

[State](state.json) and [export](../maps/current.json) validated. [Pass-002 verification](pass-002-verification.json) byte-identical. [Source](../generated/pass-002/game.asm) ready for commentary. All 681 prior records retained, two Static Data additions at confidence 0.95. All 683 have evidence. Execution unchanged at 3411 sampled opcode offsets and 7061 Observed bytes. [Routes](scenarios.json) cover all four jobs, slap, trivia and both extreme endings. Deferred multiplayer and intermediate tier variations offer no specific test of the remaining sound byte. No additional runtime or artificial inputs. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 19 GiB free, no scratch output.

[Independent verification](d2/verify.py) from pass-001 and [prior reference audit](redirect/r01-fixed/results.txt). Fixed slots [*,*,14,15], [4,5,14,15] for lower game examples. [Lead outcomes](leads.json) follow.

* R1-ring verified as generic data [0x1D9E1,0x1D9E3). JMP ($1F) ends before the pair and BCS $D9D3 enters CLC/RTS after it. Dispatch reads from $D9D5. Compare TravelLeg increment and exit at two, paired biases indexed at $B80F and horizontal mask at $B314/$B31B. All 32 gated transformations agree with 00/0C. A preliminary assumption that opposing bits always yield neutral failed. On return $0D/$0E become up/down, exactly as EOR predicts. A BRK here could resume at CLC but has no supported service or calling convention. A $0C NOP overlaps the known return and continues into words. No claim of mask use.
* R1-vector verified as generic data [0x20009,0x2000A). Final STA $012E and RTS close initialization before zero and vectors. BRK would RTI immediately via $E8DA to $FFFB. INX, SRE $DAE4,X and INX wrap into zero page with no supported RAM continuation. No alignment claim.
* R1-sound remains blocked [0x1F889,0x1F88A), bank 15 $F879. Reused [rejection review](redirect/r01-fixed/review.md). The branch at $F866 resumes at PLA, unlike the four branches to neighboring double returns. An independent RTS stub and data separator both lack positive support. Reopen only with an independent convention, consumer or transfer. No direct PC test can decide this. No other unknown ranges.

## Round 2 redirect — incomplete

[Pass-002 counts and verification](pass-002-verification.json) and per-bank breakdown above unchanged. [R1-sound review](redirect/r02-sound/review.md) and [results](redirect/r02-sound/results.txt) confirm the sole residual [0x1F889,0x1F88A), bank 15 $F879. Pattern reads end by $F848 and local spacing does not establish a separator. Independent RTS and data remain plausible. No ready [leads](leads.json), zero bytes proposed or accepted this redirect. No new emulator inputs, reachability claims, source or map changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 19 GiB free, no scratch generated.

## Round 3 disposition of R1-sound

The user explicitly authorized a one-byte batch exception to structural proof after the terminal review. The entire pass-002 complement was [[129161,1]] in decimal physical offset and length, including the iNES header. Pass-003 assigns generic Data with Manual provenance to [0x1F889,0x1F88A) in fixed PRG bank 15. At $F879 the byte $60 could be an independent RTS or data. StartEffect returns at $F878 and the reviewed pattern reads end by $F848. Neither observation settles the byte's role. Its meaning and reachability remain unknown. The [prior review](redirect/r02-sound/review.md) still applies.

All 262160 bytes now have map entries. Evidence supports 18490 code bytes and 243669 non-code bytes. The additional Manual byte accounts for the difference. [Pass-003](progress.md#round-3-disassembly--pass-003-user-authorized-exception) rebuilt identically.
