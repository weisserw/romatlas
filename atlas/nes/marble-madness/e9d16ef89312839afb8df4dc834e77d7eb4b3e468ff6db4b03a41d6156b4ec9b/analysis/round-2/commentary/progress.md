# Commentary progress

## Round 2 · pass-002

Preserved [pass-001 commentary](../analysis/round-1/commentary/) intact before preparation. Both frozen inputs changed. The new map and state match pass-002. Compared both generated listings and all 310 physical sections. Carried 306 unchanged sections by boundaries, type, evidence and execution view. Replaced the four former gap records and rechecked their dependencies. All 838 units including 673 code units have in-section source references and cover their sections. No classified backlog. Editorial audit remains pending.

[Source](source/game.asm) now connects PendingAwardOverlay to the panel selection, the low player bit, the indexed PlayerAwardXOffsets and the four-sprite ones digit. Course panels can use eight sprites. TransferOverlayReturn matches the surface dispatch exit, with no established incoming edge. The pairs before the terrain gate and course bases remain generic data. See [uncertainties](uncertainties.md).

[Verification](../analysis/r2/commentary-verification.json) matched all 131088 bytes. Source SHA-256 14eb8fc8b1f3cf21758e8b6a86336329e3a75fccae74dc898d47da0aa104075a. [Reading copy](reading-after.asm) refreshed. Preserve source directly. The migration script was a one-time transfer before final edits.
