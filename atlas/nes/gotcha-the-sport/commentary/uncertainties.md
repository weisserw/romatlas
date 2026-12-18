# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

- [Light sampling](source/game.asm) uses the second port and staged sprite groups. The masks, phase ordering and actor checks are static observations. The debugger cannot demonstrate an optical hit, so precise real input timing and physical-device behavior remain unverified. See [NES-01](../analysis/toolkit-issues.md).
- The separate wave update and command handlers are structurally coherent. Both source-pointer bytes in LoadWaveTable and LoadModulationTable are read from the same indexed RAM location. The intended table base, natural selector use and presence of any usable expansion device are unconfirmed. The fixed PRG and CNROM header remain the source of bank context.
- The fourth animation sequence, a few sound requests and isolated wrappers have no established normal route. Numbered actor slots describe storage and movement. Their precise artwork and game identities may vary with area and pose.
- GameplayParameters includes some small unassigned intervals. The known pickup search consumes fifteen four-byte records. Some trailing bytes and the short suffix of the final metatile group remain semantically unresolved. StatusTail reads across the first map boundary, so the labels describe entry points rather than exclusive ownership.
- No conflict with the physical classification or new structural question surfaced. Revisit detached use only if a new selector trace or optical-input capability becomes available.

## Redirect findings

The [stream walk](../analysis/redirect/r01-static/handoff.md) found no wave or modulation table loads among the 24 request lists. Channel eight occurs only in the immediate end stream. This narrows the evidence for expansion audio without ruling out detached code. The three bytes after the snow metatiles and the four after the pickup search remain data of uncertain purpose. The RAM-assisted return and interruption tests confirm downstream handling while bypassing physical light detection.
