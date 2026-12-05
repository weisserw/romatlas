# Terminal handoff — classification incomplete

The coordinator workflow is complete after eight sequential disassembly,
commentary and redirect rounds, followed by final editorial acceptance. ROM
classification is **incomplete**, not blocked and not whole-ROM complete.

ROM classification: 99.99% (262145 / 262160 bytes classified; 15 bytes unknown).
The rounded percentage does not remove the residuals:

| Physical interval | Bytes | Effective PRG banks / CPU address |
|---|---:|---|
| `AAF9..AAFA` | 1 | `[4,5,14,15]`, `$AAE9` |
| `1002B..1002E` | 3 | `[8,9,14,15]`, `$801B` |
| `14018..14020` | 8 | `[10,11,14,15]`, `$8008` (six vector-shaped bytes and two separately reviewed zeros) |
| `1C84F..1C852` | 3 | fixed `[null,null,14,15]`, `$C83F` |

The coordinator inspected and accepted the primary stopping rationale in
[coordinator-rejection-review.md](coordinator-rejection-review.md), including the
[worker rejection review](redirect/attempt-008/rejection-review.md), decisive
source/byte evidence and competing interpretations. No ready lead or concrete
discriminating next method remains on those premises. Prior corrections and all
investigation history are preserved. New evidence or a justified changed method
can resume the analysis; unchanged planning or forced-opcode execution is not a
reason to restart it automatically.

Final structural checkpoint: `maps/pass-008-complete.json`, equal to
`maps/current.json`, SHA-256
`4568997ecc752bd8d324802ccb9cb9cdf84bf8e807d41e7ba371ab511009ace5`.
[Checkpoint verification](pass-008-complete-verification.json) validates the map
and byte-identical rebuild. Internal state remains in `analysis/state.json`.
Exact classified/unknown counts and bank totals are in
[round8 classification](round8/disassembly/classification.json) and its
[unknown complement](round8/disassembly/unknown-complement.json).

Readable source and local assets are in `commentary/source/`; the refreshed
reading copy is `commentary/reading-after.asm`. Full current-source readability
and final editorial acceptance are complete, separately from classification.
The [final editorial handoff](final-editorial/handoff.md) and
`commentary/editorial-audit.md` explain the concrete prose, unit-inventory and
anchor corrections. `commentary/audit.json` reports 1546 reviewed scaffold entries,
1556 reviewed unit records, editorial acceptance and a fresh byte-identical rebuild.
Unit records include exact continuation fragments and are not a claim of 1556
independent high-level routines. Unresolved meanings and natural reachability
remain explicit in source and `commentary/uncertainties.md`.

[Scenarios](scenarios.json) preserve deterministic bounded routes, RAM patches,
snapshots and selected evidence for representative castle/village/interior/bonus
mechanics, later castles, transformations, map and congratulations ending. Artificial
prerequisites and observed execution remain distinct from natural reachability.
No full hardware or game compatibility claim follows.

[Toolkit report](toolkit-issues.md): NES-001 records a confirmed documentation
discrepancy with an associated suspected validation defect; the full-held-button
array workaround works, with no blocker. No toolkit modifications were made.

`archive-options.json` explicitly selects final documents and preserved historical
results, and omits only duplicated historical phase instructions. The complete
Markdown accounting and contract identity are in
[archive-document-selection.json](archive-document-selection.json). The current
artifact/requirements audit is [current-audit.json](current-audit.json).

All ROM, restored source, assets, internal state and evidence remain local.
No archive execution, cleanup/deletion, publication or background preparation
process is authorized or performed. Only the supported ROM-free portable map is a
sharing deliverable; internal state and readable source are local artifacts.
