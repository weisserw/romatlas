# Pass 003 commentary

All 524,304 bytes reviewed across 1,892 entries and 3,386 units. The map has 1,569 code regions (56,752 bytes) and 323 non-code regions (467,552 bytes). No deferred readability ranges.

Both map and state changed from a2a6b6c6 to 0b318af7. Preserved the [entire prior pass](../analysis/round-2/commentary/) before preparation. All 1,891 prior regions, evidence and execution views match. The only change in generated assembly was a note above the existing one-byte inclusion. Reused the verified source annotations after comparison, keeping the fresh mapping and local assets. Checked every inventory location. All 6,454 symbols and assembled statements remain unchanged.

[DefeatActor](reading-after.asm#L15617) returns before the [Manual Data byte](reading-after.asm#L15647) at file $33527 in PRG 25. The following distance arrays serve [contact](reading-after.asm#L15169) and [attack](reading-after.asm#L15480). No unit crosses the byte. The user exception resolves classification. Its meaning remains unknown, with a spare return and a spacer both possible. [Open questions](uncertainties.md) include resource semantics, saves and unassisted progression.

Reviewed long instruction stretches and clarified repeat cursors, shot variants, preset selection, sprite stores and all seven sample checks. [CheckPanelSample](reading-after.asm#L19409) follows the bank switch through the biased pointer, 190-byte sum and failure flag to bank restoration. [CheckTerrainBands](reading-after.asm#L22985) shows the row stride, wrapped height difference, stall on invalid terrain and optional second half.

[Fresh verification](verification.json) and [strict editorial audit](audit.json) passed. Both rebuilt the original SHA-256 2f13832fb970600412863df1fa414e85a70c0cedf40986a4e788e9160e39e705 byte for byte. The [reading copy](reading-after.asm) is current.
