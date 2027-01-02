# Times of Lore · Manual classification exception

The user explicitly authorized a batch exception to structural proof for exactly two physical bytes. The full complement of pass-003 in decimal offset and length pairs was `[[127475,1],[128808,1]]`, including the 16-byte header in the offset origin. Both are $60 in fixed PRG bank 15. Pass-004 records them individually as generic Data with Manual provenance and unknown meaning.

| Lead | File | CPU | What remains ambiguous |
|---|---|---|---|
| R01-C | $1F1F3 | $F1E3 | The coordinate helper has already returned. The sprite initializer has callers at the following entry. Neither identifies a use for this byte. |
| R01-D | $1F728 | $F718 | The last pickup height ends at $F717. The destination helper starts at $F719. Neither identifies the intervening byte. |

The [prior review](redirect/r03-review/review.md) leaves a separate RTS and a detached literal plausible in each case. No new execution or layout evidence resolves that choice. Neither byte extends a neighboring object by implication. The 131,086 previously classified bytes retain their original evidence. The two Manual bytes bring mapped coverage to 131,088 of 131,088 under this exception. See [phase results](progress.md) and the [editorial review](../commentary/editorial-audit.md).
