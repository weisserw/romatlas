# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · source integrated

Pass-001 verified and frozen. The first editorial batch names and comments all 252 regions and 10,878 nonoverlapping instruction lines. Rebuilt byte-identically at source hash 92aa0a24…798e and refreshed the reading copy. The review found the directory roles and possible allocation helper described in uncertainties.md. Remaining work is to refine local aliases and split established data formats within grouped records before final verification. analysis/editor/apply.py was a guarded one-time patch. Maintain source directly.

## Round 1 · commentary complete for pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Reviewed all 252 scaffold regions and 659 units, including data and code across all sixteen 8 KiB slots. Source locations are relative to source/game.asm. No pending readability ranges. Explicitly left editorial_audit pending for final acceptance. No incoming lead IDs. The allocation helper candidate in [uncertainties](uncertainties.md) needs redirect investigation. There were no changes to the portable map, input or frozen baseline. The one-time editorial scripts under analysis/editor document this first build and should not be replayed on a maintained listing.

The final [reading copy](reading-after.asm) was checked against the local control-flow and data notes, including these paths. Numbers here refer to the [maintained source](source/game.asm). The reading copy adds two header lines.

- BuildOam at 2030 follows priority rotation and packed digits into relative sprite parts. ParseSound at 2737 handles repeat, subphrase and raw or melodic dispatch. SetNoteLength at 3127 computes duration and writes pitch through guarded hardware access.
- OrbitSatellite at 6827 folds and signs a 92-step wave. ScaleOrbitX at 6861 combines shifted copies before placing the member relative to the leader. ReadWave at 7843 separates selectors and quota from behavior and allocation count.
- UploadResource at 9039 switches the selected pair. DecodeResource at 9089 distinguishes destination, literal, repeat and end before the restoration path. AddScore at 9593 includes decimal carry, the overlapping OverflowStore at 9639 and extra-life and high-score paths.
- PaintBlock at 14597 and BuildTileRow at 18204 now distinguish tile groups and attributes. PatchHalfAttributes at 18373 shows how the queue preserves the untouched color bits. AimAtTarget at 15241 extracts quadrant, packed angle and fixed-point speed. The shared animation directory at 14910 now points to named scripts interleaved with the waves at 8261.
- PossibleWideShot at 15098 documents the likely allocator inside current Data, with its success path into LaunchEnemyShot at 15151. Keep the structural question separate from this source review.

The integrated, directory refinement and final builds compared byte-identically. [Final verification](verification.json) used source SHA-256 55b67f907760734ed586eb04f0d58ac98e220959abcf64057a0e1b1322b169ff and input SHA-256 9553c2fc5409d1dc95a7d4abeb149f277c96af3d3b58582c33b85e90fb73b25a. Refreshed reading-after.asm SHA-256 602c091588cc58c3ad74fdc070dc704ebc69ff6dea3ae1fd48fba4f5d58d94e4. Review unit source anchors and physical containment checked. Free disk 20 GiB, scratch 188 KiB.
