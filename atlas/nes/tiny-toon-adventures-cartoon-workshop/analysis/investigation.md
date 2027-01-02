# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## D1 · incomplete · pass-001

Baseline verified once ([report](baseline-verification.json)). Started from empty internal map. No incoming leads. [Checkpoint](pass-001-verification.json) validated after map.validate, save and export. [Frozen map](../maps/pass-001.json) SHA256 e5e46aabd911e1e23b219bce4d0a586efafbb369a009ee3a59c91299da4ffe31. [Assembly](../generated/pass-001/game.asm) verified byte-identical to input 069347e7306b9ddb42164d8abe58fc0669eba21b3f00461fc3e0ffd31253e26e. Commentary and editorial review outstanding. [Toolkit issues](toolkit-issues.md) has one confirmed input validation bug NES-001, no blockers, no suspected bugs or missing features.

### Evidence

[Game research](gameplay.md), [scenario checklist](scenarios.json), [routes](d1/routes.jsonl) and matching PNG files under d1 document startup, demo and end title, interactive composition, scene change and hidden credits. Traced files boot, edit, accept, secret (.json.gz in d1) retain contextual roots including physical aliases and hit counts. Only secret was artificial. Zero detail capacity intentionally drops selected detail, zero aggregate losses in all retained windows. Initial 180-frame trace timed out at frame 87 with 4851 unique starts and 0 aggregate losses. That interrupted probe (first.png) is excluded, replaced with reproducible short windows. Frame stepping caps at 30M operations and 30 seconds per step. Reassert complete buttons after restore. Earlier attempts through readpad were neutral due to NES-001. The 6-frame pad test confirms $0670=10, title secret produces $06B0=04 both ways.

[Traversal](d1/flow.py) and [annotation decisions](d1/classify.py) are evidence scripts for the initial empty state only. Do not reapply atop saved regions. Physical offsets include header. Validated LE vectors at 2000A with analysis.pointers and disassembly. Context discovery returned 20 reset, 54 NMI and 9 IRQ candidates, all matching the final instruction lengths (d1/vector-*.json, no diagnostics or exhausted budgets). Reset initializes PPU, IRQ and mapper from E371. Runtime mode uses [14, variable, 10, 15], observed contexts preserved for selected views, switch slot unknown in general fixed code. Reset view [0,1,14,15]. Bank selection via E714+4n and E768+4n takes #35+n (low four bits effective), writes $8001 and stacks a restoration handler. E75B/E7B1 bypass switching. The 169 consecutive JSR/JMP veneers at E7B9–EBAE supply specific destination contexts, resolving the otherwise unknown A000-window jumps in the static diagnostic list. Repeated JMP Reset at linked bank starts, some after resource prefixes, supports the common reset trampoline role. Statically supported view does not assert natural entry.

Code delineation follows joint constraints of branch and call closure, repeated F443 software-frame setup, inline argument semantics (EFC4 destination, F02B cleanup, F3B2 counted cases, F403 dense cases), valid target alignment and return contracts. The 573 inline fields are data barriers. E223 selects return words for PHA/RTS IRQ dispatch at E707, E23C installs direct continuations at $07E3, including E222 RTS. Alternate widths in F51C, F531, F57B and F5AF families use BIT to skip two-byte immediate loads at +1. Physical 1AAA7 similarly skips A9 80. Canonical linear representation retains BIT and alternate entry context logs. No opcode-start assertion for embedded alternate operands in the primary map. D854 follows DEY/BNE so BEQ always exits before the two nine-byte records.

Additional static roots in flow.py occupy bounded gaps and implement coherent local contracts. D750–D7BB masks $6A/$D1 and manipulates PPU shadow and software arguments. F149/F165/F477 gate APU writes with driver state and rejoin driver paths. 18E78 searches a terminated glyph list and prepares PPU transfer records. 1AE74–1AE81 are complementary bit toggles and 1AF34 widens $07E8 to $0A/B. 1B4E5 compares memory, 1B80C/1B854/1BA9D unpack arguments into shared worker paths. 1C51B and 1CB88 feed existing routines. 1DDBE and 1DE91 write PPU address/data pairs with row wrapping. 1E0xx–1E1xx form the timed raster chain, 1E4D7 toggles NMI, 1E660 starts CHR setup. F003, F051, F0E8, F1CE, F317, F4D8, F4FD and F5AB are fixed runtime helpers with paired stack, arithmetic and pointer contracts. Do not infer unused status.

