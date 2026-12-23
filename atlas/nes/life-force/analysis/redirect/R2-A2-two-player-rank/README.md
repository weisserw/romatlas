# R2-A2: does player 2's missile count towards firepower? (7:C3C3)

**Method.** rank.py, auxiliary emulator, artificial state: two-player game, stage 1, 400 frames, both players active, no options or strong weapons. From one snapshot, all nine combinations of $86 and $87 (missile levels 0-2) ran for 12 frames each, reading FirepowerRank ($32) after every frame. Needs scratch/emu.so. Output: rank.txt.

**Result.** The rank is 1 whenever player 1 has a missile and 0 otherwise. Player 2's missile never counts. The rank is the same for one or two missiles.

**From the code.** RankBonus is set to 1, not added to, so testing each player's own level would still give at most 1. The one case the code gets different is player 2 having missiles while player 1 has none: the rank is then one lower. The rank feeds the hit points and fire intervals of gunners and hatches, and whether aimed balls shoot (5:A559, limit 4). Those effects were read in the code, not measured. Whether `lda MissileLevel` was meant to be `lda MissileLevel,x` is not known.
