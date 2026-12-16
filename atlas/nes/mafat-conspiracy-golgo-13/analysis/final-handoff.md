# The Mafat Conspiracy · NES · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

**Four bytes are Manual Data by explicit user authorization for this batch only.** The verified pass-002 complement was four bytes, within the ten-byte limit. The original 742 regions cover 262,156 bytes with independent structural support. The [manual fallback record](manual-fallback.md) identifies the remaining four entries. Each has length one, confidence zero and unknown meaning. No evidence establishes whether these bytes originally served as code or data.

| File offset including header | CPU | Prior ambiguity |
|---|---|---|
| 116909 ($1C8AD) | $C89D | A possible stack pull lacks a matching saved byte on known paths. |
| 123911 ($1E407) | $E3F7 | A possible return sits between the last raster record and IRQ. |
| 124400 ($1E5F0) | $E5E0 | NMI begins one byte beyond a possible interrupt return. |
| 126815 ($1EF5F) | $EF4F | A tail jump bypasses a possible return. Similar bytes elsewhere have different roles. |

The [map](../maps/current.json) contains 23,222 Code, 99,855 Data including the four manual bytes, 8,011 Text and 131,072 Image bytes. The [prior handoff](pass-002-handoff.md), [rejection review](redirect/r02-returns/review.md) and [investigation ledger](investigation.md) preserve the original findings. R1-01 and R1-02 remain accepted as Static. No new lead or reachability claim follows from this change. [Scenario coverage](scenarios.json) includes 3,115 instruction starts under ordinary input and 1,723 additional starts with debugger assistance. Later stages and credits were reached with edits.

## Final acceptance

The internal state and portable map validated. The [checkpoint](pass-003-verification.json) and the [commented assembly](../commentary/source/game.asm) both rebuilt all 262,160 bytes identically. The [strict editorial audit](../commentary/audit.json) passed for 746 regions and 1,239 units. The [reading copy](../commentary/reading-after.asm) is current. No source review is deferred. See [uncertainties](../commentary/uncertainties.md) for unresolved meanings and [verification](../commentary/verification.json) for source and ROM hashes.

NES-001 remains a suspected input protocol issue with a tested full-button-state workaround. It does not block this handoff. Archive selection is prepared. The workspace, original ROM and historical evidence remain local.
