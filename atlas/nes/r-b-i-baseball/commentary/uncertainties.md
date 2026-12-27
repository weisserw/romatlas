# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 limits

- The [field signal pass](source/game.asm#L15533) uses six positions, timed poses, per-base calls and separate layouts. Officials are a plausible interpretation. Individual depicted roles and all animation frames have not been matched visually. Event six has no explicit sixth duration. The selector reads the adjacent LDY opcode ($A0) and the text renderer skips this event. That incidental data read does not alter the code boundary.
- [Mixer requests](source/game.asm#L4952) and [voice ownership](source/game.asm#L5083) share $0735. The count of 38 directory words is distinct from the normal scan limit of 37 and the shorter pause scan. Names identify trigger sites. The audible content of each stream, use of the last stream and the reason for the overlap remain uncertain.
- [Plate](source/game.asm#L9756) and [field](source/game.asm#L11564) interpretations follow static callers and data flow in addition to the recorded scenarios. The third pitch call intersects the body rectangle before awarding first. The secondary action before release with occupied bases appears to be a pickoff. The exact real-world units of power, speed and trajectory ratings are unresolved. The foul decision compares scaled coordinates in [ClassifyFoul](source/game.asm#L12261).
- The [hook bodies](source/game.asm#L17203) are bypassed at their public entries. No independent user-accessible debug mode has been established. The duplicate decimal helper, runner-reset wrapper and control-shadow utility likewise have static contracts without demonstrated natural entry.
- CHR groups are physical slices. Pattern and sprite names identify consumers, without asserting every internal artwork boundary. Uniform PRG intervals have no inferred linker intent. [Structural evidence](../analysis/investigation.md) remains authoritative for physical classifications.

### Redirect cross-check

[Static review](../analysis/redirect/r1-crosscheck/findings.md) identified the first fair landing as the source of field event six. It updates signal slots four and five without displaying text. The corresponding poses are established mechanically, while the depicted characters remain tentative. The [noise loop](source/game.asm#L5406) at the end of the directory parses completely. Ordinary mixing stops before its request, and the decoded streams contain no linked-request command. The fourth [result flag write](source/game.asm#L19683) changes VoiceOwner[0]. No playback inference follows from the loop's presence.
