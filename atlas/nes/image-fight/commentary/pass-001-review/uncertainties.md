# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round one

The four inferred entries from the structural pass merit independent review. In source/game.asm, compare the duplicate entry at RepeatExitStep (line 742, bank 0, file $190D) with the adjacent jump and the following ship-loss branch. Check the X/Y setup at PlaceAlternateShip (14789, bank 13, $1B421), the zero list cursor at BeginSpriteSlice (19257, bank 14, $1D29A), and the independent shift helper MultiplyBySixteen (24495, bank 15, $1F4C1). Compare stack balance, register use and alternative data boundaries. None establishes an observed caller.

Bank eleven's ObjectLists and the GameParameters block in bank fifteen mix independently indexed structures. ResolveSpriteList shows the two levels of sprite pointers and ReadMotionFrame the separate frame lanes. Neither establishes an exclusive type for every trailing byte. Existing interval and reference inspection in analysis/class1.py and analysis/investigation.md supports keeping the broader data boundaries pending any conflicting consumer. The same limitation applies to graphics dictionary tails and the track data spanning banks eight and nine. Zero tails are not claimed as safe free space.

Boss and weapon names describe motion or the order of the encounter. They do not identify official names. RAM aliases reflect common uses. A field used for a standard object's speed can instead hold a boss timer. Scene RAM changes meaning between results, finale and boss code. No inference of normal reachability from the artificial starts.
