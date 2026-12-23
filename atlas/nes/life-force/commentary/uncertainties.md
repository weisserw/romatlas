# Commentary uncertainties

Mechanics below are read from the code; the open part is stated. None blocks reading the source.

## Two bytes classified by fallback
- 5:8220 (file 82480, `UnreferencedByteBank5`) and 7:EF6D (file 126845, `UnreferencedByteFixedBank`): each is $60, meaning unknown. The map calls them data only because the user authorized that fallback; it is not proven. RTS is the likeliest reading, but no branch, call, pointer or table is known to reach them.

## Entries without a known caller, tables without a known reader
- Bank 7: StartLongDelay EE03, NextModeAfterDelay EE0A, MaskStartSelect EE6D, SubtractFromPointer EF41, ClearPage EF55, ClearGamePage EF59, AddSmallScore EF6E, QueueTwoMessages F4E8, QueueByteFF F546, ApplySpringSlow DDAA, GetTwoBitField E430.
- Bank 5: SetCourseSpeed4 ABED, SetCourseSpeed2 ABF1, SetCourseSpeedHalf ABF9.
- Sine tables E939, E951 and E9A9: no instruction operand points into them. The byte pairs that match their addresses lie inside sound data, sprite data or other words. Redirect round 1 also searched for computed pointers and found none.
- BattleshipFlyAway 6:AEEA (state 4 of type $79): no instruction puts a battleship into this state.
- 5:9D69 in Stage4BossFight cannot be reached: the compare before it already takes every such value.

## Mechanics clear, intention unclear
- 6:AFC9 PopUpGunCycle adds 9 after subtracting 8, so the gun drifts one pixel per cycle. Probably SEC written for CLC.
- 7:C3C3 PlayerActive tests player 1's missile level for both players. Perhaps "MissileLevel" was written for "MissileLevel,x".
- 5:847A ChooseGunAngle: a player 144 to 207 pixels below the gun gets the same angle as a level one (straight out). Probably an overlap of two ranges, not a plan.
- 6:849E LeaperJump: "left, far" and "right, near" share one direction code, so a leaper with player 1 far to the left jumps straight up or down.
- 5:9303 BubbleDrift reverses X, not Y, when it meets something above or below.
- 5:86B5 DiverHatchWait never waits: its branch is taken in the first frame.
- 5:9F51 SetFlyingEyeSprite uses a heading as index into a table ordered by facing code, so most pictures of the loose eye do not match its flight.
- 3:8107 vibrato masks the phase twice, so the unchanged period between the two extremes is never played.
- 7:DCDA SpawnFormationMember subtracts ScrollY from a Y that is already a screen position.
- 6:BEBE clears five regrowth entries although only four exist.

## Closed in round 2 (answers from redirect round 1)
- 5:ADA8 DrawHatchPicture, address high byte $14: never reached, none of the 13 hatches sits low enough. Perhaps #20 was written for #$20.
- 6:AA1B type $51: an invisible spot in stage 5 that drops a power capsule (now `CapsuleSpot...`; `HiddenCapsule...` was already the name of type $1C).
- 6:B354 HunterHatchRelease: start headings 0-3 were seen in play. That the unread column of HunterHeadings was meant instead remains a guess.

## Names that rest on appearance
Enemy and boss names (Tusk, BobbingFlower, WebCore, Nest, HunterHatch, OrbitBoss and so on) are ours. They combine behaviour in the code with still pictures from artificial emulator states; they are not official names; game.asm says so at the top. Sprite names (SPR_...) follow the object that uses the picture. Object types never placed by a spawn list were not separated from used ones.
Sound names follow the event that requests the sound; the sounds were not listened to.
