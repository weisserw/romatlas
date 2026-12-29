# Round 1 commentary handoff

Status: complete for this phase. Names and comments cover all classified source; no region is pending in review.json.
`editorial_audit` stays pending for final cleanup. `commentary.py verify`: byte identical, ok. Reading copy refreshed
(commentary/reading-after.asm). Classification unchanged.

## What was read and what a script filled in
- Code: all 3,487 regions were read. 2,506 named routines: 1,259 with a hand-written note, 1,247 short ones without. The summaries of the
  short ones are written by trace.py from their constants and branches (number, condition, shared routine).
- Solid boxes (607 lists): drawn over the room pictures and compared page by page; format checked by script. The three bonus page lists
  were read as numbers.
- Music (628 regions): decoded to note listings and read, all 14 songs; not played back. Each song has a description at its first
  order list, each phrase its range, length and number of plays. The four channels of every song have equal length.
- Names of numbered data (frames, zone lists, placed objects, screens, text) come from a format walker, which takes the owner
  from the hand-named pointer tables. Comments of small tables without a hand note name the reading routine by script.
- CHR: overview sheet only.
- Behaviour described here comes from static reading. Nothing new was run in the emulator in this phase.

## Findings
- Bonus games ($04D4): 0 find the bats, 1 cards, 2 slot machine, 3 Moe's, 4 pies, 5 trivia, 6 igloos. The pie game is reached only
  in the good ending with nine special items and has no end; Select leaves it. A hidden bonus menu opens with WorldIndex bit 6.
- Soundstage 3 opens when the high nibble of WorldUnlocks ($04D8) is 9.
- Hidden dedication in the legal notice (Select plus a button sequence); hidden signs in the Soundstage after ten idle pushes.
- Controller 2 moves object slot 1 in the North Pole stages, probably a leftover placement aid.
- Bit 6 of the player's facing means left, for objects right. The first draft of this phase had it reversed for the player; 238
  records were corrected, so notes copied from earlier builds are wrong on this point.
- Junk stage, row 4: the box list of page 4 lacks its end byte and takes over the wall of page 5. Other box oddities are in
  commentary/uncertainties.md.
- Song 12 has no caller. The opening notes of the show's theme occur in songs 5, 8, 9, 10, 13 and 14.
- Phase-1 labels that the code disproves are listed in commentary/uncertainties.md. The map keeps its labels.

## Suspected misclassification
None structural. Some table lengths include neighbouring data: 17:A7AF, 14:9137, 14:8517-851B, 03:B663, 02:89B0. The table at 00:9FFD
continues at 01:A000 and a zone list runs across 02:9FFF/03:A000. All of these, and the seven unknown $60 bytes, are described in the
source. JunkSolidsRow4Page5 (07:A332) is also read as the tail of JunkSolidsRow4Page4.

## Leads for redirect
1. Set WorldIndex bit 6 (07:AF12 path) and check the hidden bonus menu.
2. Press the controller 2 pad in a North Pole stage and watch object slot 1.
3. Trace the legal notice sequence and the Soundstage signs.
4. Look for users of rooms 16, 17 and 20, and of the tables listed without a reader.
5. Junk stage: walk to the bow (page 4, right edge) and check the wall there and the missing floor on page 5.
6. Boss defeat, natural stage exit, final ending pages and Bartman flight are still unobserved.

## Resume
Edit analysis/tools/commentary/notes/, run `python3 build.py --review` there, then `commentary.py verify` and `read`. Do not edit
game.asm by hand; the next build overwrites it.
