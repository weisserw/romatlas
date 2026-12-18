# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The five-byte ClubTablePrefix at physical [1939,1944) follows an RTS and precedes the paired glyphs. Searches for direct consumers and the indexed club reads only support the boundary. VectorPadding at [16390,16394) follows the last six-glyph line and has no established reader. No new code or structure is proposed.

CheckObstacleExit reads Height indexed by player. The second player's test consequently uses HeightFraction. CheckSecondBest loads SecondTotalHigh but branches on carry preserved from prior comparisons. The listing documents the actual branches. Whether either difference was deliberate is unknown. The [controlled redirect trials](../analysis/redirect/r1-nrom-01/results.md) confirmed both effects. Swapping the whole and fractional bytes reversed the obstacle outcome. Changing the first score comparison could prevent a lower second score from updating the best score, even with the second high byte unchanged. These are semantic observations with no map conflict.

Terrain names follow the message selected by the landing path. The exact visible motif of each pattern or accessory tile was not independently identified. Object lists, mask use and the display consumers establish the stored formats.
