# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass 001 · current-source review

Completed the initial readability pass across 1,974 scaffold records. [Inventory](review.json) includes 2,610 units partitioning the input, including continuations split at provenance or map boundaries. Checked every original interval and source reference, unit continuity and all branch and direct address operands. The listing contains 30,629 instructions across 1,369 code records, 574 data records, 11 text records, 16 CHR groups and four explained unknowns. No unreviewed classified ranges remain. Editorial audit remains pending.

[Source](source/game.asm) and [symbols](source/symbols.inc) use the physical bank and CPU alias together. The review combined scripted instruction, branch, operand and table analysis with individual prose for services and handlers. The player checks at lines 87–105 distinguish masked Select from forced retirement. ReadPasswordBits at 28292 explains five-bit field extraction. ServiceAudio at 35535 dispatches six voices. DispatchObject at 39529 and CallBank at 45874 describe the synthetic returns. SetAttributeQuadrant and PaintAttributeGrid at 41582 and 45583 explain packed palette edits. Several small handlers have mechanical summaries only. See [uncertainties](uncertainties.md) and [method](../analysis/round-1/commentary-method/README.md).

[Final verification for this phase](verification.json) was byte-identical, SHA-256 3c01f1eb1d9adedabb1082b16bef9d987f629741a4146d5a7617d9aea8f391a0. Refreshed [reading copy](reading-after.asm). No map edits or new runtime experiments. Four bytes still lack structural classification.

### Follow-up within pass 001

Reopened the initial handoff because repeated work-register summaries and numbered joins obscured routines across the banks. Reviewed the affected paths from their actual instructions. Reworked 867 source entries, then another 48 including waits and setup before inline transfers. Replaced generic join names with their branch tests, operation or enclosing routine. Preserved physical intervals and refreshed operand references, inventory summaries and source lines. Examples in [game.asm](source/game.asm) include relative allocation at 1121, rounding to the reference grid at 1179, replacement eligibility at 2751 and preserving flags while reversing at 3245. Overlay and scene work registers still have context-sensitive meanings. Specific identities of some effect types and script variants remain unknown.

Rechecked 1,974 regions and 2,610 unit intervals, including all four singleton notes. Fresh verification returned byte_identical true with game.asm SHA-256 e281a42c4ce01ffefc54c48628dd3d7795d42f06c679db5e8f214236466338b2. Reading copy refreshed. No unreviewed classified intervals left. No final audit run.

## Final editorial acceptance

[Editorial review](editorial-audit.md) corrected the video queue limit, comparison labels, synthetic returns, slot fields and gap explanations. [Audit](audit.json) passed for all 1,974 regions and 2,610 units. Fresh rebuild byte-identical and [reading](reading-after.asm) refreshed. Final game.asm SHA-256 f981488830bcb019107fc2e354289cd37ea2de86a3ded16e94d497808938c77d. This supersedes the pending status above. Four singleton gaps remain unresolved.
