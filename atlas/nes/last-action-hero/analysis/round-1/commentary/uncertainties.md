# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### Round one redirect questions

- Stage selection matters for fixed-bank jumps. At CPU $E794, $E79B and $E7B0 (physical $1E7A4, $1E7AB, $1E7C0), the representative context uses bank one, but $D82A and $D682 would enter the walker's internal flow there. Recover state values five, six and nine from stage-local stores to $7B and validate the corresponding bank and return convention. In particular PRG 7 $D676 sets $49. Compare the candidate at bank seven $D682 against that transition. Likewise follow the scene tests in PickSpawnEdge before interpreting each JSR.
- Inspect the split directory read at LoadStage ($ECDB, physical $1ECEB), eleven low and high entries at $EF26 and $EF31. Compare the 18 consumed fields per record with bank selects and the paired $F002/$F00D pointers to block attributes. Check whether endpoints align with adjacent tables.
- AudioTick maps bank 13 at $C000 and 12 at $A000. Test six directory pointers at $C8FD and indexed tables at $CA15, $CA59, $CA9D against the decoder's sequence and pattern semantics before refining sound data. Bank 14 DecodeScreen only retains a page of history while decoding RNC. Check pointer pairs at $FDE3 and $FE06 against the actual selected screen bank, including the raw nametable path.
