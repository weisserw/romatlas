# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly checkpoint pass-001


ROM classification: 98.09% (257160 / 262160 bytes classified; 5000 bytes unknown).

Bank | Code | Data incl. Image | Classified | Unknown | Observed instruction bytes
---|---:|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0 | 0
PRG 0 | 0 | 8192 | 8192 | 0 | 0
PRG 1 | 0 | 8192 | 8192 | 0 | 0
PRG 2 | 587 | 7605 | 8192 | 0 | 28
PRG 3 | 0 | 3193 | 3193 | 4999 | 0
PRG 4 | 2334 | 5858 | 8192 | 0 | 341
PRG 5 | 0 | 8192 | 8192 | 0 | 0
PRG 6 | 5130 | 3061 | 8191 | 1 | 175
PRG 7 | 36 | 8156 | 8192 | 0 | 0
PRG 8 | 82 | 8110 | 8192 | 0 | 82
PRG 9 | 0 | 8192 | 8192 | 0 | 0
PRG 10 | 0 | 8192 | 8192 | 0 | 0
PRG 11 | 0 | 8192 | 8192 | 0 | 0
PRG 12 | 6904 | 1288 | 8192 | 0 | 3150
PRG 13 | 2858 | 5334 | 8192 | 0 | 935
PRG 14 | 771 | 7421 | 8192 | 0 | 372
PRG 15 | 5956 | 2236 | 8192 | 0 | 2145
CHR 0 | 0 | 8192 | 8192 | 0 | 0
CHR 1 | 0 | 8192 | 8192 | 0 | 0
CHR 2 | 0 | 8192 | 8192 | 0 | 0
CHR 3 | 0 | 8192 | 8192 | 0 | 0
CHR 4 | 0 | 8192 | 8192 | 0 | 0
CHR 5 | 0 | 8192 | 8192 | 0 | 0
CHR 6 | 0 | 8192 | 8192 | 0 | 0
CHR 7 | 0 | 8192 | 8192 | 0 | 0
CHR 8 | 0 | 8192 | 8192 | 0 | 0
CHR 9 | 0 | 8192 | 8192 | 0 | 0
CHR 10 | 0 | 8192 | 8192 | 0 | 0
CHR 11 | 0 | 8192 | 8192 | 0 | 0
CHR 12 | 0 | 8192 | 8192 | 0 | 0
CHR 13 | 0 | 8192 | 8192 | 0 | 0
CHR 14 | 0 | 8192 | 8192 | 0 | 0
CHR 15 | 0 | 8192 | 8192 | 0 | 0
Whole file | 24658 | 232502 | 257160 | 5000 | 7228

919 annotated regions with evidence, 160 labels. Observed counts include operands and artificial runs. Separate full source commentary review pending.

Incomplete. No incoming leads. See [scenarios](scenarios.json), [investigation](investigation.md) and [NES-01](toolkit-issues.md) for the ignored controller fields. Internal map.validate passed. [Checkpoint pass-001](pass-001-verification.json) validated and verified byte-identical, map SHA-256 b70bfb0fcdab6956d7648161f0ce4a18026222baddf2ce2588ed6480fd80dfa4. Source at ../generated/pass-001/game.asm. Baseline also passed byte identity.

### Evidence and handoff

Physical intervals here are half-open, offsets include the header. [Map](../maps/pass-001.json) holds every accepted interval. [Vectors](r1/vectors.json) from analysis.discover_context static budget 150 produced 25 candidates, no diagnostics or budget stop. $FFFA/$FFFC/$FFFE resolve to $E8E9 NMI save/PPU path, $E800 reset SEI/MMC1 reset and $F219 RTI under [0,1,14,15]. $9FFF writes have mapper side effects even where a reference projects into ROM. [Pointer hypotheses](r1/pointers.json) were checked against $F301 calls. [Flow](r1/flow.py) expands vector and actual CPU roots with direct branches, calls, jumps and supported contracts. [Gap inspection](r1/gaps.py) records indexed references and edge patterns. [Build](r1/build.py) describes evidence and grouping, guarded against replay on populated state. No conflicting starts or unofficial paths in the accepted graph. Use this as historical evidence, not a script to rerun over new state.

