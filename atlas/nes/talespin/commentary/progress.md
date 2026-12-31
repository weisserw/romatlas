# Round 2 commentary on pass-002

Preserved the [entire prior commentary](../analysis/round-1/commentary/) with its [handoff](../analysis/round-1/commentary/progress.md). The new [baseline](baseline.json) and [state](phase1-state.json) match the current workspace. Reviewed all 917 entries and 1,350 units, including 691 code regions, 194 data regions and 32 image pages. No ranges deferred.

[Assembly](source/game.asm) lines 23906–23960 show quadrant order, retained bottom collision nibbles and palette shifts. Lines 24029–24038 describe the scatter and nametable tables, including eight leading masks with unknown use. Lines 24122–24139 and 24650–24678 separate stage substitutions and quadrant groups from the one-byte manual exception at physical 127691. Generic Data here rests solely on user authorization. A trailing constant or standalone RTS remains possible. No new execution evidence. Other [uncertainties](uncertainties.md) carry forward.

Lines 14406–14461 and 14690–14741 trace projectile allocation, page wrapping, aiming and alternating muzzle heights. Lines 16140–16182 distinguish horizontal mirroring from priority. Lines 17706–17784 follow stage-specific palette restoration through upper-slot cleanup. See [editorial findings](editorial-audit.md).

[Final audit](audit.json) passed. [Fresh verification](verification.json) rebuilt byte-identically with SHA-256 4d5071d720cc02d5219671ed13e12ee503388b43d65c91fc51a3cc44e2e5b307. The refreshed [reading copy](reading-after.asm) contains the audited assembly with a two-line prefix.
