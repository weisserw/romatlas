# Archive repair

The failed archive rejected commentary/source/mapping.json as a changed
non-assembly asset. Its map was stale: it lacked only existing Manual fallback
regions 54–57 and retained next_id 54 rather than 58. Fresh generation into a
separate temporary directory from the frozen commentary/baseline.json confirmed
this difference; all preceding region objects were identical. The generated map
also equals maps/current.json semantically.

Reconciled only source/mapping.json with that baseline-generated metadata. This
preserves the already authorized classification; no bytes were reclassified.
Original metadata and archive-options.json are retained under
analysis/archive-repair-backups/ at their original relative paths. Added this
final document to archive-options.json; existing final document selection and
empty omitted_documents are preserved. No annotated assembly, symbols, review
credit, frozen baseline, conclusions or evidence were replaced.

Targeted review checked the four physical intervals [9472,9473), [10616,10619),
[29459,29460), [29534,29535), their source notes and adjacent boundaries. Their
Manual status and unproven structural role agree with the final fallback handoff.
The map difference contains exactly those four existing records and next_id.
Assembly SHA256 remains
102d66eb481b8aa70d974481c09d66cd73d5301987bc19c8b79161c5725008a4;
symbols remain c30fe7d4d9d777564f4061d7318b9cd95df7c45cfc3d931f57baa7def0b2ee36.

Fresh strict commentary.py audit passed: ok=true, byte_identical=true,
57 regions and 397 units reviewed, editorial_audit=true; reading copy refreshed.
No source spelling or include repair was needed. The requested archive probe passed with exit code 0: ok=true,
exact_source=true, byte_identical=true, editorial_complete=true. Full argv and
result are retained locally in analysis/archive-repair-probe.json. The probe is
rerun after recording this result so the archive includes this final document.

Residual limitations remain those in the final fallback conclusions and
commentary/uncertainties.md: six Manual bytes lack structural proof; unresolved
semantics and execution coverage are unchanged. Editorial acceptance does not
establish full hardware/game compatibility. Toolkit and original ROM are unchanged.
Only the requested disposable probe is an archive destination.
