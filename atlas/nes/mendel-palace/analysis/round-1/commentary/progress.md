# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass 001

Prepared from [pass-001](../analysis/pass-001-verification.json). Both frozen inputs match SHA-256 054f2784f2650aeb0bbc496bfd2894830c1c6a8d4bd2932c02bf7af4e1706afb. Reviewed the full physical scaffold and recorded source locations and 3,159 units in [review.json](review.json). This supersedes the initial pending status for the current-source pass. No classified region deferred. Final editorial acceptance remains pending.

[Source](source/game.asm) and [reading copy](reading-after.asm) include all 33,045 instructions, 219 data regions, eight padding intervals, sixteen CHR blocks and explanatory boundaries for seven unknown intervals. The task used [local analysis helpers](../analysis/comment1/) for control-flow and consumer indexing, symbol substitution and consistent treatment of repeated handlers. These are round-specific working files. The maintained source is authoritative. Do not replay the helpers over later edits.

Examples include the player direction priorities, panel nibble decoder and four-way tile composition, room record stride, actor callback banks, packed decimal awards, demo pad scripts, display command budgeting, track descriptor setup and pitch scaling. All fourteen overlapping branches have symbolic alternate entries and shared continuations. See [uncertainties](uncertainties.md) for the limits and redirect checks.

Multiple coherent batches and the [final fresh build](verification.json) compared byte-identically with the input ROM. The configured toolkit refreshed the reading copy after the last edit. No final audit was run.
