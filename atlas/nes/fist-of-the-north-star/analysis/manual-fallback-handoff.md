# Manual fallback disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Four bytes are explicit user-authorized Manual generic Data fallback, separate from the131084 prior evidence-proven bytes. Meaning remains unknown. This is a policy exception for the at-most-10 residual physical bytes, not newly established structural proof. Independent exact physical complement verification found only14934($3A56),88194($15882),117181($1C9BD),118660($1CF84), each length1 and literal$60. No other bytes were eligible or changed.

Prior review of neighbors, stack/control boundaries, direct references, pointer patterns and consumers remains preserved in [terminal rejection review](redirect/r3-singleton-review/rejection-review.md). It left independent/inert RTS versus literal separator materially ambiguous; that ambiguity remains. No specific meaning, observed execution or natural reachability is asserted. CPU aliases/effective contexts remain in annotation evidence because supported Data regions cannot hold execution views.

The configured binary accepted all four Data/Manual annotations via map.annotate; map.validate, map.save and map.export succeeded. All1281 prior region records remain exactly unchanged. Internal totals: Code15018, Data58655, Image57347, Text68. Header16 classified; all sixteen physical8KiB PRG banks8192classified/0unknown (equivalently all eight16KiB banks16384/0). Full Code/other per-bank detail and before/after hashes: [results](manual-fallback/results.json). No new runtime experiment was needed.

Authoritative fresh checkpoint: **manual-fallback-final**, [verification](manual-fallback-final-verification.json), [portable map](../maps/manual-fallback-final.json), [source](../generated/manual-fallback-final/game.asm). Validation passed and byte_identical=true. State/current/checkpoint map SHA256 `c101820eb3ef756c95bf269dbad61a753a14c4b67638f4418ef3a7f1347777a3`. Original ROM SHA256 remains `f071212ea9c60ca3123638cf18fe8a697d4087259521971b0a0f0e4592270674`.

An initial unsupported Data execution-view request was rejected before mutation; corrected annotations preserve context as evidence text. The inadvertently created earlier checkpoint named manual-fallback-accepted contains the unchanged131084/4baseline and remains preserved; it is not the accepted frontier. No toolkit defect is inferred from the expected validation rejection.

This disassembly fallback pass is complete. Current-source commentary/editorial reconciliation is for the next separate worker; none was performed here. Historical terminal/final artifacts remain preserved and require superseding coordinator conclusions. Existing two nonblocking documentation issues NES-001/NES-002 remain in [toolkit report](toolkit-issues.md); no new issue. No toolkit edits, deletion, archive, publication or commit. RPC process closed. Disk27GiB free; no scratch cleanup.
