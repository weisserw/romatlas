# Commentary progress

Preparation began with all semantic review entries pending.

## Pass 002 handoff

Compared the map and state against the [saved round](../analysis/round-1/commentary/progress.md). Both moved from 944330b9 to 94f5949f. The generated assembly diff matched the two changed ranges exactly. [Carry checks](../analysis/commentary-2/carry.py) matched the verified source digest, ROM backing, layout, physical boundaries and unchanged region metadata. Carried 534 reviews and reviewed the two replacements. All 536 regions and 1,765 units across 262,160 bytes have current source references. No pending readability ranges. Editorial audit pending.

Checked long instruction sequences, operands and inventory against the prior review. Unrolled writes retain shared explanations. The two previous unknowns now have static classifications. [Unresolved meanings](uncertainties.md) include actor entry, IRQ fill intent and exact asset uses. No new structural leads.

| Reading check | source/game.asm | reading-after.asm |
|---|---|---|
| Kind dispatch through Work preserves X for the next slot. Kind 46 supplies an unchecked null address. The detached exit at physical $03DE2 has no known caller. | 24628–24673, 7278–7289 | 24630–24675, 7280–7291 |
| NMI jumps away from physical $1C208–$1C20A. The IRQ saves registers before dispatching by biased return address. | 20751–20841 | 20753–20843 |
| Repeated division leaves a remainder for each following digit. ZeroGlyph converts numeric values for display. | 14754–14793, 22977–23004 | 14756–14795, 22979–23006 |
| Attribute page and quadrant selection, mask merge and paired row wrap using preserved sign | 24014–24071, 24282–24326 | 24016–24073, 24284–24328 |

[Verification](verification.json) passed byte-identically after the carry and again after sharing the glyph constant. Source SHA-256 501b6e85b0209b9a19eb97c8200707250c2701484577a72653c4b4327786f662. Refreshed [reading copy](reading-after.asm).

### OAM field check

Reviewed all explicit sprite field displacements. DrawContinueDigits uses fixed entries 2 and 3 for tens and units (source 7903–7922, reading 7905–7924). DrawChoiceIndicator appends two entries at SavedSlot and advances by two entry widths (source 28392–28424, reading 28394–28426). Both now address the Y, tile, flags and X fields by name. Reverified byte-identically and refreshed the reading copy. Current source SHA-256 2ddcfb21cc548f512657e7a49ca641cd17f677726e86d23fa4e392fb759a407c.
