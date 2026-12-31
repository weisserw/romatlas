# Round 1 commentary handoff

Pass 001 is the frozen input. All 588 scaffold regions covering physical [0,131088) are reviewed, including all 12,012 instruction starts, the header, data and fill. No pending source ranges. [Review inventory](review.json) records 610 routine, stage or data ranges in 881 pieces split at provenance boundaries. Fixed code leaves the two switched slots unspecified unless a service or caller supplies the bank. The buildable listing keeps the original physical boundaries, uses local binary slices, and spells out the dispatch and CPU vector words with their destination names.

## Reading checks

Line numbers refer to [source/game.asm](source/game.asm). [Reading copy](reading-after.asm) has two additional header lines.

- 1431–1504 decodes effect volume, timer bits, timer-low byte and cursor advance. The shared dispatch accepts effect tokens 1–15. The music directory has 24 named words and no runtime upper-bound check.
- 2095–2192 stages short or split poses, flips buffers and transposes pattern bytes. Projection at 2325 feeds the sprite layouts. The pose calculation at 8927 divides remaining depth by 25 using the helper at 15673.
- 4148 packs neighbor states into the junction mask. Record formats at 4713 and the deferred transfer loop at 18156 explain how tile changes reach the PPU.
- 6579 and 6843 separate projectile and glove contacts, with per-type limits and sign packing. Actor dispatch at 8598, ball motion at 9021 and wall handling at 14970 connect those results to face bits, queue operations and scoring. The tracking and charging actors at 11153 and 11339 have distinct movement phases.
- 6564 and 12904–13108 connect room records to five packed exit bits, counted lists, tile allocation, trailer and type-specific setup. Exit selection at 13870 advances its destination cursor only for set bits. The queue at 14238–14279 gives pose changes priority, then uses the action words at 14463. GameFrame at 16863 and Nmi at 18060 show the frame handoff, bank restoration, DMA and transfer order.

Compared stream limits, arithmetic, branch destinations and table consumers in the reading copy. Repaired descriptions of division versus multiplication, command bounds, the shared ramp entry and aliases for reused scratch. The reverse draw-order scan at 15547 writes the same element twice. The original behavior is retained. See [uncertainties](uncertainties.md) for remaining semantic limits.

[Fresh verification](verification.json) passed byte-identically, SHA-256 ad60ef1b62cd1b3bc02a9320376067347a8ab2ebbe46e1616693d8379c9d9a7b. The reading copy was refreshed after verification. Classification remains the outcome of pass 001. Final editorial audit remains pending for the coordinator. No map changes or new structural leads.

## Coordinator acceptance

[Final editorial review](editorial-audit.md) incorporated the redirect findings without moving source lines. The [final audit](audit.json) passed with a fresh byte-identical rebuild and refreshed reading copy.
