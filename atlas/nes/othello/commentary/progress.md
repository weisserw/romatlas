# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · C1 handoff

Completed the initial reading pass against pass-001. All 405 regions and 784 inventory units cover [0,40976) with no gaps. No deferred classified ranges or unknown bytes. Fixed PRG slots [0,1,2,3]. The inventory locations refer to source/game.asm. Final editorial acceptance remains pending.

The source names controller events, status flags, display and search storage aliases and every direct control target. Inline pointers and key tables are now assembly words and byte selectors. Comments follow the board from legal scans through capture, undo, demonstration and search. Data labels separate captions, palettes, book layers, edge weights and fifteen sound streams. Local script analysis/write1.py and companion notes document the initial edits only. Maintain the live source directly on later passes.

The five little-endian opening layer sizes are 5, 12, 46, 252 and 1653. Walking the length-prefixed lists produced 1, 2, 8, 36 and 214 lists respectively, ending exactly at CPU $C5A3. Six ternary digits reach 729 adjustments there, leaving a single byte before the PPU records. Exact strategy and several isolated calling conventions remain uncertain. See [redirect questions](uncertainties.md).

Fresh [verification](verification.json) passed byte-identical against input SHA-256 5b580ee1be7ae8a4b6a47088390912b3139162b138a2ceea5201b70f6afbc3c9. Refreshed [reading copy](reading-after.asm). This is a source readability assessment only. No toolkit issues found.

## Round 1 · Final editorial acceptance

Reused C1 and reconciled [R1-001](../analysis/redirect/R1-001/handoff.md). Corrected the fallback, stack, queue, board tables and audio notes. GameEndStop identifies the shared delay byte within the frozen zero run. Aligned review locations with labels, inline operands and continuations. Checked symbols including suffixes, direct operands and physical coverage. [Remaining uncertainties](uncertainties.md) concern interpretation only. No deferred ranges.

[Audit](audit.json) passed all 405 regions and 785 units spanning [0,40976). Fresh byte-identical rebuild and refreshed [reading copy](reading-after.asm). Source SHA-256 1876a1f8eceee3accbe9c54714a923129413f234601568bd5e45f8000cdc83c5. No phase-1 map changes.
