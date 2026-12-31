# Pass-003 editorial acceptance

The [full review](progress.md) carries forward the unchanged instructions and resource layouts from [pass-002](../analysis/round-2/commentary/editorial-audit.md). Every review unit name resolves to a definition. Split routine records cite the physical continuation in each region. A separate scan of the expanded source found no numeric address suffixes. The remaining explicit absolute BIT operands preserve alternate entries.

## Reading checks

Line numbers refer to the [expanded assembly](reading-after.asm).

- At 7941 the resource decoder saves scratch state and selects a bank. The comments distinguish the expanded offset from the encoded cursor. A high bit selects a repeated value. Literal runs move the cursor by the count plus one. Both paths consume a partial skip before filling the requested output.
- At 26623 and 26732–26832 the transporter draws alternate tiles from three columns over seven rows. The odd stride changes the selected columns each row. Reflected beams reverse the column and set the flip flag. Their origins are separate from the signed piece offsets used by portraits at 28796.
- At 35887–36191 the grid renderer locates packed colours after the tile array and consumes low pairs first. Mirroring changes both position and attributes. Clip tests hide or lower priority before camera projection. CompareWord at 6294 accepts equality, so a distance of 256 places X at zero. Hidden pieces still advance the sprite slot.

Checked the eight one-byte includes against their physical offsets, notes and review summaries. All preserve the ambiguity described in the [manual fallback](../analysis/fallback.md). No readability work remains pending. The 524,304 mapped bytes include 524,296 with structural evidence and eight classified solely by user exception. The [audit result](audit.json) and [rebuild report](verification.json) record inventory and fidelity separately.
