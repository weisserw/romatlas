# Archive repair

The archive rejected changed non-assembly asset `mapping.json`. The annotated
source directory retained an older structural metadata copy even though the
frozen baseline, current map and final handoffs had advanced to pass 008.
The archive contract reconstructs non-assembly assets only from identical
baseline files or original-ROM slices; this stale JSON met neither condition.

Reconciled only `commentary/source/mapping.json` with the deterministic mapping
emitted from the existing frozen `commentary/baseline.json`, using the configured
release binary in a disposable local directory. The NES backend assembles
`game.asm` and `layout.cfg`; it does not consume mapping.json. No assembly,
symbols, labels, comments, ROM bytes, classification, review credit or frozen
baseline was edited or regenerated in place. The prior mapping and archive
options are preserved under `analysis/archive-repair-backups/` with their original
relative paths. The existing historical evidence and final findings remain.

Added this final document to archive-options.json; all prior document selections
and omissions are retained. No shared toolkit edits or real-atlas publication.

Verification: the strict commentary audit and disposable archive probe are run
against this repaired workspace; local machine-readable results are retained in
analysis/archive-repair-audit.json and analysis/archive-repair-probe.json.
The probe tests exact source reconstruction and a fresh whole-image byte-identical
rebuild, including symbols.inc and the reconciled mapping metadata. The audit
checks the unchanged review scaffold, units and source anchors and rebuilds the
current source. Final results are recorded below after verification.

Residual limitations: classification remains incomplete with 15 unknown bytes
in four spans (AAF9+1, 1002B+3, 14018+8, 1C84F+3). Existing semantic and natural
reachability uncertainties remain as documented in the final handoffs and
commentary/uncertainties.md. Editorial acceptance is separate from classification
and does not imply full hardware or game compatibility. Backups, ROM, source,
assets, internal state and traces remain local. Only the disposable probe archive
is published by this repair; the runner handles the real destination.

Strict audit result: ok=true, byte_identical=true, editorial_audit=true;
1546 reviewed regions and 1556 reviewed unit records. Source assembly SHA-256
remains da29a54c337cb4bdc447d5160095f5df2c680a7d93299486bbb509c5146f0a75.
ROM SHA-256 remains the workspace identity. The reconciled metadata adds only
final-map region IDs 1538–1542 to the stale copy; no prior entry differs or is
removed. This matches the preserved final structural conclusions.

Disposable probe result: exit 0, ok=true, exact_source=true,
byte_identical=true, editorial_complete=true, with no review-status reasons.
The final document is included in the probe. A repeat probe after recording
these results verifies the final document selection and exact current state.
