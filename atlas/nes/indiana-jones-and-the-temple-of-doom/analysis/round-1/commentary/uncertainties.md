# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 structural questions for redirect

* Check physical 001EA9 in bank 0. InitializeRecord stacks a linked record index, then the word BE98 below DispatchInitializer. A normal initializer RTS subsequently reaches BE99 where PLA supplies the index consumed by FollowObjectRecord. Compare record chain termination and the stack balance of each initializer.
* Fixed cleanup table ED24 and ED3B selects CD76 for types 13–17. The zero there is an explicit stacked destination. Distinguish intentional BRK from a null cleanup sentinel. IRQ vector is zero. Check the other branch-target zeros at 004780 and at the four special-tile mask range guards (00512D, 0061FF, 00A634, 01D860). The latter compare a relative row to 50, matching exactly the hundred cleared mask bytes. Test whether a disabled base of 128 or negative differences can enter the zero. See also analysis/pass1.md.
* Bank 5 physical 00A384 and 00A4D8 decode as ORA $AD98 in pass-001. Both follow JSR C6B7 which saves Y at $07 and falls through to the C6BB rewrite. The bytes instead appear to be bank 13 and return word AD98. Inspect 01ADA9–01ADAA (LDY $07) as the alternate entry to AD9B. Both sites reload $08 and stage colors afterwards. The saved Y selects tile planes. Reconcile structural regions, inline call inventory and the direct AD9B path on redirect.
* Bank 3 update target $BFB5 at physical 007FC5 is the first byte of a long zero run. Type four has an initializer and cleanup word, yet its update points into this run. Compare it with the fixed cleanup sentinel before deciding whether a zero means a deliberate stop. The current data classification is preserved.

## Meaning and layout

Movement, actor, cart, display, and sound state use parallel arrays. Shared scratch has local aliases for the code that owns it. Hazard identities and the sword, gun and dynamite assignments are tentative. Equipment animation, range and the screen hints support these descriptions. The source retains mechanical names for the two range probes. No new gameplay route is claimed.

The 31 directory records agree on header size, first-row pointer, last-row pointer and cell count. Each sector grid is rounded up on both axes. Its inferred object base starts with the same three-byte dummy record in all 31 rooms. The object spans include the highest index reached by following sector links, which leaves some internal slots unproven and some tails unresolved in meaning. The distinction is internal to existing data regions. See records.py and the Room15Header example. Individual tile themes, graphic reuse, sound command usage and song boundaries remain uncertain.
