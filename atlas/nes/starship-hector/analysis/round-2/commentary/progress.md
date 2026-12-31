# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 commentary on pass-002

Current-source readability complete. [Round one](../analysis/round-1/commentary/progress.md) preserved in full before preparation. Compared frozen and fresh maps and generated assembly, checked unchanged scaffold metadata by physical offset, and revised the two former gaps, shortened finish block and new duration table. Updated all source references, including older references pointing at blank lines. [Inventory](review.json) covers 830 classified entries and four explained singletons with 1,258 reviewed units including fragments. No deferred ranges. Editorial audit pending.

Checked long stretches between explanations and followed dependencies in the [reading copy](reading-after.asm). Representative lines follow.

- 1720 covers delayed vibrato and timer underflow. 7778 shows how the ring uses half-time X motion, folds clock bits into the Y index and shares increments with satellites.
- 8622 and 10586 return via shared slot helpers. 15092 and 15193 show the outer loop and stacked dispatch. 15311 follows odd projectile absorption.
- 12663–12728 and 18853 show the one-based mode bias, two base-60 carries, expiry and HUD comparison using the same symbolic thresholds.
- 13832 tracks cell coordinates, shift carry, cursor commit and type preservation over a bank switch. 17227 uses named palette and string offsets for the history menu.

[Final verification](verification.json) byte-identical, ROM SHA256 0baca9bef3ce3c1a73876741934ed88e751a88e02be43963449a6fba07e97a92. Reading copy refreshed. [Uncertainties](uncertainties.md) retain the four structural ambiguities and limits on inferred roles. No toolkit issues found.

## Final editorial acceptance on pass-002

[Audit](audit.json) passed with 834 regions and 1,264 units reviewed. Fresh verification rebuilt all 131,088 bytes identically and refreshed the [reading copy](reading-after.asm). Reused the earlier packed map, sprite grid, dispatch, timer and spawn checks. Numeric suffixes identify map packs or movement magnitudes. No pending editorial ranges.

- At 2522 and 11482, six 16-byte patches per parity account for 192 bytes. At 2557 and 18554, followed all five screen pointers through FE-delimited runs to FF. Together they cover physical [103259,103730) without gaps.
- At 14736, 14764, 14848 and 15677, named the three stacked destinations and separated caller X restoration from the free-slot scan. At 18819 the low-energy branch skips the hit effect without storing the loaded one.
- At 7001, documented the biased air update word. The [redirect review](../analysis/redirect/r2-stack/review.md) leaves four bytes unresolved. Classification remains incomplete at 131,084 of 131,088. No map changes or toolkit issues.
