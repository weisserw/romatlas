# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001

- **R1-883D** remains structurally unknown. [The demo request array](source/game.asm#L32063) has four entries. G3:$8828 masks the rotation by three before the indexed read. The isolated $60 at physical $1884D follows those four bytes, and the independently called initializer begins at $1884E. No incoming edge or split literal established a routine in the first investigation. Compare analogous unmapped table tails and alternate entries in redirect. See [prior investigation](../analysis/investigation.md). No new classification claim.
- G1:$9DB4–9DC3 and G2:$A8B1–A8B2 are small gaps between actor paths. The graph, nearby indexed reads and little-endian target checks give no direct consumer. Their mechanical field layout remains open. G2 has six repeated words pointing to a return after the thirty map pointers. They are distinct from the section streams and have no established caller.
- The flash loop reads active-low light during a sprite-zero window. The input studies did not emulate Zapper play. Equipment names describe the effect of bits on contact, palette and pose. Specific pickup identities and encounter artwork are tentative. Audio names refer to channels, masks and timing. Most scene-to-sound associations and unused DMC boundaries remain open. Alternate sound-test entry and ordinary final encounter progression are unconfirmed.

## Final review

The [redirect review](../analysis/redirect/r1-883d/review.md) found no structural discriminator for R1-883D. The initialized boss and rescue sequence were reached in [separate artificial runs](../analysis/gameplay.md). The longer programmed DMC span ends at $FF00 inclusive, overlapping the first period byte if the transfer finishes. This fixes the programmed bounds without asserting playback or original asset boundaries.
