# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001

Completed current-source readability across the header, all eight 8 KiB PRG banks, vectors and all sixteen 8 KiB CHR banks. The 144 review entries cover the entire image, including one unexplained byte. 336 compact units link to their definitions in source/game.asm. The review includes 11,976 instructions, all 1,423 statically targeted control-flow destinations, the service jumps, all thirty chamber handlers and the common RAM, hardware and record fields. Bank-specific aliases distinguish title, bonus and finale calls. Reviewed queue publication, card assignment, word input, score operations, field aliases and shared exits. Source labels and review links checked after editing. Historical analysis/c1.py records the initial transformation only.

The local [verification](current-verification.json) passed byte-identical and reading-after.asm was refreshed. See [uncertainties](uncertainties.md) for D1-RTS and limits of the mechanical names. No classified range deferred. Final editorial audit remains pending.

## Final editorial acceptance · pass-001

Reused the current inventory and applied the [redirect finding](../analysis/redirect/r1/review.md) at the boundary between ClearWord and WordComplete. Reviewed matching cases and differences across stage data, negative score display, queued RAM sources, signed orb turns, stage 30 card assignment and its palette updates. Corrected misleading aliases, repeated table summaries and branch labels. Confirmed the rows of five, three and one in stage 9 and the eight checked positions of the nine-slot stage 12 puzzle. Added 38 nested records for grids, panels and other tables while retaining the prior units and line references.

[Audit](audit.json) passed with 144 regions and 374 units. [Verification](verification.json) was fresh and byte-identical. Reading-after.asm was refreshed. The [earlier verification](pass-001-pre-redirect-verification.json) records the source before the editorial changes. Both frozen inputs still match their current counterparts. This accepts the editorial inventory. The single unknown byte keeps structural classification incomplete.
