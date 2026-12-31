# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pair four directories

Phase one names the tables the other way around. At $E214 and $FA16 the $E2DA directory is indexed by layout, then by one unscaled block ID. The byte goes to attribute memory or the masked attribute cache. At $E1BA and $FA3E the $E2E8 directory is combined with sixteen times that same ID to fetch tile rows. The source uses the consumer-based names. Redirect can check one page under slots [8,9,14,15] by comparing the eight selectors with the 32-byte row and eight cache bytes at $0183. The directory boundaries and Data classification are unchanged.

## Allocation helper candidate in the current Data block

Pass-001 region 204 has two arrays at $E505 and $E50D. Both use FanIndex AND 7, giving an exact union ending before $E515. Decode 15 instructions at $E515, physical [0x1e525,0x1e544), fixed slots 14,15. The sequence saves X to $17, selects offset one in $12, and scans sprites 17 through 31 using the same frame field and bounds as SpawnFan. On failure it restores X and returns exactly before TryEnemyFire. On success it installs frame $94, reloads parent Y and jumps into LaunchEnemyShot. That continuation consumes Y and offset one and restores X from $17. Unlike a possible extended table there are specific bounds, two coherent exits and a separately established continuation contract. No live caller established. Redirect should compare this with TryEnemyFire and add the candidate root to a bounded copy of find.py for collision checking. The maintained listing describes the logic at the bytes without changing pass-001.

### Directory check completed statically

Comparing each consecutive pattern and color base gives exactly 48, 20, 36, 41, 31, 54 and 12 attribute bytes. Sixteen times each count exhausts the following pattern range exactly, through $9012. This independently supports the corrected table roles. Direct page pointers at the ends of vertical layout lists use the all-zero page at fixed $E28C. The fixed animation directory at $E35F contains 70 words. Targets in pair six occupy the intervals between the seven formation lists. Both consume pairs followed by FF and a little-endian redirection. These are refinements within Data. No runtime probe needed for the split.

### Interpretation limits

The scene names, bell effects, contact types, equipment and music names describe behavior inferred from consumers and scenario records. A slot can have a different role under another phase. The exact names of individual assets, trailer metadata and all circumstances that choose each handler remain open. The upper trail selection in UpdateIntro falls through into the lower group, and the score overflow path re-enters the operand of a store. Neither was normalized. Some isolated helpers and controls have no demonstrated caller. The comments describe their contracts without asserting live use.