MMC1 reset and $E88B set fixed upper pair. $E8C7 serializes PRG bank. $F1A6 saves previous $0E via stack at $0700,Y, $F1C3 restores it. $F301 splits bank high nibble and service low nibble, reads $8000+2*n then calls through $F349 before restoring. Lower views therefore [2*b,2*b+1,14,15] for 16 KiB selection b. Static fixed code leaves low slots unknown. Observed starts preserve all measured contexts. For projection to code each instruction's length and alias must agree and no byte may overlap another start. $F2C0 and $FA5C pop JSR return and tail-dispatch via inline words. Six-entry event domain from $E412 and $8533 (bank 3) plus handler boundaries. Other bounds from first following target except $E049 (four modes and branch to $E051), bank 1 $86A6 (event domain and $86B2 called by $8691), bank 2 $86A1 (nine words before TXA helper $86B3) and bank 6 $A0CC (branch to $A0D0). $82DF bank 6 is always taken after LDA #0. $F068 and $F0AB consume stacked pointers to nametable data, expand FF triples and terminate at FF FF 00. All 35 such payloads checked by expansion in flow.py. Direct decoding through those calls produced overlapping starts and was rejected.

Disconnected structural roots do not imply gameplay execution. Bank 1 $87E0 uses $0428 for coordinate pairs then $880C grid and $C0E2 draw. Bank 2 $868D wraps $C087 delay, $990A gates sound on $63 and $6C/$6D, $9AB9 sets trigger then animates via $9AF7 with end sentinel and $8EAC. Bank 3 $9392 stages 1x1 player digit for $EC93, $9737 saves XY, reads score, calls $C275, rolls eight tiles into $06F2, restores XY. Bank 6 $911C combines shifted player fields, negates and clamps into $045E/F then joins $9166, $9272 supplies legal state 4 to five-way dispatch. Fixed $E4E0 polls then cycles award routines. $EB37 mirrors $EB2D, $EB67 and $EB8D..$EBE6 select parallel scroll slots with common saved X exits. $EBE7/$EC0D/$EC16 clear PPU pages around NMI disable/restore. $EC67 scans FF-terminated input and stages a row. $ECA7 uses the same rectangle setup as $EC93 but copies a different payload. $EEDF uses 2x2 attribute masks and quadrant lookup, $EFBC/$EFC9/$EFD3 share fill helpers and paired register restoration. $F00E..$F01C queue upload flags via $F282. $F2DD/$F325 mirror bank wrappers with alternate directory bases. No targets inferred just from those bases.

Generic data followed operand references, inspected intervening records and edge conflicts. Bank 4's grid validation spans 147 distinct records, bank 5 has 32 directory words then audio and envelope patterns (no claim of exact stream splits). CHR counted as pattern storage, not proof every tile displays. Uniform FF runs split away from trailers. See [scenarios](scenarios.json) for exact per-route gains. 3450 distinct observed starts including artificial and 7228 instruction bytes. Trace capacity zero deliberately discards detail, aggregate drops zero. Startup timeout normalized to frame budgets. No imported leads. [Controller issue](toolkit-issues.md) corrected for all six playable routes.

Total shortcut starts from clean intro with $0E=1, $0F=FE, saved bank 6 at $07FF. Resume $F31D bank restore with SP FC and stacked return $E2DD so RTS enters $E2DE finalization, disable split/wait flags, set last round, exhausted event and score. Podium verified. First wait patch too early, superseded by advancing 790+2 from award. At award2 actual $57/$58=0B/08, shortening $C087 reached medal and high score copy. These are artificial only.

Redirect should test alternate copy [0x6810,0x7B97) as $E800..$FB86 under structural [0,1,2,3]. Compare bank 7 dispatch and audio routines with changed addresses and inserted code. Tail words at 0x8006 point to $E8F4, $E800 and $F290. Reset changes mapping, so a natural reset traversal cannot justify treating the copy as live. A separate relocation and boundary analysis is needed. [0xCB4B,0xCB4C) is A8 after RTS and before LDA $0441 / ASL / TAY. The latter overwrites Y. Examine alternate entries or analogous wrappers, since a lone legal TAY or absence of references is inconclusive.

## Round 1 redirect · pass-001

[Exact complement and evidence](redirect/r1-pair/handoff.md), [leads](leads.json). R1-ENGINE proposes the 4999-byte gap on local structural contracts, separating mapper effects from layout. R1-SEPARATOR remains ambiguous after branch, directory, indexed-access and redundant Y comparisons. No classification change.

