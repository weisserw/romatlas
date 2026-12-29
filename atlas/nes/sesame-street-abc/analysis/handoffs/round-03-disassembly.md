# Round 3 disassembly handoff

- Start commentary from **pass-004**: maps/pass-004.json, generated/pass-004, analysis/state.json. maps/current.json is identical.
- ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).
- Two of those bytes are the authorized fallback below, not proven. Evidence-backed: 65550. Fallback: 2. Unknown: 0.
- Verification: map valid, byte-identical rebuild (../pass-004-verification.json), ROM hash unchanged.

## Changed regions
This list is complete. All other regions are the same as in pass-003, including ids and order.

| Old id | New id | File offset, length | CPU | Fields changed |
|---|---|---|---|---|
| 355 | 355 | 11522, 15 | $ACF2 | label: AnimateLetterFromPole to AnimateLetterToSlot (L-009) |
| 399 | 399 | 12787, 1 | $B1E3 | kind: Unknown to Data; provenance: Static to Manual; evidence. Label UnknownByteAfterWheelFrameRotate and confidence 0 are unchanged |
| none (gap) | 891 | 25491, 1 | $E383 | new region: Data, Manual, confidence 0, label UnknownByteAfterArrowPalette, evidence |

Region 891 is last by id but sits between regions 705 and 706 by offset. The map's next_id went from 891 to 892.

## Fallback record
- Bytes: file 12787-12787 (CPU $B1E3, PRG bank 1) and file 25491-25491 (CPU $E383, PRG bank 3).
- Prior ambiguity: each is a lone $60 that could be an orphan RTS or data. No reference was found. The reviews stand: ../redirect/round-01/review.md and ../redirect/round-01b/review.md.
- Authorization: the user, 2026-12-28, for these two bytes only, relayed by the coordinator.
- Method and provenance: map.annotate as generic Data, Manual, confidence 0, no code view.
- Meaning: unknown. Code versus data is undecided.

## For commentary
- The source already uses all three labels, so no label needs an edit.
- Comments on the two bytes must keep saying that code or data is undecided. Text that calls them unclassified or unknown in the map needs an update: they are now Data by authorization. commentary/uncertainties.md may need the same.

## Leads and tools
- L-001 and L-007 are closed by fallback. The question behind them is unresolved, and the reopening condition is kept. L-009 is done.
- ../tools/annotate.py and ../tools/names.py reproduce pass-004. Use annotate.py --apply only with an empty store.
- No game run, no new research, no new toolkit issue.
