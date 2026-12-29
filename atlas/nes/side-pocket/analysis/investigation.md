# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001 result

ROM classification: 100.00% (131083 / 131088 bytes classified; 5 bytes unknown).

|8 KiB bank|Code|Data incl. header|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|Header|0|16|16|0|0|
|0|0|8192|8192|0|0|
|1|0|8192|8192|0|0|
|2|0|8192|8192|0|0|
|3|0|8192|8192|0|0|
|4|632|7560|8192|0|272|
|5|2918|5272|8190|2|1336|
|6|6638|1554|8192|0|183|
|7|281|7911|8192|0|78|
|8|7811|381|8192|0|1833|
|9|225|7967|8192|0|21|
|10|4865|3327|8192|0|2165|
|11|6235|1956|8191|1|626|
|12|0|8192|8192|0|0|
|13|0|8192|8192|0|0|
|14|4558|3633|8191|1|360|
|15|5562|2629|8191|1|600|
|Total|39725|91358|131083|5|7474|

877 internal regions with evidence. 3565 observed opcode locations include 2896 from ordinary routes (6079 bytes) and 669 additional from artificial routes. Observed totals count whole decoded instructions at accepted fetches. Editorial review pending.

Residual physical intervals (inclusive) 0A6C2–0A6C3, 16814–16814, 1CE9D–1CE9D, 1E292–1E292.

No incoming leads. [Discovery](d1/discovery.log) and [gameplay checklist](scenarios.json) support this pass. Internal validation and export succeeded. The [checkpoint](../maps/pass-001.json) validated and [verified byte-identical](pass-001-verification.json) with [local assembly](../generated/pass-001/game.asm). Incomplete. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Entry ledger and scope

[Decoder traversal](d1/flow.py) and [instruction ledger](d1/flow.tsv) use file offset, 16 KiB page, CPU address, size and mnemonic. Page i below 7 gives slots [2i,2i+1,14,15]. Fixed code uses [null,null,14,15] and retains concrete samples in scenario JSON. [Static discovery](d1/discovery.log) used 30000 visits per page, no observed merge, no exhaustion. Decoder extension follows both branch arms, JSR continuations and explicit transfer targets. Mapped reset $CDF9 matches initial PC. $CE70 saves registers and mapper context before bank 2 NMI service and restores before RTI. Hardware IRQ vector also points at reset. No claim of an IRQ fetch.

The stable service ABI is explicit in $CE52 and $D086 onward. Push $043A, install immediate page i into shadow and $C000+i, call 3-byte JMP slots in $BFxx then restore through $C000,Y. Exception sites reported as low by flow.py were checked directly. $D096/$D0BC/$D711 use pages 2/3/5 after reloading A. $CE7F uses page 2 selected at $CE79. No absolute mapper writes within switched code. Fixed $FD40..$FE1A and $FFA2..$FFDE contain repeated 3-byte services interrupted by uniform gaps. Bodies are supported by RAM, stack and register contracts, not just target values. Page 4 $821C and page 5 $AC43 indirect dispatch use indexed word pairs via $0358. The six ball-state slots follow a bounded bit scan, and the shot handlers share phase flags and common exits. No general assertion that every slot runs. $9418 in page 4 and $9EBF in page 5 cannot fall through given the immediately preceding zero load and complementary carry split respectively. Unconstrained traversal produced a BRK and overlapping BPLs in the former and unofficial decoding in the latter. Indexed reads corroborate the data barriers.

[Additional structural roots](d1/extras.py), all hex CPU addresses, unproven natural use unless independently sampled.

* Page 2 — 810D duplicates CE9C frame handshake, 81A8 waits for $0A change using shadow $0B, 8257 wraps PPU latch flush 8138 after exactly 16 direction constants. A6AA tests the same $0687,X channel bits as A6C0 and returns comparison flags. A6B4 writes the channel value $F0 and returns as at A6DB. BF52 reloads caller scratch $50 for BF54's Y setup, matching D086/D094.
* Page 3 — 946B tests $9D as at 9445, branches to 9417 INY feeding the same Y-indexed scan as 942A, else joins 946F. 997C/998B/9990 load delay constants into A and jump to 9949 as adjacent wrappers do. 9A22 gates into 9A2D or decrements $82 and joins the same 9AF2 exit as 9A1F.
* Page 4 — 852F and 88E1 loop over $A6 and use the same indexed ball slots as nearby collision code. 854D duplicates 852A's clear before RTS. 91E4 sets $D2 and takes velocity components from $024D/$0258,X. 9347 exchanges X and Y roles from 933A in selecting $0483. 93FA compares $6F/$62 and joins the collision branch or paired 9432/9447 helpers. 9788 prepares the adjacent 9725 delay routine. 9E20 supplies $51 to 9E24, 9E5D and 9E9F add half a turn then rejoin mirrored paths. 9EFB walks $0200 against $3F and clears velocity. Static contracts survive the absence of demonstrated callers.
* Page 5 — A64C alternative comparison calls fixed service FDBB and merges at A653. A98E copies cue coordinates, flags and quantized angle to $0420 onward and is also called by the ACC9 path. AC56 and peers have direct shot-state consumers, including A68D then A753 quantization and AB70 sound selection. Fixed spare JMP slots follow the surrounding alignment and target wrappers or coherent short cue-state routines.

