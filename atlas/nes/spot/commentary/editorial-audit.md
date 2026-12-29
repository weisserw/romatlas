# Final editorial audit

Checkpoint pass-002, ROM unchanged. The audit covers source readability and accuracy, not hardware or game compatibility.

## What was checked, and by which pass
- Round 1 commentary: every region described. Bank 7 read instruction by instruction, banks 0-6 by format and consumer.
- Round 1 and 2 redirect: claims tested against code, a search model and bounded emulator runs. Round 2 redirect compared comments
  with instructions in bank 7, except the search part of computer.asm.
- Round 2 commentary: bank 7 read again, symbols put in place of literals, leads R1-T1 to R1-T5 applied.
- This pass: leads R2-T1 to R2-T8 checked and applied. All thirteen bank 7 files, ram.inc and constants.inc were read once more
  against the code, computer.asm in full, looking for wrong units, directions, counts, distances and absolute words. In banks
  0-6 only comments with such words were looked at, plus the cursor nodes, corner owners, sound headers and stubs.
- Structure: commentary/tools/check_blocks.py agrees with 60 LZSS blocks and 33 clip scripts. A comparison without comments shows
  only renamed symbols and one literal ($1E written as 30) against the round 2 source.

## Found and corrected besides the leads
- FadeOut takes three frames per step and the fade-ins two, not two and one (run).
- The cursor accepts a new direction until nine pixels before the next node, not only at a node (run).
- The waiting Spot's last frame in each second lasts four video frames, not eight (run). Mirrored, it stands one pixel in.
- SearchReplies: the source of an answer is cleared unless the player's last piece stands on cell 40, 41, 47 or 48. The earlier
  text blamed the last move tried (move lists unpacked and checked).
- InitPlayerOptions does not write slots three and four. RestoreSettingsAfterDemo leaves PlayState alone.
- Envelope delays of n give a step every n+1 frames.
- Opening pictures of the stadium are not video frames; each stays at least three.
- Smaller: SpritePalette on the menus, pad 1 in CheckPause and EndGame, LastCell, WaitingSpotsActive, SignCyclesLeft, sounds $20
  and $21, the timer's early exit, the length of the dark pause after the legal text.

Evidence for the runs: analysis/final-editorial/checks.py and checks.json.

## Known limits
- Frame counts per pass come from single emulator runs, not from a console.
- Pictures in tile blocks were not described one by one; clip and tile names follow their users.
- In banks 0-6 the data values themselves were not read again in this pass.
- Data without a reader, code without a caller and guesses about intent are listed in uncertainties.md.
- `commentary.py audit` checks inventory, names, source locations and the rebuild. It cannot judge the text.

After the pass the coordinator wrote the iNES signature (game.asm) as hex bytes and changed ProgrammerMessage (bank2.asm) from a quoted string to an .incbin of the same 40 bytes,
because the archive format cannot store new string literals. The text stays in the comment. The audit was run again.
