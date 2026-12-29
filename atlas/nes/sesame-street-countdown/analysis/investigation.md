# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001 • incomplete

No incoming leads. [Verified baseline](baseline-verification.json), then map.load on initialized empty state. map.validate, map.save and map.export succeeded. [Checkpoint verification](pass-001-verification.json) confirms byte-identical assembly in [pass-001](../generated/pass-001/game.asm). State, export and frozen map SHA-256 e526a0df2e1da7b919c47b3a10220297f91e2a30eaf977f29c5152761c4f3a4b. All internal regions carry evidence, confidence .98 Static or 1 Observed. Editorial work pending. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

21562 code and 240597 non-code bytes in 618 evidence-bearing regions. 4089 unique observed instruction starts covering 8617 physical bytes. Remaining code is Static.

|Physical 8 KiB bank|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|6|8186|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|6|8186|8192|0|
|PRG 4|0|8192|8192|0|
|PRG 5|6|8186|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|6|8186|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|6|8186|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|6|8186|8192|0|
|PRG 12|1173|7019|8192|0|
|PRG 13|6939|1253|8192|0|
|PRG 14|6074|2118|8192|0|
|PRG 15|7340|851|8191|1|
|CHR 0–15 each|0|8192|8192|0|

### Evidence and handoff

* [Scenarios](scenarios.json) give exact controller routes, gains and [gameplay](gameplay.md) context. Each token is frames:held-buttons:capture (empty releases all, comma combines buttons, + enables trace). [Boot](d1/play.py) and [routes](d1/route.py) use [RPC helpers](d1/lib.py), max 50 million CPU cycles and 60 s per step. Each branch imports the named source snapshot with inputs reasserted. Pipe denotes export then restore of last.snap. Use fresh capture names and output paths on replay. Initial title-only capture duplicated by logo. Earlier interrupted artificial attempts retained as observations in [branch log](d1/branches.log), no partial traces merged. All final traced slices completed. Instruction detail capacity 0 deliberately discards detail, aggregate_dropped 0 throughout. Each linked trace contains summary and banked roots. Observed labels use one corroborating sample, preferring controller-only. Unsampled intervals do not count as execution.
* Artificial tokens use hex address=value on internal RAM. @ sets PC and SP=$6F at instruction boundary after restoring ordinary gameplay, mapping [12,13,14,15]. See $D1FD, main loop $9C77–9D6E with balanced stack, world index $064E and threshold $045C vs $BA3F,Y. These entries restart top-level flow, discarding interrupted work. $9C7F begins initialization, $9D6B calls finale, $9CEB checks $04A4 and calls bonus. No natural completion inferred. Bonus entry from streetHop, later worlds and win from play2. No edits to ROM. Representative later settings and ending checked, no gain expected from replaying background variants.
* [Classification procedure](d1/map1.py) documents exact boundaries. Do not rerun on a populated map. [Recursive walk](d1/explore.py) uses [local decoder](d1/cpu.py) and accepted aggregate roots. Static vector discovery from $D1CD/$CDF9/$C9DD using [0,1,14,15] matched 64 starts within this walk, no diagnostics. $D3A4 writes control $1E and selects $0E mapping [12,13,14,15]. Low calls use this gameplay bank contract. Fixed helpers temporarily map data, e.g. $DDA8 saves/restores $DB. Representative fixed-bank views do not assert invariant low slots. Repeated alternate high-window vector stubs use MMC1 mode with low bank 0 and variable upper pair. $FFF4 resets mapping to fixed $FFF6. No alternate boot observed.
* Distinct handlers through $B0B4 and $ECEB validated by shared channel state, continuation and dispatch rules. Index 18 at $B0B7 would overlap $B0DB code, so only 18 coherent entries claimed. Independent static slices carry explicit register, stack or dataflow evidence. $C9F7 mirrors $C9FF through restoring Y/X/A then transfers to $1000 with interrupt frame still on stack. Entry requires saved Y already in A. No RAM execution or natural entry inferred.
* [Gap review](d1/check.py) combines indexed references, format inspection and competing code checks. $88C0 apparent RTI path overlaps repeated 6-byte note records with $91 and stepped pitches. $9F7F apparent code is within $9F7E horizontal offsets and $9F80 vertical arc, indexed through $9F10. $D455 instead matches the $04A4 flag and register-preserving routine contract. PRG bank pairs 0–7 contain speech per $C900 triplets through $B407 in final bank. CHR pages $10–1F follow $C951 descriptors and PPU speech path, final FF starts $00B4 in last page. PRG 8–11 record headers, 24-bit offsets, packed runs and bounded bank seams agree with $FF71 and $EAD3. Generic fields remain structurally data without assuming exact semantics.
* **Only residual** physical [0x1EFC6,0x1EFC7), bank 15 $EFB6. $EEA0 and $EF2A mask X to 0–15 for $EF96 and $EFA6 flag sets. Return $EF95 terminates prior code. All six $D8E6–D91D calls target $EFB7, which immediately consumes A/X/Y. No direct reference to $EFB6 or covered start. Byte $60 could be a null routine or an unrelated literal. These facts exclude ordinary table indexing and fallthrough but do not discriminate those two roles. Redirect can check split address formation, stacked returns, additional consumer domains or whether repeated code/table boundaries independently establish a structural convention. No raw fallback, rounded percentage or forced PC experiment resolves this. Next phase is commentary.

