# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary on pass-001

All 739 physical intervals reviewed, from the iNES header through the last CHR page. The inventory contains 467 named units split at evidence and view boundaries into 863 records. No pending classified source, unknown ranges or deferred repairs. Editorial acceptance is pending separately.

The independently buildable [source](source/game.asm) defines RAM and context-specific aliases, hardware and control constants, branch destinations, routines and data. It keeps observed and static boundaries. Word tables, instrument records, selected effect programs, screen directories and symbolic return pointers expose relationships directly. The [reading copy](reading-after.asm) was refreshed and checked for isolated numeric transfers, long unexplained spans, copied-bank assumptions and stale variable aliases. The original pass evidence is unchanged. The working notes and one-pass editing recipe in ../analysis/editor apply to the frozen input only. Replaying them would replace subsequent edits.

Representative checks use reading-after.asm line numbers. Subtract two for game.asm.

* Lines 898, 1030 and 1292 trace matrix header, capacity, signed strides, transparency and clipping to OAM cleanup. Lines 4031, 5664 and 7161 link flight scheduling, radar targeting and signed two-axis projection.
* Lines 11653, 11216, 11346 and 21150 connect angle folding, directory selection, clipped tile runs, reversal and the unrolled blanking upload. The other slope variant and both terrain banks carry the same stage detail where applicable.
* Lines 11975, 16193 and 22683 explain continuations through the low gate and the sixteen-packet loader. Lines 12937 and 14698 cover report token expansion and touchdown acceptance. Line 15351 distinguishes the flight tail copy.
* Lines 22844 and 23531 expose instrument chains, event delays, channel ownership and tuned period calculation. Lines 24420, 24476 and 24674 trace the command nibbles to the handler words and page-carrying byte reader. The high-window copies retain their own labels and context.

A temporary collision between panel and report digit scratch names was caught by byte comparison and corrected. Final [verification](verification.json) succeeded byte-for-byte with ROM SHA-256 156c645f9ad85015bd7b07717263f050155f59cc2f777d80605233fcdbd5f655 and game.asm SHA-256 3bc5e6acdec1df92d890b59bb0b4542e2245c4a384c0051508365ff535223157. No incoming lead IDs, no new classification concerns. See [limitations](uncertainties.md). No toolkit issues found.

## Final acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed on the same source hash. The audit refreshed the reading copy and verified the rebuild. No pending review records.
