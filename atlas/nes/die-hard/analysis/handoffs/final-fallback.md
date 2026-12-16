# Final record: user-directed manual fallback for residual bytes (2026-12-06)

This record is retained so the final classification can be read correctly. It is
separate from the evidence-backed classification history.

## What was authorized
The user explicitly authorized a batch-only exception: when at most 10 physical ROM
bytes remain unclassified, mark them as generic Data with unknown meaning using the
supported annotation API and Manual provenance. This is a user-directed fallback,
not an observed or statically proven data role. It overrides workspace rules requiring
further structural proof for those residual bytes only, and closes open-ended redirect
research on them.

## Exact residual (verified before the edit)
- Unknown complement of analysis/state.json at checkpoint pass-004: exactly 1 byte.
- Physical range: [{"offset": 116704, "length": 1}] = file 0x1C7E0, CPU $C7D0, fixed PRG
  16K bank 7 (8K banks [-,-,14,15]), between Code regions 738 and 739.

## Prior ambiguity (unchanged by this fallback)
Code vs data was never resolved by evidence. The byte decodes as `rts` right after an
earlier `rts`. It has no reference of any kind and was never fetched in any scenario.
It does not fit a fill or alignment pattern. Lead L2-001 proposed it as unreachable Static
code. Round 3 disassembly rejected that proposal because the constraints are symmetric
exclusions and the precedents do not transfer. Round 3 redirect found no new
discriminating evidence. No data role was proven either. Sources:
analysis/handoffs/round2-redirect.md, round3-disassembly.md, round3-redirect.md,
analysis/investigation.md (round 2/3 sections).

## Action taken
- map.annotate: region id 1056, offset 116704, length 1, kind Data, provenance Manual,
  confidence 1.0, no label; comment/evidence state the user-directed fallback.
- ROM unchanged (sha256 8afa89ff...da08). map.validate ok; state saved; maps/current.json exported.
- Checkpoint pass-005: maps/pass-005.json, generated/pass-005, analysis/pass-005-verification.json
  (ok, byte_identical true, map sha256 1a3b783ccc8b8286fb2b6589d4e61617b4a219dceeb517fea1187fa0a24ee28d).
- Commentary: the source note, review row and commentary/uncertainties.md describe the byte as generic
  Data with unknown meaning. They state it is classified only by this fallback and that code vs data
  is still unresolved (analysis/handoffs/final-commentary.md).

## How to report it
- Evidence-backed classification: 262159 / 262160 bytes (99.9996%).
- Manual fallback (user-directed, not evidence-backed): 1 byte (0x1C7E0).
- Map coverage: 262160 / 262160 bytes classified (100.00%), 0 Unknown regions.
Under goal.md, "complete" requires evidence-backed classification for every byte. This
byte does not meet that standard. Do not cite it as proven data.
