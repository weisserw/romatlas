# Final editorial review of pass-002

Reviewed the [round two findings](../analysis/redirect/r2-context/handoff.md) against the assembly and the [physical inventory](review.json). Retained the verified first-round work and pass-002 collision changes. No map change or outstanding source work.

* [Shop transfer](source/game.asm#L6914) in [4,5,14,15] now names the pointer words CameraX and SpriteSet. The high byte test is equality to $FF. Save jumps from byte index zero to four and only copies the camera. Restore also reads $0142/$0143 at index two. The source of those sprite values remains uncertain.
* [Resistance](source/game.asm#L19475) in [12,13,14,15] subtracts an extra unit and clamps underflow. At strength $3C or higher and nonzero reserve, band 15 would index the $BD opcode of RecoverFromReserve. Kept the fifteen costs distinct from code. No direct caller is established. The [fifth ending lookup](source/game.asm#L20796) has separate artificial evidence.
* [Collision](source/game.asm#L9731) preserves the normal width copy and describes the alternate BIT return. Checked the null action word, synthesized RAM audio store and fixed-bank calls against redirect results. No new ROM routine or bank assignment is implied. Clarified the unconfirmed roles of ExitFlagBytes and InitialSteps.
* Checked preceding explanations for all 1,108 unique unit labels. Recurring descriptions belong to independent zero runs and switched pair identifiers. No raw numeric direct memory or control targets found. Apparent hex suffixes are ordinary words such as Face, Fade and Surface. Physical ranges, contexts and source locations remain intact. See [limits](uncertainties.md) for remaining interpretation questions.

[Toolkit audit](audit.json) passed for 1,215 regions and 1,705 unit records. The [fresh rebuild](verification.json) matches the input byte for byte. The [reading copy](reading-after.asm) was refreshed and matches the expanded source.
