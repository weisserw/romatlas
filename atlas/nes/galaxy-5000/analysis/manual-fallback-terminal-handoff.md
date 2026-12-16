# Final handoff after authorized Manual fallback

This is the current terminal handoff; the earlier terminal-incomplete handoff and
all prior phase results remain preserved as historical evidence. The requested
recovery workflow is complete. No required acceptance work or known blocker remains.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This is full annotation coverage under the explicit user exception: **262155 bytes
retain prior evidence-backed classification; five bytes are user-directed Manual
generic Data assertions with unknown meaning, not proven data roles**. Ordinary
structural code-versus-data ambiguity remains unresolved for those five bytes.

| Physical offset | Length | Prior ambiguity |
|---:|---:|---|
| 3087 ($000C0F) | 1 | TYA versus scalar/padding between bounded formats |
| 96797 ($017A1D) | 1 | RTS stub versus scalar/padding before bounded data |
| 97265 ($017BF1) | 1 | Intervening RTS between independently supported returns |
| 110791 ($01B0C7) | 1 | Extra RTS after a nonfallthrough high-font loop |
| 113455 ($01BB2F) | 1 | Extra RTS between nametable-clear endpoint and next routine |

The user explicitly authorized generic Data with Manual provenance for at most ten
remaining physical bytes, after exact-complement verification, without further
structural proof. The saved complement contained exactly these five singleton
gaps. Supported map.annotate supplied Manual provenance and explicit UNKNOWN
MEANING / non-proof caveats. All 1441 prior regions remain unchanged. No semantics,
non-code proof, natural reachability or execution were inferred from this fallback.
The original rejection reasoning and primary evidence remain linked from
[the fallback phase handoff](handoff-manual-fallback-20261212.md).

## Acceptance evidence

| Requirement | Current evidence |
|---|---|
| Exact complement and narrow authorization | manual-fallback-20261212/before-counts.json, input-state.json, rpc-log.json; fallback handoff and progress.md |
| Saved state and validated export | analysis/state.json, maps/current.json; manual-fallback-coordinator/store-validation.json and map-validation.json |
| Fresh byte-identical checkpoint | maps/manual-fallback-20261212.json, generated/manual-fallback-20261212; manual-fallback-20261212-verification.json |
| Preserve prior commentary | complete copies under round-03-manual-fallback-20261212/commentary-prior-copy and commentary-prior-original |
| All current-source readability and inventory | handoff-commentary-manual-fallback-20261212.md; 1446 scaffold entries, 1533 unit records, all 31638 Code bytes covered |
| Final prose and dependency assessment | commentary/editorial-audit.md; handoff-final-editorial-manual-fallback-20261212.md; ten stale claims corrected and obsolete target notes removed |
| Passing strict audit and fresh rebuild/read | commentary/audit.json, verification.json and reading-after.asm; retained snapshots under manual-fallback-final-acceptance/ |
| Independent acceptance checks | manual-fallback-coordinator/verification.json and verify.py: complete physical partition, unchanged prior regions, five exact Manual additions, current frozen-map identity, source references and complete code-unit coverage |
| Retention inventory | archive-options.json; manual-fallback-coordinator/document-accounting.json; archive.py contract inspected read-only |

Final checkpoint: `manual-fallback-20261212`. Map SHA256:
`14148617d9f67f19f43d36966fa4bf652a9e9b6848b3bc52c72e36e99fb83feb`.
ROM SHA256 remains
`9d5a7003705438e7b006f99910e64044230b971f5066d449a414f1b672bb384e`.
Code31638, Data99450 (including five Manual bytes), Image131072. No unknown gaps
or Unknown regions remain. Final audit reports ok=true, byte_identical=true and
editorial_audit=true. Source/assets remain local.

The coordinator reused the completed sequential disassembly/commentary/redirect
history and its rejection review, then used separate sequential fallback,
commentary and final-acceptance workers. No open-ended redirect was resumed.
Prior gameplay, fourteen credits panels and title-return evidence are preserved;
artificial routes do not prove natural completion or full hardware compatibility.
The one known nonblocking toolkit issue NES-R01-01 remains in toolkit-issues.md;
no new toolkit issues found.

Archive selection preserves this fallback record, final conclusions, handoffs and
historical results. Only copied administrative instruction documents are marked
for omission; all remain local. No archive, deletion, cleanup, publication, ROM
modification or toolkit edit occurred. No worker or runtime write remains pending.
