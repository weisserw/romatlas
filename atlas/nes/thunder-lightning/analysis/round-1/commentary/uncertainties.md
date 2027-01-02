# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 • pass-001-motion

The following offsets are hexadecimal, inclusive and include the iNES header. G is the physical 32 KiB window with slots 4G through 4G+3. All source references below are to source/game.asm. Earlier structural evidence and hypotheses remain in ../analysis/investigation.md.

* 035E7, 0B5E7, 1B5E7 at line 5742 and copies. The flash routine returns just before an isolated RTI encoding and the active IRQ vector uses the upper stub. Check analogous terminal bytes and indirect entry contracts.
* 047B0–047B2, 0C7B0–0C7B2, 147B0–147B2, 1C7B0–1C7B2 at lines 7162–7179 and copies. The apparent jump to SavePeriod would skip both hardware writes but still replace the full timer shadow. Compare the register and flag contracts with the preceding overlay path, including suppression of unchanged high bytes. Existing branches bypass the three bytes.
* 10250, 10B10, 10F70 at lines 19333, 20579 and 21255. Check all three nested effect dispatch tables and wrapper exits for a distinct return convention or recurring separator. The known preceding handlers have complete returns.
* 13FEC–14004 and 1BFEC–1C004 at lines 24336 and 34386. Compare the prefix separately against the shared reset and evaluate the five-write loop and adjacent stubs as fragments under a possible older 16 KiB alias convention. Check what the boundary words actually select in the present GxROM mapping.

The repeated patterned run below NMI lacks a proven consumer. Alternate renderers and the separate sound-test entry have mechanical descriptions without claims about normal access. Effect names describe motion and contacts. The stage count exclusion reads RAM overlapping the last ball diameter, and the orbit erase path compares restored X. Their intended gameplay reasons remain unclear.
