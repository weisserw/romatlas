# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## pass-001 • disassembly findings and redirect questions

No incoming leads. [Scenarios](scenarios.json) and [coverage](d1/coverage.json) document the natural and artificial samples. [Game notes](gameplay.md) separate guide hypotheses from local checks. [Static graph](d1/flow.py), [region rationale](d1/map1.py) and [context audit](d1/summary.py) are local working records. Do not replay mapping over a nonempty store.

### Structural basis

Physical offsets include 16 header bytes. Pair b means 16 KiB page at 16+b×16384, switched into $8000 as effective [2b,2b+1,14,15] for b=0..6. Pair 7 occupies $C000 throughout ordinary operation. Its null lower slots in static views avoid asserting transient switched state. Boot at $FFF0 uses [0,1,14,15]. Each 16 KiB tail has the identical SEI, serial reset, JMP, FF and three vectors. For replica views, low bank fixed and high bank selected is the MMC1 mode 2 entry hypothesis. The write at $FFF3 can move subsequent execution to pair 7. The JMP bytes are a structural copy only, without a fetch claim. NMI $C4A2 saves registers, drives PPU queues and invokes RAM JMP $032B installed at $C073–81. RAM fetches excluded from ROM.

Initial analysis.discover_context from $FFF0, $C4A2 and $C000 after reset under [0,1,14,15] gave 67 candidates, 39 references and zero diagnostics (static, max_instructions 2000). The reset store, NMI calls and indexed stores explain the early barriers. Extended statically with bounded per-instruction graph, validated against assembler, decoded contracts, common targets and retained context sets. $E7BC serializes A through ($0A),Y. $DCE2 selects PRG via $FFFF, $DCFB selects pair 4 for $8000 sound then restores 6. $C117, $C82B and $DCD1 select speech at $BC00, restoring 6. $E7A6/$E7AE bracket pair 5 quiz data. Fixed-to-menu calls use pair 6. The stack adjuster $A777 advances the saved return by three per index. $F036 counts enabled button cases and uses the same adjuster, with a no-input slot. Thus three-byte JMP slots after these calls are executable instructions. No arbitrary scanning through inline data. Six confirmed $A777 call sites at $A866, $C594, $C7F1, $D28D, $D8FD and $DD3E. Dispatcher stores to $032C/D connect $C53F, $C583, $C591, $C7EE and $D28A. Distinct static routines with uncertain reach include $C28F sprite editing, $F25A hex tile queue, $F5B9 buffered PPU masked update and $B000 response input. See contracts in map1.py. Stack restore and return behavior, UI or hardware operands, mirrored neighboring routines and controlled branches support these spans, independently of a live caller.

The speech player consumes low then high nibbles, with big-endian sample intervals adjacent to each player. Uniform page tails separate repeated amplitudes from $BC00. $8033 in pair 4 indexes four channel pointers per sound ID. Pair 5 has 420 four-byte entries before $8690. All bank fields are zero or 8..31, matching $EC7D/$ECA2 and PRG-relative or PPUDATA reads. This explains the pronounced switch from plane tiles to bitstreams at physical $28010. Pair 6 has three parallel screen pointer groups and adjacent text and UI records, plus $A671 setup code and in-line tables bounded by separate routines. Fixed tail contains score fields, response grammar, indexed offsets and display records. Direct references, byte patterns, preceding returns and subsequent routine starts checked before grouping non-code. Internal subdivisions and original generator boundaries unresolved. No trace contradicts these barriers.

### Remaining six intervals

* Physical $1B4B4 (pair 6 $B4A4), $1C386/$1C3A6/$1C3C8 (fixed $C376/$C396/$C3B8) and $1CD3F (fixed $CD2F) are single $60 bytes. The editor trio all follow JSR $C42F then JMP $C2DE before the next handler. $B4A4 follows JMP $CE40 before a branch target. $CD2F immediately follows an ASCII helper RTS. No direct entry established. The occurrences in encoded quiz streams do not establish pointers. Redirect should test whether a repeated redundant epilogue convention or alternate entry contract distinguishes code from separator bytes, treating the identical editor cases separately from the other two. The ordinary CFG cannot traverse a tail jump or return.
* Physical $1C100–$1C103 inclusive (fixed $C0F0–F3) contains EA EA EA 60 after three 32-byte palette sets and before the $C0F4 reset continuation. The bank-six palette pointers and $E82F transfer loop stop before this sequence. No direct caller found. Compare timing stub conventions and alignment against copied routines or other consumers. Both short delay return and residual padding remain possible. Neither the palette read nor the reset jump resolves its role.
* Repetition of game screens has low expected value for these exact boundaries. The separate redirect phase can test static conventions and nonlocal entries with the generated listing. No terminal rejection asserted.

