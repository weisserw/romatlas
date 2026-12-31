# Round 3 commentary

Preserved the [complete round 2 tree](../analysis/round-2/commentary/) before preparing pass-003. Both current files differed from their frozen predecessors. The [transfer checks](../analysis/commentary-3/carry.py) compared map records, execution views, generated assembly, layout, local image and review references. The only generated change was a comment at file $1FD90–91. The two jumps still name a CPU target. The [Manual Data fallback](source/game.asm#L18289) supplies no format, entry contract or execution evidence. See [uncertainties](uncertainties.md).

All 670 [regions](review.json) reviewed across 131,088 bytes, including 594 code regions (25,055 bytes), 75 prior non-code regions (106,031 bytes) and the two fallback bytes. Reused 284 distinct units and [earlier checks](../analysis/round-2/commentary/progress.md). No new structure or symbol inferred. No deferred readability ranges.

## Reading checks

Checked the [listing](reading-after.asm) for gaps around binary ranges and long code stretches, including division, gauge wear, badge output, projectile tests, impulses and clipped sprites. Links below use source lines.

- [Menu](source/game.asm#L2433) disables NMI and [TestMonitorEntry](source/game.asm#L18606) masks the handshake bit. Both jumps supply zero. The stored decode crosses into [setup](source/game.asm#L18298).
- Clarified [forward](source/game.asm#L12312) and [rear](source/game.asm#L13638) projectile windows. After subtracting the shot from the biased rival tile, both axes must fit −2 through +1 before the layer test permits a stun.
- Clarified how [StartImpulse](source/game.asm#L16585) caps both live and copied components before clearing speed. [Opposed motion](source/game.asm#L7704) can cancel when low bytes match.
- [Slot lists](source/game.asm#L17596) supply OAM offsets. The [right edge](source/game.asm#L17411) tests carry while the [left edge](source/game.asm#L17556) tests sign before emitting each lower sprite.

[Fresh verification](verification.json) reproduced all 131,088 bytes. Assembly SHA-256 424f19b5f4a88c6b3d57c009c0b8e840cecad7e25a6020bc6fdaae4b89d2e6e6. Refreshed the listing and checked all changed passages. Editorial acceptance pending at handoff.

## Threshold checks before handoff

Corrected [BleedTurnSpeed](source/game.asm#L16628) to include equality with HalfLimit. It halves speed in place and writes the shifted components to push copies only. [Spin](source/game.asm#L15858) subtracts 5 from speed 10 onward and [slide](source/game.asm#L15883) subtracts 6 from 20 onward. Clarified [surface spin](source/game.asm#L8032) and [corner penalty](source/game.asm#L16156). Checked [rollback](source/game.asm#L14395) caps at 39 and [surface skid](source/game.asm#L8063) includes 32. Synchronized repeated inventory summaries, rebuilt byte-identically and checked these edits in the refreshed listing.

## Final acceptance

[Editorial review](editorial-audit.md) and [strict audit](audit.json) passed on pass-003. The audit repeated byte-identical verification and refreshed the reading copy. No deferred review.
