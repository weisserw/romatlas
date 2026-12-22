# Commentary uncertainties

Addresses are CPU addresses; "pair n" is the 16 KiB bank pair at $8000-$BFFF.

## Three bytes covered by fallback
- Pair 1 $8701 (file 0x4711), pair 2 $9BA1 (file 0x9bb1) and pair 5 $AB93 (file 0x16ba3): one $60 byte each. Each could be an unused RTS or a leftover byte. Nothing found reaches or reads them, so their role is not established. The labels start with UnknownByte.
- Since round 4 the map covers them as generic data by user-authorized fallback, for these three bytes only. This is not proven classification: provenance is Manual and the confidence is 0. Evidence from another build, or from a related game with the same driver, should replace the fallback.

## Unused or unreachable code (no caller found)
- Fixed bank: SetPrgPairUnshadowed, WaitNewFrame, CopyNametableRaw, UploadPanel12x4, FarStopSfx.
- Pair 1: RefreshVolumes, IsMusicPlaying, StartFade, SetMusicVolume, CommandUnusedSkip, StopSfx.
- Pair 2: RemoveIfOffScreen and the explosion branch of the bomb-site entity. Pair 5: DrawPlainEntities.
- FloatingHazard (pair 2) is complete code, but nothing creates that entity type.
- Branches that never run: the test of spawn-state bit 6 (states only take 0-$20 and $80), CullRemoves in DrawPlainEntity, and the way-out branch for area 2, which ends through its third door instead.

## Data without an identified use
- MainGatePaletteCopy (fixed bank $E4DE) equals area 0's palette byte for byte, but has no known reader. Also the six bytes at pair 1 $8B55, the 25-byte table at $CFFC, ShapeHeights (pair 5 $8024), five extra SpawnStatePtrs entries, and the bank tails.
- UnusedThrees, 20 bytes of 3 at pair 5 $8000. They are not part of area 3's metatile attributes, which end at pair 4 $BFF4.
- Twelve 3 by 3 sprite frames that no frame list names: four at pair 5 $9CD5 and eight at $A063. They are six pictures and their mirror images.
- Pair 0 $B504-$BFFF is sparse noise. AreaPalettes entries 4 and 11 name $BF91, which holds a palette only in pair 6.
- Terminal page 4 is present but never shown: every value stored to select a page was listed, and none is 4.

## Meanings that are only tentative
- What each DPCM sample and each numbered song or sound effect sounds like. Nothing was listened to; names come from where they are requested.
- The animated patches of the title picture (named as eyes), the drops on the menu, and other picture-based names. Creature names follow the pictures.
- Variables marked "no known reader" in ram.inc.

## Behavior that looks like a programming slip (kept as is)
- RunVibrato writes the high period byte to the wrong register. MoveRaft discards one collision result. A panel upload increments the wrong pointer. EmptyRaft tests one state twice. DrawPlayerCard reads only the first record's attributes.

- Draw2x4 swaps only half of the column positions when mirrored. The title scroll has a branch that never runs. The extra life is given only when a carry out of the tens crosses 1,000 points. These were read in the code, not tested.
- Walking up into way-out terrain sets the exit request before the floor check can replace it. No harm was found.

## Open question
- Terrain $50 looks like doorways, judging from the maps. The name lowOpening describes the behavior only.

## Depth of review
- Compressed maps, metatiles, screens, music patterns, spawn lists, paths, samples and CHR tiles are explained by format and use. Their contents were not annotated item by item.
