# Final handoff — explicit Manual fallback

This handoff supersedes the prior terminal-incomplete status, retained at
[prior terminal handoff](final-fallback/prior-terminal/terminal-handoff.md).

ROM classification: 100.00% (196,624 / 196,624 bytes classified; 0 bytes unknown).
This consists of **196,617 evidence-backed bytes plus 7 user-directed Manual Data
fallback bytes**. Whole-ROM mapped coverage is complete under the explicit user
exception; seven bytes still lack a proven structural role. Code29,759 /
Data101,329 / Image65,536. No evidence-backed count or execution claim increased.

| Physical offset | Length | Prior ambiguity retained |
|---|---:|---|
| $02411 (9233) | 3 | JMP $A4DB thunk versus payload |
| $02F2F (12079) | 3 | JMP $A5DA thunk versus payload |
| $034A8 (13480) | 1 | Constant versus overlapping instruction stream |

The user explicitly authorized this batch-only exception for at most ten residual
bytes, requiring generic Data, Manual provenance, unknown meaning and preservation
of prior ambiguity. Before mutation, both worker and coordinator verified exactly
these seven bytes as the entire complement. Supported map.annotate calls, saved
state, portable exports and validation are documented in the
[fallback handoff](final-fallback/user-manual-20261213/handoff.md).
This is a manual disposition, not observed or static proof. No semantics, natural
callers or execution views were invented. The [prior rejection reasoning](coordinator-terminal-review.md)
and decisive artifacts remain preserved without reopening redirect research.

The fresh checkpoint is **pass-005-manual-fallback**, with
[byte-identical verification](pass-005-manual-fallback-verification.json).
Current internal store and portable map validate; the
[validation record](final-fallback/map-store-validation.json) identifies commands.
Current commentary baseline matches the current map exactly. All7,135 scaffold
entries and695 distinct units are reviewed, with no pending readability/editorial
scope. The supported final audit passed6,906 region-unit attachments and freshly
verified byte identity/refreshed the reading copy. The separate
[strict coordinator audit](final-fallback/strict-editorial-audit.json) passed full
inventory, prior-region preservation, exact Manual additions, Code-unit containment,
source hashes and reading-copy currency. See the
[commentary handoff](final-fallback/commentary-handoff.md),
[editorial report](final-fallback/commentary-editorial-report.md),
[final hashes](final-fallback/current-hashes.json), and
[final conclusions](final-fallback/final-conclusions.md).

Prior broad progression, routes and limits remain in [scenarios](scenarios.json):
early gameplay, artificial floor79, timed treasure4, demo, final-stage/vault,
final-item flag producer and clean artificial ending. Natural boss defeat/victory
access and full hardware/game compatibility are unproved. Prior phase handoffs,
lead history and evidence remain local and unchanged. Persistent
[NES-DOC-001](toolkit-issues.md) has a nonblocking workaround; no new issue found.

[Archive options](../archive-options.json) prepare retention of all final conclusions,
handoffs and historical results, including the fallback authority and limits.
Only duplicate instruction scaffolds are marked disposable. The document-selection
verification accounts for every unrecognized Markdown file under the inspected
archive.py contract. No archive, cleanup, deletion, publication or toolkit edit
was performed. Input/game.nes is unchanged. Source/assets, traces and internal
state stay local; only maps/current.json is the supported ROM-free sharing map.