### Execution

All map regions carry Static evidence. Independent accepted instruction contexts are preserved per scenario in d1/*.json. Context audit excludes RAM, checks CPU alias and slot mapping plus opcode boundaries and deduplicates physical bytes. Trace detail capacity zero intentionally drops individual events. Retained summaries show aggregate_dropped=0. Each replay window matched its frame count. Only positive steps in the scripts contribute. Initial interactive play gave the route but used a faulty pagination stop test during capture. Canonical replay uses next_offset == total and splits at the clean pick snapshot. The long duplicate route.log continuation and advanced.log were interrupted, so only complete per-branch aggregates in coverage.json count. Restores use independent forward traces. The $032C/D edit points to $CB42 under the normal NMI callback stack. $D025 checks all six $0468 masks for $1F, removes its own return pair and installs $D28A. $DCA5 inspects score digits at $05CA. $060F accelerates scene transitions. These changes prove artificial behavior only. Winner and championship captures are direct result-branch tests.

## Round 1 • pass-001 disassembly handoff • incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

The exact ratio rounds up. 20,586 code and 241,565 non-code bytes (168,219 Data, 40,189 Padding, 32,768 Image, 389 Text). All 143 static regions have evidence. 113 have labels. Commentary and editorial review remain pending.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|175|8017|0|
|PRG 2|0|8192|0|
|PRG 3|158|8034|0|
|PRG 4|0|8192|0|
|PRG 5|165|8027|0|
|PRG 6|0|8192|0|
|PRG 7|131|8061|0|
|PRG 8|1749|6443|0|
|PRG 9|9|8183|0|
|PRG 10|0|8192|0|
|PRG 11|9|8183|0|
|PRG 12|0|8192|0|
|PRG 13|3815|4376|1|
|PRG 14|8088|96|8|
|PRG 15|6287|1905|0|
|CHR 0–31, each 4 KiB|0|4096|0|

[Scenarios](scenarios.json) reached Super Jeopardy! solo setup, semi-final player count and an ordinary Proverbs clue and response. RAM branches exercised Double, Final wager, no-points cancellation, winner code, championship award and restart. Double selector redraw was partial. [Coverage](d1/coverage.json) counts 3,734 natural ROM opcode starts spanning 7,634 bytes, plus 888 artificial-only starts spanning 1,853 bytes. Union 4,622 starts and 9,487 bytes. No incoming lead IDs. [Investigation](investigation.md) describes the static graph, data consumers and exact six residuals, physical $1B4B4, $1C100–103, $1C386, $1C3A6, $1C3C8 and $1CD3F. Investigate return stubs and consistent separator conventions in redirect after commentary.

Verified [baseline](baseline-verification.json), map.validate, map.save to [internal state](state.json), map.export to [portable map](../maps/current.json), stock validation and [pass-001 verification](pass-001-verification.json) of [source](../generated/pass-001/game.asm). Whole-file byte identity, input SHA-256 f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. Checkpoint map SHA-256 d884dd1f585ef78713fbed76ac80871928ad8bb88e1c94e8bac423f83fa076de. [Toolkit issue NES-001](toolkit-issues.md) concerns silently ignored singular button fields, worked around with complete button arrays. No toolkit changes.

## Round 2 • pass-002 disassembly handoff • incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounded up. 20,593 code and 241,565 non-code bytes. 147 Static regions with evidence, 117 labeled. [Independent checks](d2/check.py) preserved every prior region and checked physical boundaries and instruction patterns against the [redirect comparison](redirect/r1-returns/audit.txt). [Per-bank audit](d2/result.txt) uses the saved internal map.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|175|8017|0|
|PRG 2|0|8192|0|
|PRG 3|158|8034|0|
|PRG 4|0|8192|0|
|PRG 5|165|8027|0|
|PRG 6|0|8192|0|
|PRG 7|131|8061|0|
|PRG 8|1749|6443|0|
|PRG 9|9|8183|0|
|PRG 10|0|8192|0|
|PRG 11|9|8183|0|
|PRG 12|0|8192|0|
|PRG 13|3815|4376|1|
|PRG 14|8095|96|1|
|PRG 15|6287|1905|0|
|CHR 0–31, each 4 KiB|0|4096|0|

[Both incoming leads](leads.json) verified in MMC1 [12,13,14,15] as structural code only. No entry established. No retry warranted absent conflicting evidence.

* R1-editor adds $1C386, $1C3A6 and $1C3C8. Three handlers of different lengths share the same ten-byte ending, including a redundant RTS after the jump to PublishColor. All four direct edits omit the RTS. Branches $F4B9 and $F53D independently confirm RTS after JSR/JMP in two loops. Those loops have exits, while the slot changes bypass this byte. The correlation with slot changes across separate entry boundaries favors a copied return over separators.
* R1-delay adds $1C100–103 with lower confidence. $C0D0 plus the 32-byte palette and the $C08D jump to $C0F4 fix both ends. The only other consecutive PRG NOPs are in the adjacent video setup at $C10A. The return after three NOPs closes a six-cycle wait with a normal subroutine stack. Slack would break alignment, diverge from FF fill and end in an explicit return. A patched or spare stub remains possible. No specific timing purpose inferred.
* Still unknown in that view are PRG 13 physical $1B4B4 ($B4A4) and PRG 14 $1CD3F ($CD2F). Both $60. The former follows a judge tail jump without the editor template, the latter follows an already complete RTS and could align $CD30. Prior [entry and comparison checks](redirect/r1-returns/review.md) leave spare code versus separator unresolved. Revisit in redirect if a separate matching handler or computed entry distinguishes them. Forcing execution cannot make that distinction.

[Scenarios](scenarios.json) reviewed through championship, restart and memorial. No remaining distinct progression target identified. No new runtime samples. [Pass-001 coverage](d1/coverage.json) remains 7,634 natural bytes plus 1,853 artificial-only, excluding redirect. Internal validation, [save](state.json), [export](../maps/current.json), stock validation and [byte-identical verification](pass-002-verification.json) passed. [Checkpoint map](../maps/pass-002.json) SHA-256 63d0a80aa16a90e2b27af50d9368c9eb2c813be0872363a825bc51270fc23208. [Source](../generated/pass-002/game.asm) reproduces f03646696111e7c69f1f346d129a9a09ecc76e8ff2f05fb15fb1a72fb30fd9bb. [NES-001](toolkit-issues.md) unchanged, no new findings. Full current-source commentary and final editorial audit pending.

## Round 3 • pass-003 disassembly handoff • complete under the two-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Before editing, checked the [previous internal state](round-2/state.json) against [pass-002](../maps/pass-002.json) and the previous export byte for byte. Independently subtracting the classified intervals from the entire physical file, including the header, gave exactly `[[111796,1],[118079,1]]` (offset, length in decimal). Two bytes total, within the ten-byte limit. The user explicitly waived structural proof only for these two singletons. Both are now unlabeled generic Data via map.annotate with Manual provenance and confidence 0.5. Their meaning remains unknown.

In MMC1 [12,13,14,15] the [prior comparison](redirect/r2-singletons/review.md) leaves a spare RTS and a separator plausible for each isolated $60. No execution or reachability inferred.

* ID 148, PRG 13, $1B4B4 ($B4A4) follows the judge tail jump, beyond the keyboard dispatch default and off its stride.
* ID 149, PRG 14, $1CD3F ($CD2F) follows the converter exit at $CD2E, immediately before aligned SetLockouts at $CD30.

All 147 Static regions preserved unchanged. All 149 regions have evidence or authorization notes, 117 labeled. 20,593 code and 241,567 non-code bytes. [Leads](leads.json) unchanged, none incoming. No new gameplay or redirect work. [Execution sample](d1/coverage.json) remains 7,634 natural and 1,853 artificial-only bytes excluding redirect.

|Physical bank|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|175|8017|0|
|PRG 2|0|8192|0|
|PRG 3|158|8034|0|
|PRG 4|0|8192|0|
|PRG 5|165|8027|0|
|PRG 6|0|8192|0|
|PRG 7|131|8061|0|
|PRG 8|1749|6443|0|
|PRG 9|9|8183|0|
|PRG 10|0|8192|0|
|PRG 11|9|8183|0|
|PRG 12|0|8192|0|
|PRG 13|3815|4377|0|
|PRG 14|8095|97|0|
|PRG 15|6287|1905|0|
|CHR 0–31, each 4 KiB|0|4096|0|

Validated the restored and edited map, saved [state](state.json) and exported [current map](../maps/current.json). Stock validation and fresh [pass-003 verification](pass-003-verification.json) passed. [Checkpoint map](../maps/pass-003.json) SHA-256 bdef8fff497ad732b4aa5b952f7a081ce8f489642a16c0f630912f82bccff36d. [Source](../generated/pass-003/game.asm) rebuilt byte-identically to the unchanged input. [NES-001](toolkit-issues.md) remains a confirmed controller input mismatch with an array workaround. No new issues or blockers. Current-source commentary and editorial review pending.

## Pass-003 acceptance

The [final handoff](progress.md) closes commentary and redirect with no outstanding review. The [strict audit](../commentary/audit.json) and byte comparison passed. Of 262,160 mapped bytes, 262,158 have structural support. The remaining two rely solely on the user exception detailed above.
