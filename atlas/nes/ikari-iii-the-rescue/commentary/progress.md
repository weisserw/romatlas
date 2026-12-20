# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 3 complete on pass-003

Both frozen inputs changed. Preserved [all round 2 work](../analysis/round-2/commentary/) before preparing a verified baseline. The generated assembly diff isolates three detached returns. [Carry checks](../analysis/comment3.py) matched the other 958 ranges by identity, length, type, views and evidence. Rechecked the physical source boundaries and remapped locations across all 961 regions and 1,383 unit records. All current source reviewed, no deferred ranges. Editorial audit pending.

[Source](source/game.asm) explains DetachedImpactReturn and both copies, the borrow test including exact exhaustion, and the separate PartnerStateFilter reads. The two remaining absolute numeric calls in the copied projectile tail now name the position inside BurstOffsets under that mapping. Reviewed the sound wrapper and the partner and damage dependencies. [Open meanings](uncertainties.md) remain. [Fresh byte comparison](../analysis/commentary3-verification.json) passed and [reading copy](reading-after.asm) refreshed.

## Final acceptance

[Editorial review](editorial-audit.md) complete. [Audit](audit.json) passed for 961 regions and 1,383 unit records. The [reading copy](reading-after.asm) reflects the final byte-identical [source](source/game.asm). The final source hash supersedes the round 3 handoff after targeted explanation and branch naming edits.