## Round 1 redirect · pass-001 · incomplete

[Handoff](redirect/r1/handoff.md) and [rejection review](redirect/r1/review.md). Added blocked r1-efb6. Indirect and stack analysis, hook comparisons and matched equation traces left [0x1EFC6,0x1EFC7) ambiguous. No proposals. [Scenarios](scenarios.json) expand observed evidence to 5254 starts without map changes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly · pass-002 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data of unknown meaning for the exact remaining range despite structural ambiguity. Restored pass-001 with map.load and verified the entire physical complement as offset/length `[[126918,1]]` (one byte, within the ten-byte limit). This is [126918,126919), [0x1EFC6,0x1EFC7), PRG bank 15 at CPU $EFB6 under [12,13,14,15]. Only this byte was added through map.annotate as unlabeled Manual Data, ID 619, confidence 0.5 to express uncertainty. The [r1-efb6 review](redirect/r1/review.md) stands. The schedules end before $60 and known calls enter at $EFB7. A standalone literal and an RTS entry remain possible. No new research, observed use or reachability claim. The [lead](leads.json) remains blocked on structural evidence.

Of 619 regions, 618 cover 262159 evidence-backed bytes (21562 code and 240597 non-code). One authorized Manual byte brings mapped non-code to 240598. Physical complement now `[]`. Map provenance covers 8617 Observed code bytes and 12945 Static code bytes. [Execution evidence](redirect/r1/handoff.md) remains 5254 starts covering 10899 bytes including artificial scenarios. Editorial review is separate.

| Physical bank | Code | Non-code including Manual | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0, 2, 4, 6, 8, 10 each | 0 | 8192 | 8192 | 0 |
| PRG 1, 3, 5, 7, 9, 11 each | 6 | 8186 | 8192 | 0 |
| PRG 12 | 1173 | 7019 | 8192 | 0 |
| PRG 13 | 6939 | 1253 | 8192 | 0 |
| PRG 14 | 6074 | 2118 | 8192 | 0 |
| PRG 15 | 7340 | 852 | 8192 | 0 |
| CHR 0–15 each | 0 | 8192 | 8192 | 0 |

Internal map.validate passed. After map.save and map.export, the state, current map and [pass-002 map](../maps/pass-002.json) share SHA-256 `39f476e27d55910e373f2a3be14f08f049345a023746c0daf87225e87bcafbb1`. The only changes from pass-001 are region 619 and the expected next_id increment. Portable validation passed and [verification](pass-002-verification.json) confirms byte-identical [assembly](../generated/pass-002/game.asm) against the unchanged input. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next phase is commentary.

[Retained handoff](d2/handoff.md).

## Round 2 redirect · pass-002

[Closure review](redirect/r2/handoff.md) confirmed 262160 mapped bytes and zero gaps including one authorized Manual Data byte. [r1-efb6](leads.json) remains blocked on the literal versus RTS question. No ready leads, new experiments or mapping proposals. Coordinator editorial audit pending.
