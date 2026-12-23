# Round 1 commentary handoff

- Status: complete for the current classified source (pass-002, map unchanged). Final audit not run.
- 827/827 regions and 938/938 units reviewed. All code was read in full. 135 data regions are format-level only (list of unread contents in commentary/progress.md).
- Rebuild: byte-identical (commentary/verification.json). Reading copy: commentary/reading-after.asm.
- Edit commentary/notes/, then run commentary/tools/build.py --write and review.py.
- Best redirect items (commentary/uncertainties.md): R1 text tree plus 1290 messages, R2 first picture pack is one object, R3 sprite set table and 14 sets, R4 song tables, R6 doubtful room "text word".
- Still open: room script opcodes, seven-byte room records, game tables, 12 trailer bytes.
- Toolkit: TI-5 added (analysis/toolkit-issues.md); no blockers.
