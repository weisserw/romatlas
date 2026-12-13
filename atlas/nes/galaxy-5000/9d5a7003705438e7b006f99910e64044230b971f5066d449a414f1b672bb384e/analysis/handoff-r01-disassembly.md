# Round01 disassembly handoff — incomplete
ROM classification: 75.21% (197160 / 262160 bytes classified; 65000 bytes unknown).

## Round01 disassembly pass finished — incomplete ROM
ROM classification: 75.21% (197160 / 262160 bytes classified; 65000 bytes unknown).

Internal map final region count 1168; classified Code 19986, other structural Data/Image 177174; Observed provenance bytes 15033, Static bytes 182127. All classified regions carry evidence. Distinct physical ROM opcode starts 7828; coverage address/context keys 13173; unique contextual roots 14663; aggregate_dropped 0. Trace detail capacity zero intentionally drops detail; execution coverage is separate from classification. Snapshots/replay can rewind cycles; aggregates preserve historical branches, including artificial ones.

|PRG 8 KiB bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|1710|0|1710|6482|
|1|0|0|0|8192|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|1453|0|1453|6739|
|7|0|0|0|8192|
|8|3583|0|3583|4609|
|9|5146|0|5146|3046|
|10|0|0|0|8192|
|11|364|0|364|7828|
|12|1288|0|1288|6904|
|13|4394|0|4394|3798|
|14|0|8192|8192|0|
|15|2048|5126|7174|1018|

Header: 16 bytes Data; CHR 8 KiB banks 0–15 each have 8192 Image bytes classified and 0 unknown (total 131072). Counts use physical file offsets including header; no Unknown or raw fallback counts. Machine-readable classification-counts.json and exact unknown-complement.json under analysis/r01.

Final map analysis/state.json / maps/current.json validated; verified checkpoint maps/r01-disassembly-final.json, generated/r01-disassembly-final, analysis/r01-disassembly-final-verification.json byte_identical true. Input SHA256 unchanged. Baseline and interim checkpoints retained.

Gameplay: natural startup / 1 Player / Alpha controls / Mercury track; artificial supported debug selector, Neptune 4 and Pluto 4 tracks, accepted player finish status, postrace purchase / fireball ship, final alien narrative. ending-confirmed.png explicitly CHEATERS NEVER PROSPER after ending-shortcut.png YOU ARE PRETTY GOOD FOR A HUMAN. Cheat-associated ending variant visited; full credits/high-score clean ending not claimed. RAM score/text patch happened after ending entry; do not attribute transition to it. Exact routes, budgets, releases, snapshots and limits in analysis/scenarios.json and gameplay.md.

Ready for commentary then redirect. Productive static / normal gameplay gains captured; residual sound dispatch/scripts, selector/table formats and unvisited distinct midgame/high-score ending contract require targeted research. This is an easy-gain handoff, not terminal exhaustion. Lead R01-L1 superseded; L2/L3/L4/L6 verified; L5 rejected; R1/R2 research. Do not repeat failed 04C5 finish hypothesis.

Toolkit: 1 confirmed input documentation/API usability issue, NES-R01-01; nonblocking buttons-array workaround. See analysis/toolkit-issues.md; no toolkit edits. Disk 24 GiB free, r01 evidence 200 MiB, scratch 4 KiB; no cleanup performed.

Evidence links: [final verification](r01-disassembly-final-verification.json), [counts](r01/classification-counts.json), [unknown complement](r01/unknown-complement.json), [scenarios](scenarios.json), [lead ledger](leads.json), [toolkit issues](toolkit-issues.md), [ending](r01/ending-confirmed.png), [ending snapshot](r01/ending-confirmed.json), [late static candidates](r01/late-candidates.json), [final observed contexts](r01/ending-observed-contexts.json), [pattern data review](r01/patterned-data-review.json), [packed stream review](r01/sample-pattern-review.json).

Live server status: Python interactive PTY session 37066 holds configured `python3 run.py serve` subprocess; prompt idle, tracing disabled, map saved and validated. All RPC helpers are in `analysis/r01/helpers.py`; `rpc` writes JSON-RPC to `p.stdin` and reads one reply from `p.stdout`. The attempted Unix-socket bridge `bridge.py` failed with sandbox PermissionError before binding and is not active. Subsequent workers may reuse PTY if supported, or start a fresh serve, map.load state, emulator.start, then snapshot.import a cited durable local snapshot and reassert complete `buttons` arrays. Named snapshots alone are not persistent. No further phase writes remain.
