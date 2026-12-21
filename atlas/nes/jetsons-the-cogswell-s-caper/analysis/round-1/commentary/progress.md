# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001 source

Prepared and verified the first baseline. Used the physical [instruction index](../analysis/d1/code.txt), existing observations and static bank contracts, [routine notes](../analysis/c1/notes) and [operand definitions](../analysis/c1/fields) to cross-link all 11,944 instructions. Combined contiguous CPU sections and kept separate provenance in review.json. No state, classification or ROM changes. All 2,223 code ranges and 118 non-code ranges reviewed, including 55 image and 16 text entries. Preserved storage evidence and labeled records, including CHR uploads. All 389 unresolved gaps have source notes, covering the [same 49,103 unknown bytes](../analysis/d1/unknown.txt). No classified source deferred. [Remaining questions](uncertainties.md) concern semantics and physical boundaries. Final editorial audit pending.

The first symbolic rebuild was byte-identical. An intermediate alias expansion repeated three definitions, corrected before subsequent successful checks. The final [verification](verification.json) was byte-identical after the last notes and the [reading copy](reading-after.asm) was refreshed. All assets, source and analysis remain local. Use the assembly as the maintained copy. The editing scripts in analysis/c1 are historical aids tied to pass-001 and should never be rerun over later edits.
