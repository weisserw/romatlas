# Final source review · pass-001

The map, analysis state and both frozen commentary snapshots have the same SHA-256 digest, `fbdd939dc9dbc75bd0f0a769168b983d78e044cc288dd15e1de5cd17d6e4dcf0`. Earlier source review was retained and amended in place. The [inventory](review.json) covers all 65,552 physical bytes in 98 scaffold regions and 622 reviewed units. Each unit has a role, range and source location. PRG context stays fixed and CHR units identify the selected 8 KiB bank.

## Editorial findings

- Checked the complete symbol inventory for address-derived names, stale numeric references and unused definitions. Added aliases for hitbox offsets, cell motion, mode numbers, chain thresholds, phase fields, audio command bits and transfer sizes. Memory operands and direct branch targets now use symbols. Ordinary arithmetic literals and values with unresolved semantics remain numeric.
- Preserved the prior review of all 8,352 instruction starts. Checked the two indirect jump contracts, isolated handlers, comparison continuations and stack exits against the redirect record. Comments explain the pending-chain memory read and the possible dispatch mismatch without claiming either is a normal path.
- Named the timed bonus and warp modes from observed behavior. The field loader now explains the difference between descriptor stride and transfer size. The RAM pointer table identifies its biased first entry and six destinations. Separated 94 PRG field rows, six phase records and three schedule bases from the motion data.
- Split CHR bank two at the validated descriptor, pointer, palette, endpoint, actor, spawn and reward boundaries. Separated the 255-byte screen reads from their tails. Notes distinguish logical records from longer copy windows. The [remaining interpretation limits](uncertainties.md) concern game meaning, natural reachability and nested data formats.
- Checked inventory continuity and source labels after the final edits. No outstanding editorial ranges remain. The [tool audit](audit.json) records the independently rebuilt image comparison and the accepted counts. The [reading copy](reading-after.asm) stays local.
