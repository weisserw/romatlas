# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Pass 001 · current source reviewed

Prepared this phase once from verified pass-001. Reviewed the full code in compact instruction form, including shared music handlers and all direct destinations. Traced the callbacks, inline service parameters, RAM code writers, menu-to-game jumps and data consumers against pass 001. Wrote individual purpose and control-flow notes, names and table descriptions in the local analysis/editor worksheets. Applied those edits with an assembly formatter and checked the resulting source for missing targets, context-specific aliases and data boundary mistakes. The first edit pass exposed a shifted group of pipe variables and a sprite template whose evidence mentioned BRK. Corrected both and checked all inline service lengths. The worksheets and scripts are historical for this baseline only. For subsequent edits preserve [source/game.asm](source/game.asm) as the authoritative assembly.

* [Review](review.json) covers 1,035 scaffold entries and 1,570 unit slices with 1,129 distinct names. Reviewed 21,660 instructions across 717 code regions (44,695 bytes), 126,212 data bytes, 1,108 text bytes and 90,112 image bytes. Comments cover all twelve unknown intervals (33 bytes). No pending current-source range.
* NumWalkLine describes the sampled line algorithm and its callback mask. NumReadShape identifies CHR-based records. AbcCheckAnswer distinguishes a substituted vocabulary triple from the case-masked comparison. AbcProbeNeighbor distinguishes clear, occupied and goal cells. TitleBoot and the four launch paths describe bank changes through RAM.
* [Uncertainties](uncertainties.md) gives exact redirect questions, physical ranges, candidate stack exits, tag and template comparisons and residual uncertainty about shared scratch, tile use and mixed records. No structural edits.
* Handoff verify rebuilt byte-identical with ROM SHA-256 4075bbb959f7933961af8037826bcf2c5af49e52fddfc37ab612b867eb177c68 and source SHA-256 0606a3e485add1856f99df0da01a377cf7865713077c43e8fae181c8694f3895. Refreshed [reading copy](reading-after.asm) immediately afterward. Checked all source references within the 31,360-line assembly. Frozen baseline preserved. Final editorial audit remains pending.
