# Alex DeMeo's Race America

## Terminal incomplete at pass-002

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Rounding hides two one-byte gaps. Of the classified bytes, 38,484 are code and 223,674 are data including the header, text and graphics. The map assigns 20,109 code bytes to observed instructions and 18,375 to static inference. This is a provenance count. It includes assisted execution and excludes two observed bytes represented within a static BIT instruction. See [progress and bank counts](progress.md), [gameplay](gameplay.md), [milestones](scenarios.json) and the [current map](../maps/current.json).

## Lead decisions

[Round 1](redirect/r1-contracts/review.md) produced five proposals. All five were accepted after independent review.

| Lead | File offset | Decision |
|---|---|---|
| drag-descriptor | $ACDD–$ACE1 | Five reads by the object configurator establish a frame pointer, tile selector and sprite limits. |
| menu-descriptor | $1F54C–$1F550 | The same five-byte contract applies. The frame address depends on the selected low page. |
| voice-return | $182D7 | A callback returns on the same byte that supplies a volume value. Both roles are documented. |
| envelope-bit | $182EF–$182F1 | The static BIT preserves the accumulator and consumes the alternate LDA. The map cannot express both instruction boundaries simultaneously. |
| sound-compare-stub | $18211–$18215 | Moderate confidence. The amplitude cycle and next callback bound a compare, zero-distance branch and return. The branch idiom recurs elsewhere. Timing purpose and actual entry are uncertain. |

## Coordinator rejection review

I checked the [round 2 reasoning](redirect/r2-boundaries/review.md) against the physical windows, menu and sound vector words, previous reference tests and assembly. Both candidates contain $60. A valid return stack would let either execute as RTS. Unlike the compare sequence, neither contains internal flow or a repeated field that predicts a return there.

* **text-extra-return** at $1124 maps to $9114 on [0,1,14,15]. The text reader returns independently with carry set or clear. DrawResultsFrame starts at $9115. InstallState takes complete callback words, and the results slot already assigns both callbacks to $9316. The DMC word match supplies no callback contract.
* **effect-extra-return** at $180CC maps to $80BC on [12,13,14,15]. StartEffect jumps to the register restore routine which returns to its caller. The other two such jumps are followed by different instructions. TickEffects reads two bytes starting at $80BD plus a doubled seven-bit selector. That addressing cannot reach the preceding byte. The separate volume lookup supporting voice-return has no counterpart here.

These tests reject specific callback and data interpretations. They leave both a vestigial return and an isolated literal plausible in each gap. Forcing either entry would demonstrate only opcode behavior. No useful test or unverified ready lead remains. Reopen if an independent control transfer, computed pointer or data layout discriminates between those roles. The [commentary uncertainties](../commentary/uncertainties.md) preserve the remaining semantic limits. The local toolkit report records NES-001, a nonblocking limitation on overlapping instructions.

## Acceptance

Pass-002 map and frozen commentary state agree. Both store and map validation passed. The generated checkpoint and [annotated assembly](../commentary/source/game.asm) rebuilt byte for byte. [Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 1,145 regions including both unknowns and 1,713 review units. The [reading copy](../commentary/reading-after.asm) reflects those edits. The final refinements to music records and screen resources do not introduce transfers or reads into either gap.
