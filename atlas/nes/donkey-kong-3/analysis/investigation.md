# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 001 — one disassembly pass completed
Checkpoint: [pass-001 verification](pass-001-verification.json), [portable map](../maps/pass-001.json), [generated source](../generated/pass-001/game.asm). ROM unchanged. Structural map has 69 regions, no gaps: code 10,793 bytes, data 5,607 bytes (including header), CHR image 8,192 bytes.

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Per physical 8 KiB PRG bank: bank0 code 6,951/data 1,241/unknown0; bank1 code 3,842/data4,350/unknown0. Header data16; CHR image8,192/unknown0. Coverage is separate: retained coverage pages across experiments establish at least 1,568 unique physical ROM opcode starts; includes artificial scenarios and is not full natural execution coverage.

L001 verified: reset $C000 and NMI $C08D establish startup graph under effective slots [0,1,0,1]. Three return-address dispatches at physical $011A/$019F/$20E5 require inline-data barriers. Main14, menu8, object12 handler words are supported by stack consumer plus exact neighboring boundaries and coherent downstream handlers. Initial menu5-word slice was corrected to full8 after inspecting the independently referenced routine at $C1A2. Previous partial claim remains in RPC history; no experiment replay was required.

L002 verified: naive branch traversal decodes graphic/audio parameters as code because BNE/BPL encodes unconditional paths with known flag state. Barriers at $1627-$1703, $174A-$176A, $2A6B-$2A71, $3983-$399B, $3AC4-$3B4A are justified by consumers, repeated parameter formats, and independent code boundaries. All 5,054 refined graph candidates (10,703 bytes) decoded consistently, without unofficial opcodes or overlapping instruction starts; additional menu handlers and sound-helper prefix bring code total10,793. [Code inspection](round-001/code-inspection.txt); exact requests/decodes in direct-rpc.jsonl. Classification provenance remains Static even when overlapping observed execution.

L003 superseded: state4 shortcuts skipped prerequisite state3 and corrupted rendering. Corrected state3 route patches only script cursor/round and preserves initialization. Natural blue arena, artificial yellow/grey arenas, artificial round15 and GAME OVER observed. [Scenarios](scenarios.json), [gameplay research](gameplay.md). No terminal credits claimed: booklet and local stage sentinel support looping gameplay. No arbitrary RAM sweep or unsupported PC injection.

Data inspection: reviewed references/nearby code and repeated record forms before generic classification. Specific clear consumers include nine-byte stage script, demo input-duration script, copied OAM templates and period/envelope tables. Other parameter blocks remain generic structural Data with descriptive labels; exact schema/semantics are unresolved, not unknown classification. [Large block inspection](round-001/data-inspection.txt). No data decision relies on absence of execution or export fallback.

Verification: baseline and pass-001 map validation, generation and byte-identical whole-ROM rebuild succeeded. SHA256 remains 034848e14c432a0ef4ee32fb0074d2783365d8054ce7cff507c2ff316464fc6c. Full current-source commentary/readability and final editorial audit remain pending; this is structural completion, not full workflow completion. No terminal exhaustion claim is made. [Toolkit report](toolkit-issues.md): no toolkit issues found; unknown-cause process interruption143 recovered from durable evidence.

## Round 001 redirect — localized structural counterexamples

Input pass-001/current completed commentary; exact unknown complement[]/0bytes retained. [Research](redirect/r001-platform-20261204/findings.md) and [handoff](redirect-round-001.md) document two ready corrections: L00460-byte platform interval table with23-byte erroneous Code prefix; L005five plant-X coordinates with1-byte erroneous RTI prefix. All5099 current source instructions/1111 direct controls, code boundary tails and three dispatcher tables assessed. Old L002 remains preserved; its broad claim of removed branch overreach has these localized counterexamples. No map/source mutation.24 proposed correction bytes,0 accepted this phase; no terminal incomplete/exhaustion assertion. Semantic and natural-coverage limits remain separate from structural completeness.

## Round 002 — disassembly complete; commentary next

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Independently verified R001-L004/L005 and corrected24 Code->Data bytes; zero newly classified.69 regions: Code10769/Data5631/Image8192. Physical8KiB PRG bank0 Code6928/Data1264/Unknown0; bank1 Code3841/Data4351/Unknown0; header Data16; CHR Image8192/Unknown0. Exact unknown complement[]. Static provenance retained; execution coverage lower bound1568 opcode starts unchanged, including prior artificial scenarios.

[Handoff and primary evidence](disassembly-round-002.md), [fresh verification](pass-002-verification.json), [checkpoint](../maps/pass-002.json), [source](../generated/pass-002/game.asm). Saved/validated state/current map; byte-identical=true, ROM SHA256 unchanged. Prior commentary source preserved in entirety for next commentary archive/rebase; fresh full current-source commentary and final editorial audit remain pending. Overall workflow incomplete; no terminal-exhaustion claim. No unchanged gameplay replay, toolkit/ROM edits, archive/publication or cleanup. [Toolkit report](toolkit-issues.md): no toolkit issues found; no blockers.
