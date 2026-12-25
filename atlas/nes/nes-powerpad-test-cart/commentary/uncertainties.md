# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

The isolated SwitchReturnStack needs prepared stack bytes and has no established caller. Sprite toggles, DisableNmi and WriteFrameHex also lack caller evidence. See the [investigation](../analysis/investigation.md) for static boundaries and the [scenarios](../analysis/scenarios.json) for artificial contact changes. Physical contact polarity and audible feedback remain unverified. The assembly describes input transitions and register writes directly. No structural question arose from review.
