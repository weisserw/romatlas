# Terminal handoff — justified incomplete ROM classification

The coordinator workflow has reached its documented terminal incomplete handoff.
This is workflow termination, not whole-ROM classification completion or a blocked
task reported as success. No ready structural lead or justified improved method
remains on the reviewed evidence. Reopen from the retained checkpoint when new
evidence or a concrete corrected inference supplies a useful next step.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

The displayed percentage is rounded (exactly 99.9980927678%). Classified Code is
31638 bytes. Unknown physical file offsets, each one byte: `$000C0F`, `$017A1D`,
`$017BF1`, `$01B0C7`, `$01BB2F`. Their CPU aliases are respectively `$8BFF`,
`$BA0D`, `$BBE1`, `$B0B7`, `$BB1F`; effective PRG pairs are 0/1, 10/11, 10/11,
12/13, 12/13, with fixed slots 14/15. Scalar/padding versus instruction/return-stub
roles remain materially ambiguous. Unknown meanings in already classified Data
are separate from these structural ambiguities.

## Evidence and stopping review

Two sequential disassembly/commentary/redirect rounds are complete. Separate
workers handled each phase; interrupted redirect work resumed in the same phase
from durable frontiers. Prior commentary and investigation history are preserved.
Round01 redirect produced a coherent 64995-byte batch; round02 disassembly
independently accepted it with bank/reference corrections, followed by full
current-source commentary and final redirect review.

The coordinator inspected the [r02 rejection review](redirect/r02-local-constraints-20261212/rejection-review.md),
its decisive explicit-context decoder record, actual source neighbors for all five
bytes, the prior immutable neighborhoods, and the
[current-source opportunity assessment](redirect/r02-local-constraints-20261212/source-opportunity-review.md).
The `$8BFF` fallthrough constraint was reopened and assessed: it enters established
descriptor bytes, but indexed MMC3 writes prevent a universal same-bank KIL claim.
The byte still lacks independent scalar/record membership or a supported code
contract. For the four RTS bytes, independently established adjacent endpoints
and dispatch entries do not establish an intervening entry or non-code extent.
The review localizes each inference and does not demand a live caller universally.
No concrete corrected discriminator remains; unchanged scans or arbitrary-PC
execution would not improve the supported role decision.

Final redirect corrected an earlier overly broad gameplay deferral: a supported
Planet X finish route reached actual credits, advanced all fourteen panels and
returned to title. Only RAM `$0603=$0D` was newly patched from the saved Planet X
state. Exact budgets, input releases, contexts, snapshots and frames are retained
in [scenarios.json](scenarios.json) and the r02 redirect attempt. Prior Mercury,
Neptune, Pluto and Planet X visits remain recorded. These artificial routes do not
establish natural score attainment, natural victory or full hardware compatibility.

## Current deliverables and verification

- Final structural checkpoint: `r02-disassembly-final`; portable NES map
  `maps/current.json`, SHA256
  `c828dfcb992236dfdf45c0c2b09cddbd387ee972dd7c302894259bda7ed7cd78`.
  Internal `analysis/state.json` matches. Exact per-bank counts and residuals are
  in [r02/classification-counts.json](r02/classification-counts.json).
- Readable source and local assets: `commentary/source/`; reading copy
  `commentary/reading-after.asm`. Current-source readability covers all 1446
  entries and 31638 Code bytes. All Code entries have reviewed unit coverage.
- [Final editorial handoff](final-editorial-handoff.md) and
  `commentary/editorial-audit.md`: targeted final assessment reused sound review
  credit, corrected stale credits statements, and found no outstanding editorial
  defect. Supported audit passed 1446 entries/1533 unit records and rebuilt
  byte-identically with refreshed reading copy.
- Final evidence: `analysis/final-acceptance/`, including audit, source hashes,
  metadata checks, and independently successful map/store validation. Coordinator
  final verification and document accounting are recorded there separately.
- [Toolkit issues](toolkit-issues.md): one confirmed nonblocking NES input-schema
  documentation/API usability issue, NES-R01-01; explicit button arrays are the
  workaround. No new toolkit issues found in later passes. Toolkit unchanged.

`archive-options.json` explicitly preserves final conclusions, handoffs, research
and prior-result notes. Six duplicate administrative instruction copies are
classified for omission. Every unrecognized Markdown file under analysis/ and
commentary/ is accounted for under the inspected archive.py selection contract.
The final accounting artifact gives the actual inventory and selections.

ROM SHA256 remains
`9d5a7003705438e7b006f99910e64044230b971f5066d449a414f1b672bb384e`.
ROM, internal state, traces, restored source and assets stay local. Only the
supported ROM-free portable map is a sharing deliverable; nothing was published.
No archive execution, toolkit edit, workspace deletion or cleanup occurred.
No live phase worker, runtime job or pending write remains at terminal handoff.
