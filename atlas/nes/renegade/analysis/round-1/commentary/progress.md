# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Prepared pass-001 with byte-identical baseline. Reviewed D600–FFFF (physical 1D610–20010), drafting labels and prose in analysis/readability.txt. Source integration and inventory remain pending throughout.

Drafted page-four and page-five services, graphics and audio boundaries, road, collision, motion, AI and sound through physical 1B680 plus 1D210–20010. Reviewing 1B690–1D210 player and object logic next. Full-source integration pending.

## Round 1 · commentary complete for pass-001

The [source](source/game.asm) and [reading copy](reading-after.asm) cover every classified range, including all 12,726 instructions, and explain the five unresolved boundaries. The [inventory](review.json) retains all 925 scaffold entries with 593 distinct routine, structure and block explanations split into 1,080 physical spans. All inventory spans are contiguous through physical 20010 hex and their source labels were checked. No classified-source review ranges remain pending. Final editorial acceptance is pending.

Named the 1,913 code, data and branch labels by role and 347 fields, aliases and constants. All direct memory and control-flow operands are symbolic. Small numeric parameters remain where a count, displacement or unidentified selector is clearest in place. Source examples include DispatchRider's synthetic return, CheckContact's mirrored extents and phase stamp, SelectNextRoom's paired tables, TickChannel's repeat handling, and the interrupt stack escape in WaitForBlank. Some names describe observed mechanics only. [Uncertainties](uncertainties.md) records possible copies, ambiguous alternate entries, the projectile loop and lookup boundaries.

The configured commentary verification passed after integration and after the final consistency edits. [Verification](verification.json) records SHA-256 c2e723665738e8dc088d7b123650aa3951335a94a4a479464458cc80f793cb76 and source SHA-256 1b1a427930e0c59ec6240112cce7a92fbb3149e0a1656580d321957aee252f78. Refreshed reading-after.asm after verification. The frozen and current map and state share SHA-256 8075588796e8ba4ec776adec8932b60e69f0e6d7f9071e4b97d9218266c95431. The local source and review are authoritative. Intermediate scripts and draft proposals in analysis were single-use editing aids.