## Round 2 disassembly checkpoint pass-002


ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Bank | Code | Data incl. Image | Classified | Unknown | Observed instruction bytes
---|---:|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0 | 0
PRG 0 | 0 | 8192 | 8192 | 0 | 0
PRG 1 | 0 | 8192 | 8192 | 0 | 0
PRG 2 | 587 | 7605 | 8192 | 0 | 28
PRG 3 | 4718 | 3474 | 8192 | 0 | 0
PRG 4 | 2334 | 5858 | 8192 | 0 | 341
PRG 5 | 0 | 8192 | 8192 | 0 | 0
PRG 6 | 5130 | 3061 | 8191 | 1 | 175
PRG 7 | 36 | 8156 | 8192 | 0 | 0
PRG 8 | 82 | 8110 | 8192 | 0 | 82
PRG 9 | 0 | 8192 | 8192 | 0 | 0
PRG 10 | 0 | 8192 | 8192 | 0 | 0
PRG 11 | 0 | 8192 | 8192 | 0 | 0
PRG 12 | 6904 | 1288 | 8192 | 0 | 3150
PRG 13 | 2858 | 5334 | 8192 | 0 | 935
PRG 14 | 771 | 7421 | 8192 | 0 | 372
PRG 15 | 5956 | 2236 | 8192 | 0 | 2145
CHR 0 | 0 | 8192 | 8192 | 0 | 0
CHR 1 | 0 | 8192 | 8192 | 0 | 0
CHR 2 | 0 | 8192 | 8192 | 0 | 0
CHR 3 | 0 | 8192 | 8192 | 0 | 0
CHR 4 | 0 | 8192 | 8192 | 0 | 0
CHR 5 | 0 | 8192 | 8192 | 0 | 0
CHR 6 | 0 | 8192 | 8192 | 0 | 0
CHR 7 | 0 | 8192 | 8192 | 0 | 0
CHR 8 | 0 | 8192 | 8192 | 0 | 0
CHR 9 | 0 | 8192 | 8192 | 0 | 0
CHR 10 | 0 | 8192 | 8192 | 0 | 0
CHR 11 | 0 | 8192 | 8192 | 0 | 0
CHR 12 | 0 | 8192 | 8192 | 0 | 0
CHR 13 | 0 | 8192 | 8192 | 0 | 0
CHR 14 | 0 | 8192 | 8192 | 0 | 0
CHR 15 | 0 | 8192 | 8192 | 0 | 0
Whole file | 29376 | 232783 | 262159 | 1 | 7228

946 annotated regions with evidence, 187 labels. Observed counts include operands and artificial runs. Separate full source commentary review pending.

Incomplete. The percentage rounds up. [Checkpoint pass-002](pass-002-verification.json) passed map validation and byte-identical verification. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) share SHA-256 cbc9ca2e920e412cf63525f88441e165e7e17aec15467af4ea6f06ffb73a1ff4. Pass-001 annotations retained unchanged. [Toolkit report](toolkit-issues.md) retains one nonblocking missing feature NES-01. No new findings.

[R1-ENGINE](leads.json) verified Static for file [0x6810,0x7B97), +4718 code, +281 data. [Independent decode](r2/verify.py), [results](r2/result.txt), [annotation decisions](r2/accept.py), [entry contracts](redirect/r1-pair/handoff.md). No added execution claims. Reused [scenarios](scenarios.json), all six sports and artificial Total through congratulations and medal, 3450 distinct instruction starts. Two-player and lower awards share handlers. No separate boss or credits path known. These scenarios give no route to the alternate upper PRG pair or distinct use for the isolated byte. No new gameplay run or patches.

R1-SEPARATOR remains blocked at file [0xCB4B,0xCB4C), PRG 6, CPU $8B3B under [6,7,14,15]. See [rejection review](redirect/r1-pair/handoff.md). Commentary should refresh from [pass-002 source](../generated/pass-002/game.asm), especially AltReset through AltPitchBytes. Keep previous commentary and check marker continuity at the former gap. Final review pending.

### Independent review

Read-only redirect report reproduced exactly. Decoded the four proposed instruction intervals with da65 at the encoded origins and analysis.decode in bounded pages under [0,1,2,3]. All 2331 starts agree. Direct operand and relative displacement arithmetic gives 430 internal edges to starts, one external JMP from $E893 to $E000. Local instruction views only, no propagation past mapper writes. $E803 resets MMC1 and may switch out the copy immediately. Three NMI words target the AXY-save and RTI path with $2002 polling. The reset and IRQ words select SEI and RTI. Paired X-preserving scroll entries, queue and attribute routines and stack-consuming loaders account for separated services. $F012 pops the stacked address and steps eight descriptors before JMP ($33). Only $F405 calls a local inline dispatcher, whose stacked word fetch at $FA75 selects five handler targets before $F412. Handler slot increments of $18 agree with nine updates and $D8 cleared bytes. No directory selection or real playback inferred. Quadrant values and masks separated at $EF7E by independent indexed operands. Fill index masked to 3. All lookup bytes outside the dispatch words match fixed counterparts. Duration pairs stop at the pitch operand base. The final pitch-area $0F precedes the existing FF run, possibly sharing its first byte as a pair. This leaves the semantic split uncertain while both are data.

