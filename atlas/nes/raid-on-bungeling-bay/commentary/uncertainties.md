# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

[PrintTitleThenPoll](source/game.asm#L1601), file $078A through $078C, is a static text entry in the upper NROM mirror [0,1,0,1]. ReadLogoAddress returns immediately before it. The logo path jumps to TestExtraLine directly after clearing the credit page. The intervening JSR fits a prepared TextLow/TextHigh pair, current PPU address and normal stack. PrintTileString leaves that pointer at zero, exactly where PrintFollowingText expects it if the pad comparison succeeds. The two terminated runs at LegacyTitleText supply a compatible layout, without establishing any call or pointer setup. The fixed neighbors, matching printer and pointer handoff favor an entry over an unrelated three-byte literal. No claim of an actual caller or historical use. Trying the pad chord on the normal path would test the erased buffer, not entry at $C77A.

[Competitive play](../analysis/redirect/r1/notes.md) was selected with ordinary input. A camera edit brought the same turret into view for two controlled comparisons. Right+A increased the pad-two heading index and fired a shell. Left+B moved the index the other way and launched a guided shot. Aim changed every fourth turret update. The separate pause test confirmed a release and another Start press after the cue.

[Auxiliary input](source/game.asm#L2789) counts transitions on $4016 D2 during competitive play. This matches the microphone input on original Famicom controller II as documented by [NESdev](https://www.nesdev.org/wiki/Standard_controller). The recorded routes did not demonstrate a transition. No specific peripheral for this North American image or actual microphone use is established. The threshold bypasses normal reserve steering and the meter shares sprites with the shot.

[Supply paths](source/game.asm#L4964) have three route choices per factory. The final waypoint also identifies the factory whose strength rises by two. The numbered pools have clear coordinate and route mechanics, but the individual vehicle identities and visits to all waypoints remain unconfirmed. [Flight exit](source/game.asm#L3221) tests the cached production index. [Free flight](source/game.asm#L2647) tests the HUD factory digit. The two can differ after a hit, and the rate can be capped at one while several factories remain.

Redirect checked the neighboring jumps, text pointer behavior and paired runs together. No direct reference to the separate entry or string pair was found. Natural invocation remains unresolved. No outstanding structural question or unread source range.