Non-code checks included indexed references, raw motif and boundary inspection, disassembly of neighbors, cross-bank repeated command records and absence of conflicting flow. Packed low PRG runs span seams through B80F, including offset arrays, repeated high-bit run/literal packets, increasing tile codes and coordinate triples, long FF suffix and bank trailer. Comparable repeated sound-like command sequences flank the bank 7 APU routines and fill 152D3 and 1F664 onward with mixed tables. No claim of a single schema. Header defines PPU pattern backing. Remaining text and data roles are described per interval. Generic roles do not imply a proven resource type.

### Redirect questions

No incoming lead IDs. First-pass structural investigation leaves nine local ambiguities. 11F1C duplicates the preceding JMP A566 immediately before another branch target. 1DB25 decodes as BEQ 9B36 just after JMP 9B36 in bank 14. Both have apparent matching flow but no independent predecessor yet. Check repeated compiler tail patterns and predecessor contracts before accepting redundant instructions. The other seven bytes are lone 60s at return or jump boundaries, including 1605F just after the high nibble table. Correlate the F443 and compiler epilogue conventions, switch/default handling, RTS dispatch targets and non-code alternatives. A bare RTS or label-like value cannot decide these. Static code generation reasoning is a useful next step, since ordinary input exploration has reached the major distinct editor systems and the remaining ambiguities appear to follow transfers. Recheck indexing and operand overlap at residuals. No terminal exhaustion claim.

Evidence windows yielded 1270 new starts on boot, 3583 additional in the demo, 2201 additional during scene confirmation, then 476 additional during the patched credits transition. The full end-state screen tests trace only the four named windows. Untraced frames support UI observations alone. After 64 in-memory snapshots the final four outputs were captured by replay from existing branches without saving new snapshots.
ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).
Counts include all physical storage. Non-code includes header, text and CHR.

|Unit|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|0|8192|8192|0|
|PRG 01|0|8192|8192|0|
|PRG 02|0|8192|8192|0|
|PRG 03|0|8192|8192|0|
|PRG 04|0|8192|8192|0|
|PRG 05|980|7212|8192|0|
|PRG 06|4920|3272|8192|0|
|PRG 07|2829|5363|8192|0|
|PRG 08|7649|539|8188|4|
|PRG 09|7255|936|8191|1|
|PRG 10|3|8189|8192|0|
|PRG 11|7363|828|8191|1|
|PRG 12|6032|2159|8191|1|
|PRG 13|6766|1426|8192|0|
|PRG 14|7286|904|8190|2|
|PRG 15|5104|3085|8189|3|
|CHR 00|0|8192|8192|0|
|CHR 01|0|8192|8192|0|
|CHR 02|0|8192|8192|0|
|CHR 03|0|8192|8192|0|
|CHR 04|0|8192|8192|0|
|CHR 05|0|8192|8192|0|
|CHR 06|0|8192|8192|0|
|CHR 07|0|8192|8192|0|
|CHR 08|0|8192|8192|0|
|CHR 09|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|Total|56187|205961|262148|12|

Residual physical offsets inclusive in hex: 11F1C–11F1E, 11F65–11F65, 122C5–122C5, 1605F–1605F, 197CB–197CB, 1DB25–1DB26, 1E532–1E532, 1ECAF–1ECAF, 1F656–1F656

All 2287 regions carry evidence. 55 have labels before commentary.
Accepted physical opcode starts in the four retained windows total 7530 with 7054 in natural windows. Execution coverage includes alternate entries at 1F52D and 1F530 embedded in static BIT instructions.
Canonical observed code bytes 15450

## R1 · pass-001

[Attempt and rejection review](redirect/r1-exits/handoff.md). Exact unresolved complement unchanged, nine Static code bytes proposed in six leads, three isolated bytes blocked. Structural comparisons, references, stack checks and audio findings preserved. No map changes.

## Round 2 · disassembly complete · ROM incomplete · pass-001 → pass-002

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

