# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

The spare $60 bytes after the descending clear (file $1C174) and continue (file $1F891) have no ordinary fallthrough. Compare adjacent clear entry variants and mode transitions with indirect targets in redirect. A valid return encoding alone leaves room for an unrelated boundary byte. See analysis/pass1/record.md for prior checks.

PRG 6 player exit states use eleven words before file $CDEA. Inspect which transition types can reach this index and where the three complete team graphic groups start. File $D0D6 follows the summary jump. Compare any independently addressed returns after other tail jumps and the twelve following stage entries. Neither isolated byte has been decoded as code here.

The names follow observable roles. The original names, intended use of isolated helpers, exact identity of many special opponents, graphic contents and individual music IDs remain uncertain. The switchable calls in the fixed banks rely on the surrounding pair switch or the pass-001 entry contract. The source keeps physical banks distinct even for identical CPU addresses. Shared RAM roles vary by action and the same numeric location can be scratch in one mode and a durable field in another. The two reset-only bytes next to the pattern and sound state have no established later use. Generic scene, tile and stream areas retain the supported aggregate format from the prior reference and pattern review without imposing exact internal extents. Static handlers do not imply natural gameplay routes.

## Accepted redirect review

The [r01 review](../analysis/redirect/r01/review.md) addressed the questions above. A twelfth exit word overlaps the first team graphic and yields a PPU mirror. The twelve stage numbers agree with the independent suffix grouping, and the summary's wrapper returns directly to the caller. Clear variants and the continue path already return before their isolated bytes. The 38 comparable returns all had separate entry evidence. The four $60 bytes could still be detached returns or unrelated data. No supported test presently distinguishes these alternatives. The observed selectors $06 and $86 differ in CHR inversion and leave PRG mode clear. The final reveal and Start exit were seen on edited branches, without establishing natural completion.
