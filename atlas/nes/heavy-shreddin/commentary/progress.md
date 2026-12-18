# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 commentary complete

Reviewed all 141 regions and 438 units, covering every classified interval including 14,212 code bytes. The [source](source/game.asm) now names branch destinations, pointer pairs, controller and status bits, OAM fields, audio lanes, hardware registers and mapper roles. It explains the timed NMI transfers, halfpipe steering and trick checks, course streaming, score and qualification logic, sound dispatch, reset copies, CHR storage and mixed data. The [review](review.json) retains the original partition and links each summary to the source. No pending classified ranges.

[Verification](verification.json) rebuilt byte-identically against SHA-256 48acd170ba22ac9e75a78cd0d34394a76202e233ab5126a4e204ac0525132fb7. Source SHA-256 7f5a56610576734ef605f52136ac9294a9163080df0e51c921ac5573068c6c4c. [Reading copy](reading-after.asm) refreshed. Inventory location and coverage checks passed. Final editorial audit remains pending for acceptance. The assembly is authoritative. The one-pass notes and generation helper under ../analysis/c1 capture this edit and would overwrite later source edits if rerun.

[Uncertainties](uncertainties.md) cover static-only entries, contact semantics, media boundaries and alternate audio reads. No unresolved structural gap or lead ID. No map edits.

## Round 1 · final editorial acceptance

Accepted pass-001 against the unchanged structural map. Applied [redirect findings](../analysis/redirect/r1-audio-graphics/handoff.md) to the [source](source/game.asm), [inventory](review.json) and [limitations](uncertainties.md). The pose array has 118 records and its terrain override aliases record 46. The source now names the matching CHR selectors, six overlapping DMC windows, eighteen envelope streams, the biased song directory, eight song spans and the shared final sample terminator. Overlapping units preserve both consumers while the original scaffold still partitions the image once.

Final [audit](audit.json) passed with 141 reviewed regions and 475 reviewed units. [Verification](verification.json) was byte-identical and the [reading copy](reading-after.asm) was refreshed. Additional checks matched all unit anchors and region headings, covered all non-padding bytes with reviewed units, and found no raw numeric control or memory operands. No deferred review or known editorial defects. Final source SHA-256 e57e005ea6272f29f520c98b95a85c9dddf4c84af2de9b3b66d7350a5b69f5df. The [earlier snapshot](../analysis/c1/pre-acceptance/) preserves pre-redirect locations and verification. No archive or toolkit change.
