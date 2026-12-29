# Commentary progress

Final editorial pass, input checkpoint pass-002. Status: finished, audit passed (audit.json). Remaining ranges: none.

- Leads R2-T1 to R2-T8 were checked against code and evidence and applied. Outcomes are in analysis/leads.json.
- All bank 7 files were read again against the code for wrong units, directions, counts and distances. What was checked, what
  was found and the known limits: editorial-audit.md.
- Renamed: CursorHoldPasses, SignHoldPasses, StadiumPicturesLeft, STADIUM_PICTURES and a few local labels.
- review.json: 596 of 596 regions and 291 units reviewed; summaries and line numbers refreshed; editorial_audit is reviewed.
- Verification: byte identical. reading-after.asm was refreshed by the audit. No source edits were made after it.
- Structural corrections needed: none. Open points: uncertainties.md.

Good examples of the corrections: animation.asm @PlaceSprites and @PlaceMirrored, computer.asm @PlaceReply and the comment above
it, timer_bonus.asm BonusReels, cursor.asm GlideCursor, video.asm FadeOut and ClearPatternTable1.

# Round 2 commentary

Round 2, input checkpoint pass-002. Status: finished for the current source. Remaining ranges: none.

- Round 1 commentary is preserved in analysis/round-1/commentary. The baseline (before/, baseline.json, phase1-state.json)
  was prepared again from pass-002. Source, names and notes were carried over; only regions 183 and 184 had changed.
- Scope: whole ROM, file offsets 0-131088. All bank 7 files were read again in full. In banks 0-6 the headers and changed
  parts were read; the data had been reviewed in round 1.
- Leads R1-T1 to R1-T5 were checked against the code and applied. Outcomes are in analysis/leads.json.
- Verification: commentary.py verify, byte identical (verification.json). reading-after.asm was refreshed afterwards.
  tools/check_blocks.py: 60 LZSS blocks and 33 clip scripts agree with the comments.
- review.json: 596 of 596 regions and 291 units reviewed. editorial_audit was pending then.
- Structural corrections needed: none. Open points: uncertainties.md.

## Changed in round 2
- Renamed: UnreadRandomCount to RandomCallCount.
- Fifty new constants in constants.inc: board size, player count, search steps, PPU bits, VRAM record layout, cursor nodes,
  clip move frames, sound channels, timer, reels, stadium sign.
- Wrong symbols found while doing this and corrected (same bytes): AdvanceTurn loaded X = 0 and Y = 3 written as the address of
  AttributeList; VictoryScreen wrote $FFFF behind the picture, not into TimerFaces; a literal $A8 was the high byte of
  ControllerPanelTiles.
- Comments corrected: reel columns in DrawReels (11 and 20, not 15 and 24); the pause in CheckCursorArrival, which restarts
  while the cursor rests; the colour bits kept by StepSignLamp; the $3F note of sound $14.
- Notes added in the save and restore lists of SearchReplies, the unrolled tile copy, PlayNote, SoundCommandInstrument,
  ReadTileBlockHeader, PlaceStartingPieces and AnimateMove.

Literals left on purpose: palette values, tile numbers, screen positions, durations and thresholds used once, with a
comment nearby in most cases.

Working rule: source/ is authoritative. Do not run tools/build_source.py; it overwrites the files. tools/fill_review.py only
reads source/ and can be run again after edits to refresh summaries and line numbers.

Good places to start reading: menus.asm Reset and TitleMenu, turns.asm HumanTurn, rules.asm GameLoop and AnimateMove,
computer.asm SearchBestMove, video.asm NMI and RunVramJob, animation.asm StepAnimationFrame and DecompressStep,
sound.asm RunChannelStream, ending.asm UploadVramBlock and StepSign, timer_bonus.asm BonusReels.
