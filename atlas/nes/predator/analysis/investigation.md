# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural pass complete subject to independent review. 41963 code bytes, 220197 non-code bytes including 16-byte header and 16 CHR pages of 8192 bytes each, all classified with zero unknown per page. Evidence accompanies all 1098 regions. Source commentary and editorial review pending.

|8 KiB PRG|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|7881|311|8192|0|
|7|3320|4872|8192|0|
|8|2794|5398|8192|0|
|9|212|7980|8192|0|
|10|1916|6276|8192|0|
|11|498|7694|8192|0|
|12|7874|318|8192|0|
|13|4374|3818|8192|0|
|14|7655|537|8192|0|
|15|5439|2753|8192|0|

No input leads. Restored empty initial store. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) verified byte identical. Internal map.validate OK, saved and exported. Validated [pass-001 map](../maps/pass-001.json), SHA256 a366b7ef9df6843f7176dc6f330692640242e3803c09ed5ad7a2cdcbcef8114c. [Generated source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) include ordinary jungle play and artificial stages 3, 4, 30, Big Mode 6 boss and ending scene. Across retained trace windows 7540 unique physical instruction starts, 16045 instruction bytes including 7556 naturally fetched instruction bytes. Map Observed count 16041 bytes because alternate starts inside canonical static instructions remain documented separately. Untraced fast-forward frames excluded. Static code and data inference details in [investigation](investigation.md), [control traversal](d1/build.py), [entry contracts](d1/extend.py) and [mapping](d1/map.py). Scripts reconstruct from initial empty map only. Next phase should use map.load on saved state, preserve alternate controller entries and audit classifications alongside full commentary. No proof of natural completion or hardware compatibility.

### Structural basis and limits

Physical intervals below are half open. MMC1 control $1E at E150 fixes the high pair 14/15. E180 shifts A to $FFFF, selecting low pairs 2A/2A+1. Initial [0,1,14,15] reset SEI/CLD/TXS at C000 and NMI register saves through RTI at C643 support discovery. IRQ FEFE names FF bytes, excluded. Early vector survey including the IRQ hypothesis was discarded. Static discover_context (budget 5000, 1000 candidates returned in combined review, no diagnostics on that page) is only a cross-check. Local bounded traversal decodes unique starts, follows branches and absolute calls with fixed or same-page contracts, skips indirect jumps and cross-window guesses, and excludes F3A7 inline payloads. E180 and other serial writes execute from fixed space or end the local routine. For static fixed views only high slots are asserted. Observed views use first supporting trace context, additional contexts retained in d1/*.json. No aggregate loss, detail intentionally discarded.

- Pairs 0/1 through 4/5 are stage banks. Thirty records occupy file 1FA8C..1FE8A. Each is 27 + 4 × (1 + byte 0) bytes. Byte 3 partitions the records into three groups of ten. E1DC copies it to $05DD, C727 vicinity switches to the selected pair for F281. Page words after +27 and shared BC00 area agree with the dense tile and attribute grid, FF and FE delimiters, repeated objects and common trailer. No contrary instruction flow. CHR Image denotes pattern storage including unused slots, with no reachability claim.
- Pair 6/7 Big Mode and 8/9 scene entries are selected explicitly in C418/C47A and C782/C795. 8F99 doubles boss ID and pushes return minus one before indirect JMP. B05D wave words index records containing 80 00 through 80 06, matching seven handlers and the $0391 selector. The final handler at file D4A7 is observed in boss.json. The 29-word 9E6C behavior directory is indexed by actor slots, and targets share sprite writes, $0397 array access, balanced returns and helper calls. Scene commands via 83CB use analogous stacked continuation. Inline pushes before JMP via FFD8/FFDA support static resume points 88BC, 8A31 and 8A82. MMC1 helpers at B800 onwards repeat serial store contracts in both banks.
- Controller routine pair at file F2E0 and 12218 has bytes A9 17 AE A9 16. Fall-through loads $17 then consumes A9 16 as LDX operand. Taken BEQ enters LDA #$16 at F2E3 or 1221B as confirmed in bigfe9d.json and boot.json. Both converge on STA $01 with high byte $40 to read controller. Canonical assembly shows fall-through, alternate opcode bytes retained in comments and side evidence. No invented execution on the first path.
- Pair 10/11 selected by F4CD/F4E1/F529 contains the $4000 audio writer, descending periods and channel streams. Preserve file 1702E..17057, 17114..1728A, 17296..172E9 as static actor code fragments. The first starts on BD after final short effect stream double zero and matches the last palette load, paired $015C/$0160 writes, actor state changes and SEC/RTS around 1B06A. Following ramp ends FE. The latter fragments match instruction boundaries in pair 12/13 at +403A with systematically relocated internal calls, branches, collision dimensions and $05E4-based slot access. Earlier call destinations in the sound payload are unsupported and excluded. The block 172E9..17B6D is identical to 1B323..1BBA7, combining movement, mirrored tile groups and fade lists. Data regions currently include the first 52 uniform FF tail bytes with the palette blocks. Their precise fill purpose is unresolved.
- Pair 12/13 game core selected at E150. 885E dispatches $07BA through 26 words from 890A to next routine. Targets use shared player motion, collision and action contracts. Five secondary handlers address the $07BD projectile fields via 8A51 directory. Fixed-bank D439 action vectors and EE79 hit-test directory lead to matching $0522 slot and carry-return calculations, CB01 item table to sibling pickup handlers. Additional static roots in extend.py include register-preserving $037F helper, corresponding collision helpers, selected indirect continuations, C58C lives accessor and F511 sound flag setter. None imply a natural caller. Small data gaps reviewed against neighboring paths and indexed references in map evidence. Numeric and color groups remain broadly classified where individual schemas are uncertain.
- No unsupported ranges known. The case for structural role is stronger than for exact original table organization or feature usage. Preserve pending commentary review separately. [Gameplay](gameplay.md), [scenarios](scenarios.json), [boss log](d1/boss.log), [direct](d1/direct.log), [late](d1/late.log), [stage script](d1/probe.log). Disk at handoff 21 GiB free, local d1 evidence about 25 MiB.
