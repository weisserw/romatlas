# Round 2 commentary handoff

## Result
The commentary now stands on pass-003. All 923 regions are reviewed and the source is byte-identical. Of the 14 proposed corrections, 13 were checked and applied; the last one is history and was left alone. The final editorial audit was not run.

## Checkpoint
- Map: maps/pass-003.json = maps/current.json = analysis/state.json, sha256 63ef7c860d64e64c32ecf7e8d1786295d8072e3659328a34aea84a52114dc785 (unchanged)
- commentary/source/game.asm: sha256 318347fd23c19d0836f74affaa0f83265c33c238b1056b806e9e28b1b1d6f318
- commentary/reading-after.asm: sha256 35c0f972ba93c18686fe341fbb8fcc8d9eecaa0564526d38e57a98d665ee9838
- input/game.nes: sha256 6d9958dc0d3b72baa852d6fcd74fcba94e6e8b1ebdd00ef9c0437fa9da0a3ab3 (unchanged)
- Previous version, complete: analysis/round-1/commentary/ (source 03deb48d...b7aa), with the tools of that time in analysis/round-1/annotate.py and review.py

## Scope
- Fresh baseline from pass-003 with `commentary.py prepare`. The notes were carried over by physical address.
- The map changed 81 records and added one (Block_Smash, 71647..71712). These 82 were reviewed again: the two bank ends that are now Padding, the six CHR banks and two metasprite regions with new evidence, and 72 code regions. The other 841 records are identical and keep their review.
- The code of banks 0-8, 10, 12, 14 and 15 was read again from start to end with its comments, including all runs of 20-44 instructions. Pure data (songs, screens, dialogue, tiles) was not read again beyond the regions named here.

## Verification
- `commentary.py verify`: byte_identical true for the source hash above.
- review.json: 923 regions and 564 units, none pending. Ids, offsets, lengths and kinds match the scaffold, and every source line is a label or a region header. This was checked with a separate script, not with the audit command.
- Naming check, called on its own: nothing reported. `annotate.py gaps`: no unnamed target or RAM operand, no named routine without a comment.
- Nothing was run in the game in this phase. Runtime statements rest on the round 1 redirect logs.

## The 14 corrections
| # | Subject | Outcome |
|---|---|---|
| 1 | Bank of the call at 15:$E743 | Applied. The map record cites a trace with bank 8 |
| 2 | PaletteTask_Forest | Applied: three colours of the waterfall |
| 3 | End of the staff roll | Applied. The palette does hold the sky colour $21 in entries 22 and 23 before the change |
| 4 | Sprites_StaffRollNemo | Applied. The list holds 10 + 14 sprites |
| 5 | Status bar text in Dialogue | Moved to NpcMessage_Run |
| 6 | Manta ray draw | Moved to @chooseVector |
| 7 | 4 bytes after animal frame $4B | Applied, worded as "look like the last tile pairs" |
| 8 | Unused shapes | Applied in part. The nine shapes were already labelled in game.asm, so only "used by no frame" was added, and a note on the five pointers to the end of the lists |
| 9 | Flame pointing right | Applied. No stage list contains the type |
| 10 | PlatformSpare_Spawn | Applied. The record holds the vertical type |
| 11 | Two bank ends | Now Padding through the new map |
| 12 | PaletteTask_NightmareSlow | Applied. The task table starts it for stage 8 only |
| 13 | uncertainties.md | Rewritten. Confirmed, untested, natural and edited-RAM results are kept apart |
| 14 | r1-commentary.md | Left as is: it is history |

## Readability changes
- Fourteen notes stood above the wrong code, mostly because a second paragraph had been attached to a later address. They were moved. Examples: the title cursor, the sound fade and effect options, the attack slots in Collision_Run, the status bar split.
- Five notes were wrong, unclear or repeated and were reworded or dropped (King's orb limit, flame directions, spiked ceiling, dismount check, tree monster).
- About 110 more numbers are symbols: mole, crab and fish animations, facing directions, object slots, MMC3 registers and banks in the interrupt handlers, and the variants of flames, platforms, melee hits and shots.
- `objState+14` and similar operands now read `objState+SLOT_FIRST_ATTACK`.
- ANIM_MOLE_STAND now names script $28, the player's mole. The wild mole's script $2B is ANIM_MOLE_WILD.
- tools/annotate.py follows a loaded number through register transfers and branches. It gives a symbol only when all typed uses agree.

## Remaining gaps
- No unread code range. `comment_gaps.py 45`: 11 runs, 572 instructions, the same runs as in round 1. `comment_gaps.py 20`: 309 runs; they are spawn copies, mirror code, tile probes and 16-bit sums under a comment that states the purpose.
- About 3000 immediates stay numeric: speeds, offsets, timers, tiles, colours, masks and zeros.
- Unsettled: purpose of the four unused sounds, origin of the kana tiles, names of characters B-F. Music is not transcribed and stage layouts are not described. See commentary/uncertainties.md.

## Redirect questions
None that would change the map or a comment. Four statements are still read from the code only; they are listed in uncertainties.md and have no visible effect to test.

## Next
The final editorial audit.