[Region plan](d1/plan.py) combines references, repeated record layouts, neighboring instruction endpoints and uniform patterns. [Gap survey](d1/survey.py) tested long official-looking subsequences and nearby operands, including PRG 0–3 tile uploads, page 2 note streams and page 4 stepped arrays. Pattern runs with occasional opcode-like bytes lacked competing coherent operation or entry evidence. Generic Data means only non-code where exact fields are unclear. Page 2 palette groups are validated across all LE pointers with one four-byte interstice. Page 3 screen tails use $8000's control-byte expansion. Fixed $C000 data intentionally includes bank select values and DMC overlap. [Application](d1/apply.py) used map.annotate on empty initial state. Do not rerun first-pass writers on the live map.

### Reproducibility and lead outcomes

[Checklist](scenarios.json) uses d1/NAME.sav as post-route snapshot, .png frame, .ram internal memory, .json state, coverage, contexts and counters. Base null starts fresh. Restore base before a branch, clear traces, apply register edit after completing one operation if mid-instruction (neutral input), then RAM values, all numeric fields decimal. [Driver](d1/play.py) sets full input every token, frames then comma-separated held buttons, leading 2 selects port two, no button releases all. Frame steps bounded by 30M ticks and 120 s each. Last frame sampled with Instruction tracing, mode and p1 also traced the 1-frame Start token where applicable. Initial continuous 140/150-frame neutral tracing timed out at 120 s each and contributed no evidence. Capacity zero intentionally discards details. All recorded aggregate drops zero. Do not infer edges across disabled trace intervals. [Report checks](d1/report.py) compared every observed address and context with physical decoding and internal-map coverage.

Artificial class starts alter $047F during the intro before setup. From next, active service D4ED has saved bank 0 at $01FB, return D971 at $01FC/D, enclosing D8E2 at $01FE/F. SP FA and PC D4FC restore bank and unwind to D93B after changing return low byte to 3A. With class 3, rating 2, score 71, the ordinary D956 test loops to D906 and initializes champion presentation, then B5D8. For loss, replace low byte with 88 to resume D989 with $84 bit 3 set and zero turns. For victory, takehit contains B3A5 at $01F7/8 and page 5 active. SP F6 and PC B6E8 with $84 bit 4 set model a successful trick after B6E5. B3A6 accepts the result and B590 increments class to four. Screens and sampled opcodes verify subsequent behavior only. All frame and opcode evidence after the first edit is artificial.

No incoming lead IDs. First-pass goals verified for all classes and both terminal results. Training menu and player banking alternatives gave limited additional evidence, no need to grind full matches. Remaining opportunities are structural. At page 2 $A6B2 AND #2 loses both result and flags to LDA #$30. The adjacent valid channel setter alone does not resolve this prefix. Page 5 $A804 and fixed $E282 are isolated second RTS bytes. $E283 starts a directional lookup like $9AF3 in page 3, so test any earlier table origin separately. $CE8D is a second RTI but the IRQ vector uses $CDF9. Redirect should check non-obvious entries, duplicated layouts, short-circuit return contracts and competing padding or data interpretations using these exact boundaries. Legal decoding, absence of fetches and artificial entry alone do not discriminate. No terminal exhaustion asserted.

Boundary detail for champ/over — the single operation from next ended at CPU cycle 30880124, PC $CE71, SP $F0 after interrupt entry, with pair 10/11 still mapped. Raising SP to $FA also discards this partial NMI frame. This skips work on that frame and does not prove normal NMI timing. The takehit boundary was already at $CE9C, SP $F2.

## Round 2 · pass-002

[Manual exceptions and prior ambiguities](fallback.md) cover the five remaining bytes by user authorization. R1-01 through R1-04 remain structurally blocked. No new tests or execution. [Verification](pass-002-verification.json) passed byte-identically.

|8 KiB bank|Code|Supported non-code|Manual Data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|0|0|8192|0|8192|0|
|1|0|8192|0|8192|0|
|2|0|8192|0|8192|0|
|3|0|8192|0|8192|0|
|4|632|7560|0|8192|0|
|5|2918|5272|2|8192|0|
|6|6638|1554|0|8192|0|
|7|281|7911|0|8192|0|
|8|7811|381|0|8192|0|
|9|225|7967|0|8192|0|
|10|4865|3327|0|8192|0|
|11|6235|1956|1|8192|0|
|12|0|8192|0|8192|0|
|13|0|8192|0|8192|0|
|14|4558|3633|1|8192|0|
|15|5562|2629|1|8192|0|
|Total|39725|91358|5|131088|0|
