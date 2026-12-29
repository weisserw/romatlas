# Commentary uncertainties

Unresolved. The ROM holds no further evidence known to settle these.

- Object names (OBJ_ and Update* labels) describe the sprites, rendered from CHR ROM. The original names are unknown. "Barrier", "imp", "orbs" and "launcher" are descriptive choices.
- TestPlayerProximity, StepTowardPlayer and DrawPositionDigits have no known caller. This is a static finding. The two proximity limits ($0E/$0F) are never written.
- UnusedShotStates ($9FC3, two bytes): 8 and 12 fit the SHOT_STEPS_MASK format, so they may be faster shot settings. No operand or pointer was found that reaches them.
- PlayerUnused ($0616 + record) is only cleared. ScrollHigh ($52) is written but not read.
- UnusedSound (offset $91) and UnusedShotSprite have no known selector.
- Stopwatch, boot and sword give 3,000 points. No other effect was found in code.
- DevelopmentLeftovers looks like symbol and source fragments from another project. Five symbol names are 59 bytes apart, and source lines are linked by $FE, previous length, own length. The other fields were not decoded, and the project is unknown.
- InitApu writes zero to $2010, a mirror of PPUCTRL. That $4010 was intended is a guess.

Bugs confirmed in the emulator and described in the source. The first five were tested in analysis/redirect/r1-behaviour/, the last two in analysis/redirect/final-checks/.

- RunObjects does not halve its limit-table index. At 8-15 cleared stages the shot limit falls to 2-3 and tanks are effectively unlimited. At 16 the normal limits return.
- CheckRivalPath returns X = 0 when the path is clear, so UpdateRivalDriving tests the first object's state. While that object is another avoiding rival, this rival stops and ignores the player.
- The two escape-jet metasprites have no end marker and draw on into the first enemy-shot sprite, giving seven and four sprites.
- SpawnEnemyShot, SpawnSplitShot and SpawnRadialShots can leave a state byte in an unused record. A rival created there waits at the left edge for about 256 frames.
- CheckWarmReset starts clearing player records at index 5, so the last scores survive.
- SpawnObjects stores the type before it checks the rival and tank limits. A skipped fifth rival explodes at the top left, adds 300 points and lowers RivalCount. A skipped tank stays in its record at the top edge until the record is reused.
- UpdateRaptor's attack test holds for two frames, so one leap can fire two shots. Whether this was intended is unknown.