[Handoff and evidence](d2/handoff.md), [independent checks](d2/results.txt), [lead ledger](leads.json), [map validation](d2/applied.txt), [checkpoint](pass-002-verification.json). All prior records preserved. Byte-identical rebuild, map SHA256 37ef3d25249e6fac21e515df0d7d48d8a1a43528a5d5c040033907f76c54f92b. Verified R1-toolbar, R1-playback, R1-driver, R1-repoll, R1-full-oam, R1-pad-exit as nine Static code bytes from frame exits, matched jump targets, flag and branch boundaries. No new IDs. R1-film 1605F, R1-sound 197CB and R1-copy 1ECAF remain blocked. Individual 60s between complete objects lack independent exit or data constraints. No replay or edits to RAM. Reused [D1 routes](scenarios.json) through editor, demo end and staff roll. No further productive gameplay lead. Execution unchanged at 7530 observed starts, 7054 natural, 15450 canonical observed code bytes. All 2293 regions have evidence, 55 labels. Full C2 review pending. [Toolkit issues](toolkit-issues.md) has one confirmed bug NES-001 with workaround, no suspected bugs, missing features or blockers.

|Unit|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|0|8192|8192|0|
|PRG 01|0|8192|8192|0|
|PRG 02|0|8192|8192|0|
|PRG 03|0|8192|8192|0|
|PRG 04|0|8192|8192|0|
|PRG 05|980|7212|8192|0|
|PRG 06|4920|3272|8192|0|
|PRG 07|2829|5363|8192|0|
|PRG 08|7653|539|8192|0|
|PRG 09|7256|936|8192|0|
|PRG 10|3|8189|8192|0|
|PRG 11|7363|828|8191|1|
|PRG 12|6032|2159|8191|1|
|PRG 13|6766|1426|8192|0|
|PRG 14|7288|904|8192|0|
|PRG 15|5106|3085|8191|1|
|CHR 00|0|8192|8192|0|
|CHR 01|0|8192|8192|0|
|CHR 02|0|8192|8192|0|
|CHR 03|0|8192|8192|0|
|CHR 04|0|8192|8192|0|
|CHR 05|0|8192|8192|0|
|CHR 06|0|8192|8192|0|
|CHR 07|0|8192|8192|0|
|CHR 08|0|8192|8192|0|
|CHR 09|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|Total|56196|205961|262157|3|

## Round 3 · disassembly complete under user exception · pass-002 → pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Handoff](d3/handoff.md), [API results](d3/applied.txt), [verification](pass-003-verification.json). The user authorized a structural proof exception only for the exact rechecked physical complement [[90207,1],[104395,1],[126127,1]] including header. R1-film $1605F after the nibble table, R1-sound $197CB before the framed hook and R1-copy $1ECAF before the bank table each contain $60. [R2](redirect/r2-joins/handoff.md) could not distinguish a separate RTS from a separator. The original [lead hypotheses](leads.json) remain unproven. Each byte is now generic Data of unknown meaning with Manual provenance by authorization alone. No new leads, research or gameplay. Execution evidence unchanged. All prior regions preserved. Store and portable map validated, pass-003 byte-identical. Map SHA256 28fe05c72b0280560fb0d0936d802bb28e610b7bcfefc6946a4072b356a65dce. Commentary review pending. [Toolkit report](toolkit-issues.md) retains one confirmed NES-001 with workaround, no suspected bugs, missing features or blockers. No new findings.

|Physical bank|Code|Data including Manual|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 00|0|8192|8192|0|
|PRG 01|0|8192|8192|0|
|PRG 02|0|8192|8192|0|
|PRG 03|0|8192|8192|0|
|PRG 04|0|8192|8192|0|
|PRG 05|980|7212|8192|0|
|PRG 06|4920|3272|8192|0|
|PRG 07|2829|5363|8192|0|
|PRG 08|7653|539|8192|0|
|PRG 09|7256|936|8192|0|
|PRG 10|3|8189|8192|0|
|PRG 11|7363|829|8192|0|
|PRG 12|6032|2160|8192|0|
|PRG 13|6766|1426|8192|0|
|PRG 14|7288|904|8192|0|
|PRG 15|5106|3086|8192|0|
|CHR 00|0|8192|8192|0|
|CHR 01|0|8192|8192|0|
|CHR 02|0|8192|8192|0|
|CHR 03|0|8192|8192|0|
|CHR 04|0|8192|8192|0|
|CHR 05|0|8192|8192|0|
|CHR 06|0|8192|8192|0|
|CHR 07|0|8192|8192|0|
|CHR 08|0|8192|8192|0|
|CHR 09|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|
|Total|56196|205964|262160|0|
