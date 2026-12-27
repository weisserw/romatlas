# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 complete on pass-002

[Round 1](../analysis/round-1/commentary/progress.md) remains intact. Both frozen inputs changed from c48552e1 to 487bb2e5. Compared generated listings by physical interval, verified the earlier source hashes and image, then reconciled the changed data and its readers. All code boundaries match. The [historical migration](../analysis/c2refresh.py) must not be reapplied over maintained source.

[Source](source/game.asm) and [definitions](source/symbols.inc) cover the header, all 10,426 instructions, PRG data and 32 CHR pages. [Inventory](review.json) covers all 500 regions, 262,160 bytes and 455 units (220 code, 235 data). Of 697 unit records across region boundaries, 590 retain identical names, spans, summaries and context from the prior review. Source lines were refreshed throughout. No current-source gaps or deferred intervals.

- Separated the alternate screen prefix and nametable, four DAC arrays, and 54 bank selectors from the 22 speed rows. Documented the two event sections and the final route triple.
- Named the frame, size and piece lists for 20 shape sets and linked all three pointer tables to their labels. Checked every terminated list against the physical pool. Added SpriteEvenTile and traced the ranking, palette and late sound paths. [Unresolved meanings](uncertainties.md) remain qualified in source.
- Both source batches and the [handoff rebuild](verification.json) matched SHA-256 38c3d949c70b20f1d24ab6e7e1e5775e64a12aa6c1a8efe23acad5414aa5ca24 byte for byte. Refreshed [reading copy](reading-after.asm). [Checks](../analysis/ccheck.py) confirmed the expansion, source hashes, instruction count, every unit link and zero raw memory or control operands. Map and state still match the frozen inputs.

Final editorial audit pending. No new structural question or toolkit issue found.

## Final editorial acceptance

[Editorial findings](editorial-audit.md) address r02-readers and correct the ending cue explanation. [Official audit](audit.json) passed all 500 regions and 722 unit records representing 480 distinct units. Fresh [verification](verification.json) matched every byte, [reading copy](reading-after.asm) refreshed, all source hashes and unit links checked. No pending work. The [remaining uncertainties](uncertainties.md) concern meaning or use.

## Archive repair

[Normalized four text tables](archive-repair.md) for archive restoration. The strict audit, byte comparison and unit link checks passed again. Existing interpretations and open questions stand.