R1-SEPARATOR review stands. Direct ROM inspection at file $CB40 confirms RTS then A8 then LDA $0441 / ASL / TAY. The accepted alternate engine adds no matching transfer, absolute operand or comparable RTS/TAY pair. Existing indexed reads use doubled event numbers 0..5. Those consumers cannot reach the byte. The redundant TAY could be an orphaned fragment, and no bounded data record or repeated separator supports a literal. A forced PC cannot distinguish these readings. Reopen only on distinct entry, use or record evidence.

## Redirect 002

[Prefix reassessment](redirect/r2-prefix/handoff.md) found branch-supported redundant loads in the score bank. Three parallel score layouts gave no discriminating prefix or data convention. R1-SEPARATOR remains ambiguous at [0xCB4B,0xCB4C). No ready lead.

## Round 3 disassembly • pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's one-byte exception. Of the 262,160 classified bytes, 262,159 retain structural evidence and one is a manual decision. [Preflight and annotation](r3/apply.py) verified the pass-002 hash, matching state and export, and exact physical complement `[[52043,1]]` (decimal offset and length), within the ten-byte limit. The new region 947 alone covers [0xCB4B,0xCB4C), PRG 6, CPU $8B3B under [6,7,14,15]. The user authorized generic Data of unknown meaning here. Manual provenance and confidence 0.0 preserve the lack of structural proof. No label or execution view was added.

[Round 2 findings](redirect/r2-prefix/handoff.md) still apply. A8 follows RTS and precedes a separately called LDA. An orphan TAY and a literal remain possible. R1-SEPARATOR stays unresolved as an evidence question. [Leads](leads.json) retain the prior decisions, including R1-ENGINE verified. No new research, gameplay, edits to emulator state or reachability claims. [Scenarios](scenarios.json) unchanged.

All 946 prior regions are unchanged. All 947 regions have evidence or a decision record. Totals include 101,712 Data and 131,072 Image bytes. Manual is a subset of Data. Observed counts include instruction operands and artificial scenarios.

Bank | Code | Data incl. Image | Manual | Classified | Unknown | Observed instruction bytes
---|---:|---:|---:|---:|---:|---:
Header | 0 | 16 | 0 | 16 | 0 | 0
PRG 0 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 1 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 2 | 587 | 7605 | 0 | 8192 | 0 | 28
PRG 3 | 4718 | 3474 | 0 | 8192 | 0 | 0
PRG 4 | 2334 | 5858 | 0 | 8192 | 0 | 341
PRG 5 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 6 | 5130 | 3062 | 1 | 8192 | 0 | 175
PRG 7 | 36 | 8156 | 0 | 8192 | 0 | 0
PRG 8 | 82 | 8110 | 0 | 8192 | 0 | 82
PRG 9 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 10 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 11 | 0 | 8192 | 0 | 8192 | 0 | 0
PRG 12 | 6904 | 1288 | 0 | 8192 | 0 | 3150
PRG 13 | 2858 | 5334 | 0 | 8192 | 0 | 935
PRG 14 | 771 | 7421 | 0 | 8192 | 0 | 372
PRG 15 | 5956 | 2236 | 0 | 8192 | 0 | 2145
CHR 0 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 1 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 2 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 3 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 4 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 5 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 6 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 7 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 8 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 9 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 10 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 11 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 12 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 13 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 14 | 0 | 8192 | 0 | 8192 | 0 | 0
CHR 15 | 0 | 8192 | 0 | 8192 | 0 | 0
Whole file | 29376 | 232784 | 1 | 262160 | 0 | 7228

[State](state.json), [export](../maps/current.json) and [pass-003](../maps/pass-003.json) match SHA-256 `d0ecd577a31a57a618e8d9d0e5cdcdda73fb3af590b8b91d2061bd388147cc7c`. Internal and portable validation passed. [Verification](pass-003-verification.json) confirms a byte-identical rebuild of the unchanged input. [NES-01](toolkit-issues.md) remains nonblocking, no new issues.

Handoff for commentary on [pass-003 source](../generated/pass-003/game.asm) should retain the uncertainty at this single byte and distinguish the manual decision from evidence. Prior editorial verification covers pass-002.

## Round 3 redirect closure

[Pass-003 check](redirect/r3-closure/handoff.md) confirms 262,160 mapped bytes and zero gaps. R1-ENGINE remains verified. R1-SEPARATOR closed by user exception as Manual Data [52043,52044), with code versus data still ambiguous. No new experiments, proposals or [ready leads](leads.json). Final audit pending. One nonblocking missing feature (NES-01), no new toolkit issues.
