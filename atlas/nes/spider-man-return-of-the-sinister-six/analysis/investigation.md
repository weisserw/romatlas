# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 / pass-001

No incoming lead IDs. [Map](../maps/pass-001.json), [trace routes](scenarios.json), [analysis script](class1.py), [verification](pass-001-verification.json). Static entries were investigated independently of gameplay reachability.

* Verified startup and frame system. Reset $E240 sets PPU and MMC3 registers. $C128 and $C12B are indirect through RAM $0300 and $0427. Reset writes $C000, IRQ installers store $C15E/$C183. Static-only discover_context budget 500 returned 17 candidates without exhaustion, stopping at mapper store and indirect vectors. Continued using fixed slots 14/15 under MMC3 register 6/7 selection. $E50A maps bank 12, $E517 maps bank 13. $E52D installs an even stage pair. Stage setup and intra-pair calls support $8000/$A000 views. Three instructions span adjacent physical windows.
* Verified dispatch. $DA89 indexes object state at $03C6,X into three contiguous 75-byte arrays starting at $DAD6. All bank bases paired with valid object-field handlers or shared tails, with the saved object restored at $DAAE. $C843 has 16 distinct input indices by mask using $D09A/$D0AA. Parallel scroll low/high arrays at $E544 and $E55A have matching loops writing PPU address/data. Bank 13 JMP stubs include $A009 to an audio flag routine. No overlapping instruction starts or unexplained unofficial paths in the accepted graph. Physical aliases retained in traces.
* Data review covered stage pair palettes, repeating area patterns, motion arrays, OAM tuples, FF tails, indexed tile tables, CHR extent and sound resources. Reviewed intervening indexed references, branch boundaries and dense store/call sequences. This separated bank 3 screen transfers and bank 5 text renderer from resource data. Repeated apparent JSRs at sprite X/Y grid offsets and opcode-like stage bytes lack consistent instruction flow. No original packing or full record schemas inferred. Generic roles may be refined. Per-bank counts below also in progress.
* Stage 16 shortcut superseded by finish. $C01D calls $E30E at $D9 expiration, increments $0426 when $E0 is clear and initiates victory. Direct stage 16 from B showed copyright. No further controller repetitions warranted once distinct scenes, combat, final and terminal systems sampled.
* Pending redirect, physical [0x1C48A,0x1C48B) bank 14 $C47A. Absolute JMP $C33A immediately before, no fallthrough, no literal $C47A anywhere in PRG, next $C47B indexed by $C45E for sixteen stages followed by $C48B. Single $60 could be a return stub or unrelated data. Inspect equivalent selector trees or encoded indirect/default exits and table adjacency for independent evidence. Do not infer RTS from opcode alone. No other unknown intervals.
Header (16 bytes) and each CHR bank 0–31 (8192 bytes each) are fully classified as non-code.

|PRG|Code|Data|Unknown|
|---|---:|---:|---:|
|0|0|8192|0|
|1|1745|6447|0|
|2|216|7976|0|
|3|2271|5921|0|
|4|0|8192|0|
|5|1509|6683|0|
|6|0|8192|0|
|7|976|7216|0|
|8|546|7646|0|
|9|836|7356|0|
|10|0|8192|0|
|11|1215|6977|0|
|12|2424|5768|0|
|13|3369|4823|0|
|14|6874|1317|1|
|15|1348|6844|0|

## Round 1 redirect / pass-001

[Exact complement, primary tests and rejection review](redirect/r1-palette/review.md). Fixed bank 14 $C47A remains materially ambiguous. [Results](redirect/r1-palette/results.txt) include separate RAM component and offset table findings. No pending experiment or proposal.

## Round 2 disassembly handoff / pass-002

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Complete under the explicit user batch exception. The saved internal map matched pass-001 and its entire physical complement was [[115850,1]], [115850,115851) or [0x1C48A,0x1C48B). Only that byte, fixed PRG 14 CPU $C47A, was added via map.annotate as unlabeled generic Data, Manual ID 989, confidence 0.5. Meaning unknown. The [prior review](redirect/r1-palette/review.md) could not distinguish a possible RTS from data. The exception supplies authorization only, with no new structural or reachability evidence. All 988 prior regions unchanged. No new research, gameplay, or [lead](leads.json) activity.

23,329 code and 369,903 non-code. Header 16/16 and each CHR bank 0–31 8192/8192 classified as non-code. PRG counts from saved state follow.

|PRG|Code|Data|Unknown|
|---|---:|---:|---:|
|0|0|8192|0|
|1|1745|6447|0|
|2|216|7976|0|
|3|2271|5921|0|
|4|0|8192|0|
|5|1509|6683|0|
|6|0|8192|0|
|7|976|7216|0|
|8|546|7646|0|
|9|836|7356|0|
|10|0|8192|0|
|11|1215|6977|0|
|12|2424|5768|0|
|13|3369|4823|0|
|14|6874|1318|0|
|15|1348|6844|0|

map.validate, save and export succeeded. Internal state and current map match [pass-002](../maps/pass-002.json). [Checkpoint verification](pass-002-verification.json) confirmed a byte-identical [rebuild](../generated/pass-002/game.asm) and unchanged input hash. Next phase should refresh commentary and audit against pass-002 while preserving the uncertainty. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
