# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* Bank 18 has a likely exit list index in the unknown interval starting at file 151141. Compare FindExit (game.asm line 2973), BoundExitList (9869) and LocateExitRange (15039). Test both split planes at $8F82 and $90CB including the extra pointer after the last selector. Check monotonicity, divisibility by five, destinations and special transition classes across all entries. The sampled doors alone cannot show the domain.
* ExpandTileset (10322) uses the 327-byte gap at file 149032. Its selector addresses bank, high and low planes at $89ED, $8A1E and $8A4F, just before the secondary index. Test all 49 candidates against LoadTilesetBank (15831) and Unpack (11796), including output lengths for the tile, attribute and property consumers. The other packed spans have no assigned selector yet.
* InstallRoomGraphics (3549) aligns palette and pattern references with file 16 and 46120. Individual palette choices and tiles in CHR remain open. Secondary labels cover to the next index or group end, including unparsed intervening payload. LoadSecondary (14482) shows two lengths and ScanSecondaryRow uses endpoints. The remainder needs its own consumer.
* DecodeScript (12640) has regular and timed dispatch groups. Check the opcode limits against entry pointer pairs and operand lengths before treating targets as reachable handlers. ScriptNative (12981) passes a saved accumulator. Try observing writes to the transition request in RunRoom (14390) to isolate event prerequisites for later scenes.
* Names describe observed operations. File backup direction, the particular meaning of zone flags and effects, and the identities of many object states remain provisional. RAM scratch aliases describe local lifetimes. Table symbols express CPU views for operands only. Unverified continuations, including apparent inline operands, remain outside structural classification.
