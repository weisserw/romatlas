# Commentary uncertainties

Names and comments are static interpretations of code, data and rendered graphics unless stated otherwise.

## Unresolved
- Bank 7 CPU $C2D5 (file 0x1C2E5), $60: meaning unknown. It could be a leftover RTS or a stray data byte; nothing refers to it. The map lists it as generic data only because the user authorized that fallback for this one byte, not because its use was proven. Both reviews left it unknown: analysis/redirect/r1-a1/unknown-byte-review.md and analysis/redirect/r3-a1/unknown-byte-review-r3.md.
- 6:$A54B: three pointers and three small sprites. The format is clear, but no operand, immediate or pointer refers to it.
- Fifteen dissolve patterns at 6:$8072: only number 2 is ever selected (one writer, 6:$91E9). The names describe shapes.
- 0:$8565 VanDetail: a small round spot on the van, probably a lamp.
- GF_EXTRA_SPRITES (bit 0 of $0420) is tested, but nothing was found that sets it.
- ENEMY_LEAVE_ONE_WAY and ENEMY_LEAVE_OTHER_WAY: the code separates two sides, but which is left on screen was not settled.
- Sounds 8-13, 15, 17-20, 24 and 28 are never requested on decoded paths. They are named by number.
- Room objects 3, $14, $28, $29, $34 and $39 are not used by any table that was read.
- One spare byte each, purpose unknown: 4:$A93C (ninth byte of the 8-byte body mask 24) and 6:$AE16 (eighth byte of the 7-byte tile block that starts at 6:$AE0F).
- Routines without a caller are labelled and commented mechanically, with "No caller was found" or similar.

## Settled in round 3
- Bank context: every fixed-bank routine that reads $8000-$BFFF now says which bank it needs or that it reads its caller's bank. Five routines without a caller (7:$F015, $F073, $F1BC, $F1DD, $F65D) stay unspecified.
- Never reached: 7:$C18C-$C19D (the largest room view is 58, so view 59 is unused), the jump at 7:$E610, and the return after the result screen in 6:$90A4.
- The fourth searchlight (4:$8D67, 7:$ED15) can get the sniper shot at while it is not drawn. Shown with patched light positions. Four lights on one screen are impossible at Lieutenant rank and rare above it; natural play never showed more than three.
- 7:$DD24: the leftover value is TargetTilesVisible ($63), last written as a sprite x position. No silhouette tile was lost in 523 clipped frames.
- 5:$8DF0: one enemy fills both silhouette records of his floor. Confirmed in a RAM-patched rope scene.
- 6:$913D: the enemy who loses a rescuer stays marked as seen, so enemies stop moving on the rope and scope screens. Confirmed in a RAM-patched run: none of 16 moved in 300 frames, 12 did with the mark cleared.
- 4:$A958 reads the high x byte of the eighth searchlight instead of ShotActive. That byte is never zero in the three sets, so the mark is always drawn. By reading and path data, not traced.
- 6:$AC95: with nobody in view the index reaches EngineFlags. By reading only; the lost sound tick was not observed.
- Ultimatum at Commander rank was completed with buttons only (three hostages freed, no losses).

## Settled since round 1
- 7:$EF39, $EF5E, $F3C1 and $F3CF have direct callers. Only the alternative instructions after their first branch are never reached.
- 6:$92F7 is not reached on decoded paths: ControlStyle is always 1 when the building is entered, and its other writer (7:$D4FF) has no caller.
- Button-only runs of Training, Target and Jupiter confirmed the firing posts, window entry, braking on the rope, stairs, kills, freeing hostages and the TOTAL VICTORY report. Not seen without RAM patches: a kill through the scope and the clock running out.
- 6:$9168 counts shots in one encounter. The second shot loses the rescuer on Trigger and Jupiter.
- A killed enemy is removed when his falling animation ends (6:$AD0A) or when the player leaves the view, whichever comes first (6:$9293). A hostage counts as freed only on leaving the view.

## Tentative readings
- Rescuer, sniper and mission names come from on-screen text and menu order.
- "Angel" for the figure on MapWalkPath is based on its picture.
- Graphics bank descriptions come from appearance and use.
- Possible bugs in the original: 4:$8385 uses the right-facing picture for a left-facing hit; 6:$AC41 tests $80 where $8B looks intended; 7:$F22E wraps the wrong address byte;
  the comparison at 5:$8496 has no effect; the three "no rescuer" tests in 5:$9262 compare A instead of Y, which is harmless (found in the final audit, by reading). Comments describe the actual behavior.
