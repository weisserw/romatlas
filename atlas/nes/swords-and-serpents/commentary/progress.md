# C3 handoff for pass-003

Preserved [C2](../analysis/round-2/commentary/progress.md) before preparation. [Carry checks](../analysis/c3/carry.py) compared both frozen snapshots, physical ranges, execution views, assets, layout and generated assembly. Only [region 494](../analysis/manual-fallback.md) changed. File [109059,109060) now has a Manual Data note and no label. Its role remains unknown.

[Review](review.json) covers 494 entries. All 653 reviewed units still match source labels and together cover 30,296 code and 100,791 other evidence-backed bytes. The remaining byte has a reviewed boundary note. No deferred readability ranges, address-based names or unresolved raw absolute or zero-page operands found. [Interpretation limits](uncertainties.md) remain. No new leads.

Checked the [reading copy](reading-after.asm) including the longest stretches between comments. Source references below use [game.asm](source/game.asm), two lines earlier than the reading copy.

- Lines 7869–7894 and 15732–15776 connect the equip tail jump to the five-byte notice lists, press and release, bank restoration and inherited return. Discard has its own entry.
- Clarified the last stat row before the HP comparison at 6503 and the 14-byte reverse step, view rebuild and one-based floor display at 20357–20398.
- CheckFloorEvents at 19629 tests all three sentinel bytes before splitting XY and following the payload. MarkEvent at 20630 advances by two while its byte index wraps, then selects the flag byte and bit.

Fresh [verification](verification.json) matched all 131,088 bytes, SHA-256 99f939e6f62a4b89cff8449dc68e8b2861bdc3e7edfab2dd47fc23b2e8547fbb. Reading copy refreshed. Final editorial acceptance pending.

## Final acceptance

The [editorial review](editorial-audit.md) and [strict audit](audit.json) passed after R3. Fresh [verification](verification.json) matched the input. The [reading copy](reading-after.asm) reflects the audited source.
