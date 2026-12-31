# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

### Round 1 in progress
Prepared from pass-001. Fresh baseline identical. Local editing notes in ../analysis/notes{0,1,2,4,7} cover the 16 KiB pages indicated, excluding the common reset tails. Pending integration, operand names and review for all regions. Remaining detailed code walk on pages three and five. Preserve the baseline files.

### Integrated source
All 20,252 instructions and local data included. First assembled draft SHA-256 dc7e5a080eed7e101d2a5748b43126e937235d6fbc3ec9474b488b6a64b74c12 verified byte-identical. Review inventory candidate in ../analysis/scratch/review-draft.json. Remaining work is reading-copy QA, corrections and final inventory and handoff. Edits staged by ../analysis/edit.py and notes files, source/game.asm is the maintained assembly.

### Round 1 commentary handoff

Covered all eight 16 KiB PRG pages, all 32 pattern pages and the header. The [maintained source](source/game.asm) includes RAM overlays, actor offsets, task states and launch words, named control transfers, word dispatch tables, data uses and stage explanations. All 126 inventory regions and 713 units are reviewed with checked source anchors. Remaining semantic limitations are in [uncertainties](uncertainties.md). No pending classified source, unknown bytes or concrete readability repairs identified. The final editorial decision and audit remain with the coordinator.

Reading-copy checks used [reading-after.asm](reading-after.asm). The corresponding game.asm line is two lower.

- Lines 1191 and 1491 connect score tokens and private loop-stack handling to the sound data. Lines 3598 and 3828 connect nibble packing to the season check and selected-team count. Line 5908 shows the script return-word dispatch.
- Line 7123 follows flight displacements through signed magnitudes, ratio lookup, axis exceptions and scheduled rise and descent. Lines 9242 and 14326 connect the first kick formation, release and range check. Line 14863 connects the seventeen-byte field format to attribute addressing.
- Lines 15315, 15422 and 16076 cover opcode bounds, contact permissions, reciprocal hits and the strength test leading to a timed contest or fall. Lines 19248, 22554 and 24324 trace sender continuation, control transfer and the signed route loop. Line 24616 describes the play grids and directories.
- Lines 24927, 25323, 25407 and 26144 cover split row fills, priority and stack selection and script assignment. Line 26704 covers fractional motion, clipping and projection. The last CHR block appears at line 28120.

During integration an automatic return-word substitution mistook a RAM pair for a page-five callback. The mismatch at physical 95366 was corrected by requiring the original word and effective page to match the target. Reading-copy review also corrected aliases for input samples, horizontal panel scroll, route deltas and biased actor attributes. Final [verification](verification.json) is byte-identical, assembly SHA-256 96ac28ecf69a6a393502bbfe35d93b6eecf400d3988cef1dfe6f3c9a0898a5d8. Reading copy refreshed after verification. Use the maintained source for later changes. Editing notes and integration scripts are historical records, not a regeneration step.
