## Round 1 disassembly • pass-001 • incomplete

No incoming leads. [Verified baseline](../baseline-verification.json), then map.load on initialized empty state. map.validate, map.save and map.export succeeded. [Checkpoint verification](../pass-001-verification.json) confirms byte-identical assembly in [pass-001](../../generated/pass-001/game.asm). State, export and frozen map SHA-256 e526a0df2e1da7b919c47b3a10220297f91e2a30eaf977f29c5152761c4f3a4b. All internal regions carry evidence, confidence .98 Static or 1 Observed. Editorial work pending. [Toolkit issues](../toolkit-issues.md) — no toolkit issues found.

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

* [Scenarios](../scenarios.json) give exact controller routes, gains and [gameplay](../gameplay.md) context. Each token is frames:held-buttons:capture (empty releases all, comma combines buttons, + enables trace). [Boot](play.py) and [routes](route.py) use [RPC helpers](lib.py), max 50 million CPU cycles and 60 s per step. Each branch imports the named source snapshot with inputs reasserted. Pipe denotes export then restore of last.snap. Use fresh capture names and output paths on replay. Initial title-only capture duplicated by logo. Earlier interrupted artificial attempts retained as observations in [branch log](branches.log), no partial traces merged. All final traced slices completed. Instruction detail capacity 0 deliberately discards detail, aggregate_dropped 0 throughout. Each linked trace contains summary and banked roots. Observed labels use one corroborating sample, preferring controller-only. Unsampled intervals do not count as execution.
* Artificial tokens use hex address=value on internal RAM. @ sets PC and SP=$6F at instruction boundary after restoring ordinary gameplay, mapping [12,13,14,15]. See $D1FD, main loop $9C77–9D6E with balanced stack, world index $064E and threshold $045C vs $BA3F,Y. These entries restart top-level flow, discarding interrupted work. $9C7F begins initialization, $9D6B calls finale, $9CEB checks $04A4 and calls bonus. No natural completion inferred. Bonus entry from streetHop, later worlds and win from play2. No edits to ROM. Representative later settings and ending checked, no gain expected from replaying background variants.
* [Classification procedure](map1.py) documents exact boundaries. Do not rerun on a populated map. [Recursive walk](explore.py) uses [local decoder](cpu.py) and accepted aggregate roots. Static vector discovery from $D1CD/$CDF9/$C9DD using [0,1,14,15] matched 64 starts within this walk, no diagnostics. $D3A4 writes control $1E and selects $0E mapping [12,13,14,15]. Low calls use this gameplay bank contract. Fixed helpers temporarily map data, e.g. $DDA8 saves/restores $DB. Representative fixed-bank views do not assert invariant low slots. Repeated alternate high-window vector stubs use MMC1 mode with low bank 0 and variable upper pair. $FFF4 resets mapping to fixed $FFF6. No alternate boot observed.
* Distinct handlers through $B0B4 and $ECEB validated by shared channel state, continuation and dispatch rules. Index 18 at $B0B7 would overlap $B0DB code, so only 18 coherent entries claimed. Independent static slices carry explicit register, stack or dataflow evidence. $C9F7 mirrors $C9FF through restoring Y/X/A then transfers to $1000 with interrupt frame still on stack. Entry requires saved Y already in A. No RAM execution or natural entry inferred.
* [Gap review](check.py) combines indexed references, format inspection and competing code checks. $88C0 apparent RTI path overlaps repeated 6-byte note records with $91 and stepped pitches. $9F7F apparent code is within $9F7E horizontal offsets and $9F80 vertical arc, indexed through $9F10. $D455 instead matches the $04A4 flag and register-preserving routine contract. PRG bank pairs 0–7 contain speech per $C900 triplets through $B407 in final bank. CHR pages $10–1F follow $C951 descriptors and PPU speech path, final FF starts $00B4 in last page. PRG 8–11 record headers, 24-bit offsets, packed runs and bounded bank seams agree with $FF71 and $EAD3. Generic fields remain structurally data without assuming exact semantics.
* **Only residual** physical [0x1EFC6,0x1EFC7), bank 15 $EFB6. $EEA0 and $EF2A mask X to 0–15 for $EF96 and $EFA6 flag sets. Return $EF95 terminates prior code. All six $D8E6–D91D calls target $EFB7, which immediately consumes A/X/Y. No direct reference to $EFB6 or covered start. Byte $60 could be a null routine or an unrelated literal. These facts exclude ordinary table indexing and fallthrough but do not discriminate those two roles. Redirect can check split address formation, stacked returns, additional consumer domains or whether repeated code/table boundaries independently establish a structural convention. No raw fallback, rounded percentage or forced PC experiment resolves this. Next phase is commentary.
