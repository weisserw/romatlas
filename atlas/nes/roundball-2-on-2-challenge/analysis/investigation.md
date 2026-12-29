# Investigation ledger

The [final handoff](progress.md#terminal-handoff) supersedes intermediate coverage counts. The entries below preserve the decisions behind them.

### D1 handoff — pass-001 (incomplete)

[Baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both byte-identical. map.validate, save, export and CLI validation succeeded. [State](state.json), [current](../maps/current.json), [checkpoint](../maps/pass-001.json) identical SHA-256 9ab27945d35ad2dbc040b7bb207eac630f1dedcbe43d24ec8bbbb0e002be41db. [Source](../generated/pass-001/game.asm). Original ROM SHA-256 matches workspace. Incoming leads empty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) give input schedules, [local evidence](d1/) and per-route gains. Port 1 tournament shootout, regular 2-on-2, defense and pause yielded 5,249 distinct natural instruction starts. Shortcuts forced game expiry, points and later result selectors. Victory and password screens, championship, stats and menu return brought the mapped sample to 5,779 starts including 1,207 artificial-only bytes. Coverage is sampled. Frame details deliberately discarded at capacity zero, aggregate drops zero. A 100-frame traced startup timed out at 30 seconds, replaced by short windows. A first provisional edit at court hit NMI before STA, assertion stopped that run. Successful patch helper advances 60 operations before editing the field2 snapshot. Supplemental result-branch and $04B0 handshake probes after checkpoint reached 6,125 cumulative starts, with $C674 taking distinct paths as predicted. These additional starts retain existing Static annotations where applicable. No evidence of separate credits after the win sequence. Repeat games unlikely to clarify the three residual bytes.

Only unresolved file interval [0x1FF64,0x1FF67), PRG 15, CPU $FF54–56. AA 68 40 exactly duplicates the last three bytes of the immediately preceding interrupt exit. Its TXA counterpart at entry normally requires PLA before TAX here. No fallthrough from RTI or direct dispatch found. Could be a partial stale exit, another entry with stacked A and X already in A, or non-code before the sparse tail. Redirect should compare the family of IRQ/NMI exits, caller stack contracts and physical tail patterns across pairs to test whether a structural interpretation distinguishes those three bytes. Ordinary gameplay route unresolved. Commentary and independent structural review remain open.
ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. Code 46445, data including CHR and header 215712. Evidence on all 799 mapped regions, 12750 code bytes marked Observed. Physical unknown 0x1ff64,0x1ff65,0x1ff66

|Page|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|PRG0|5758|2434|8192|0|
|PRG1|5020|3172|8192|0|
|PRG2|593|7599|8192|0|
|PRG3|2133|6059|8192|0|
|PRG4|6206|1986|8192|0|
|PRG5|6115|2077|8192|0|
|PRG6|7726|466|8192|0|
|PRG7|1518|6674|8192|0|
|PRG8|343|7849|8192|0|
|PRG9|0|8192|8192|0|
|PRG10|0|8192|8192|0|
|PRG11|0|8192|8192|0|
|PRG12|0|8192|8192|0|
|PRG13|0|8192|8192|0|
|PRG14|3593|4599|8192|0|
|PRG15|7440|749|8189|3|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

#### D1 classification rationale
[Discovery code](d1/build.py), [seed list](d1/extra.py), [annotation recipes](d1/apply.py) document construction against the empty initial store. Do not reapply over current work. Vector words in last six PRG bytes resolve to EAB0/E005/E73D with initial [0,1,14,15]. analysis.discover_context static budget 800 found 27 candidates and 15 references before barriers including two indirect dispatches. Followed with a physical worklist from those entries and debugger contextual roots using toolkit opcode lengths. 20,433 distinct aligned starts. Checked all instruction bytes against mapped slots, no conflicts, BRKs or unofficial paths admitted. Fixed code leaves lower slots null where variable, exact runtime slot changes retained in each d1/*.json root. Pair crossings at file $200E/$A00E/$E00F use adjacent mapped slots. Switchable routines write CHR registers with selects 0–5. Fixed pair switches save $8000 bank ID, set MMC3 register 6 to an even bank and 7 to the next, restore argument and jump. 46 matching gates ending at file $1F485–1FAF5, including $86/$87 selects (CHR mode). $FAE8/$FB0B/$FB2C restore saved pair then RTS. This supports matched JSR continuations. No general propagation into low windows across unknown mappings.

Control tables in extra.py are supported by doubled selector reads and indirect jumps, indexed updates and common exits. Physical $2088 and $2E43 use $044F,X in pair 0/1 and join $A40E/$AE02. Pair 4/5 animation driver $8509 loads parallel streams, reads LE callbacks via $5D and skips FF terminators. Callbacks operate on indexed actor state, restore stack and rejoin $856A. Direction helper $B54A sets $0F–12 and calls $D002, then dispatches on masked direction. Other independent static contracts include $040B selector/position handling to $F7BD with short table barrier $04D5, three paired $6774=1 alternate entries jumping past sibling zero stores, $77F4 PPU clear loop, $7818 doubled-index palette and nametable transfer both unwinding through $FB0B, mirrored animation resets at $99D2/$A663 and $1E7FC scanline reload plus timed NOP delay and balanced IRQ exit. Natural callers not implied.

Data complement inspected through boundary slices, direct/indexed base refs, long official-decode runs, possible call/branch and RAM/hardware access signatures. Control-like values inside $2E43 coordinate repeats, stepped curves, repeated nametable rows, 3-byte music runs and DAC sample streams conflict with those layouts. Generic Data covers mixed tables and irregular bank tails without exact schema claims. D6E8 reads bank/source/count at D784/D79C/D7B4, streams two nibbles to $4011 per byte until subtraction borrows. Pair 8/9 includes $B600 samples after music, pairs 10/11 and 12/13 show similar packed patterns and no supported instruction graph. CHR Image covers header-defined pattern pages. No assignment of specific PPU windows to whole pages. Revisit any unsupported classification if contrary entry evidence appears.

Disk at handoff 21 GiB free, 8.6 MiB scratch. Selected frames and route snapshots local in d1. No toolkit edits.

### R1 pass-001

[Review and precise dispositions](redirect/r1-irq/review.md) and [checks](redirect/r1-irq/check.txt). Sole unknown [0x1ff64,0x1ff67), PRG 15, CPU $FF54–56 between title RTI and interleaved tail, [null,null,14,15]. R1-IRQ-SUFFIX ready for review as a static fragment. Proposed 3, accepted 0. No other actionable avenue. See [stack controls](redirect/r1-irq/constraints.txt) for competing claims and [scenarios](scenarios.json) for previously sampled progression.

### D2 handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. Code 46,448, data including header and CHR 215,712. All 800 regions have evidence. Observed code unchanged at 12,750 bytes. Reused D1 [scenarios](scenarios.json) through championship, stats and menu return. No new emulator inputs, patches or execution claims.

[R1-IRQ-SUFFIX](leads.json) verified, +3 Static Code at file [0x1FF64,0x1FF67), PRG 15 $FF54–56 [null,null,14,15]. [Independent check](d2/check.py) and [results](d2/check.txt) against pass-001 show every other PRG copy of TAX / PLA / RTI ends one of 24 aligned PLA / TAX / PLA / RTI exits. Both vector dispatchers push A then X. [Stack paths](redirect/r1-irq/constraints.txt) support the intermediate state after the first PLA. A holds interrupted X above a stack containing saved A then the hardware frame. The paired 58-byte title splits differ only in four immediates. [menu2](d1/menu2.json) sampled each instruction at $FF50–53 under two lower mappings. The exact adjacent copy uniquely repeats three distinct consecutive single-byte instructions in the D1 graph. Repeated triples alone also occur in data. The sparse tail columns vary and neither require this repeat nor explain its precise match to the neighboring exit and stack contract. This supports a restore fragment even if left by an earlier layout. RTI prevents fallthrough and ordinary dispatch lacks the initial pull here. No separate entry, use or original layout established. Reopen only on contrary structure or supported new transfer evidence.

[Map update](d2/apply.py) preserved all prior regions and added id 800. Validation, save, export and [byte-identical verification](pass-002-verification.json) succeeded. [State](state.json), [current](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA-256 40dc2b6d5360a47b6c9f00824f0b7d9f15d3b8054b7c941a9f8c58ad71ebcf33. [Source](../generated/pass-002/game.asm) ready for full current commentary review including InterruptRestoreFragment. C1 unchanged. Editorial audit remains pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 21 GiB free, 11 MiB scratch.

|Page|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|PRG0|5758|2434|8192|0|
|PRG1|5020|3172|8192|0|
|PRG2|593|7599|8192|0|
|PRG3|2133|6059|8192|0|
|PRG4|6206|1986|8192|0|
|PRG5|6115|2077|8192|0|
|PRG6|7726|466|8192|0|
|PRG7|1518|6674|8192|0|
|PRG8|343|7849|8192|0|
|PRG9|0|8192|8192|0|
|PRG10|0|8192|8192|0|
|PRG11|0|8192|8192|0|
|PRG12|0|8192|8192|0|
|PRG13|0|8192|8192|0|
|PRG14|3593|4599|8192|0|
|PRG15|7443|749|8192|0|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|

[R2](redirect/r2-menu/review.md) verified empty pass-002 complement, transfer boundaries and menu option records. Gameplay and structural leads closed, editorial refinements pending.
