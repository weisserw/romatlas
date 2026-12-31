# Round 3 commentary on pass-003

Current-source readability complete. Preserved [round 2](../analysis/round-2/commentary/) in full before preparing the new baseline. Frozen state and baseline now match pass-003. The generated assembly differs only in comments on the four new Manual Data bytes. Checked physical ranges, prior bank views, image, layout and source references. [Inventory](review.json) covers all 131,088 bytes in 834 reviewed regions with 1,264 reviewed units. Carried names and unaffected reviews, revised four summaries and remapped line references. No deferred ranges.

Checked long stretches of logic and data consumers in the [reading copy](reading-after.asm). Locations below refer to that copy.

- 2920, 6818, 7004 and 11270 document the exceptional bytes. At 13992 RunAirHandler doubles the type, stacks a biased address and leaves clipping as the continuation. This explains why the type $47 word skips the third byte.
- 1547 follows the one-based song number through reverse pointer installation, clearing channel state and priming the first tick. 6514 follows eight wobble offsets through the signed exit choice. 14236 shows how fractional borrow affects the whole vertical coordinate.
- 14759 follows allocation through the stacked initializer and caller restoration. 16573 converts a page number to a banked stream pointer with low-byte carry. 17911 distinguishes positioning, spaces and glyph travel. 2559 and 18535–18588 connect the screen directory to text emission and separate palette and attribute lists.

[Fresh verification](verification.json) rebuilt byte-identically with SHA256 0baca9bef3ce3c1a73876741934ed88e751a88e02be43963449a6fba07e97a92. Reading copy refreshed. [Uncertainties](uncertainties.md) retain the distinction between manual classification and unknown meaning. No new structural question or toolkit issue.

## Final editorial acceptance on pass-003

[Strict audit](audit.json) passed with 834 regions and 1,264 units reviewed. The audit rebuilt all 131,088 bytes identically and refreshed the reading copy. Assembly SHA256 52c3fef7bab45f562a21fc100675ec52f3a6ab4174489687c1388b49a4fce62c.

Checked all four Manual Data notes and summaries against adjacent exits. At 6819 phase two skips two $60 bytes and only the first has a supported return path. Compared both axes at 14194–14264. At 14242 A holds whole pixels until the store replaces the exhausted shift counter in WorkHi. The following subtraction propagates fractional borrow. No pending editorial ranges.
