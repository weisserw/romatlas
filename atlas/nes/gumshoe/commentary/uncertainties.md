# Commentary uncertainties — pass-002

- **R1-883D** is now Manual Data by user authorization. In G3 with PRG banks [12, 13, 14, 15], the [two-bit lookup](source/game.asm#L32044) selects the four requests immediately before [file $1884D](source/game.asm#L32070). The initializer has its own entry at $883E. The [prior review](../analysis/redirect/r1-883d/review.md) found no continuation to the intervening $60 or independent data consumer. An isolated RTS and noncode remain plausible. The assembly label marks its location only.
- G1:$9DB4–9DC3 and G2:$A8B1–A8B2 are small gaps between actor paths. The graph, nearby indexed reads and little-endian target checks give no direct consumer. Their mechanical field layout remains open. G2 has six repeated words pointing to a return after the thirty map pointers. They are distinct from the section streams and have no established caller.
- The flash loop reads active-low light during a sprite-zero window. The input studies did not emulate Zapper play. Equipment names describe the effect of bits on contact, palette and pose. Specific pickup identities and encounter artwork are tentative. Audio names refer to channels, masks and timing. Most scene-to-sound associations and unused DMC boundaries remain open. Alternate sound-test entry and ordinary final encounter progression are unconfirmed.

## Execution and audio limits

The initialized boss and rescue sequence were reached in [separate artificial runs](../analysis/gameplay.md). The longer programmed DMC span ends at $FF00 inclusive, overlapping the first period byte if the transfer finishes. This fixes the programmed bounds without asserting playback or original asset boundaries.
