# Editorial audit

Current checkpoint: pass-004.

| Basis | Bytes |
|---|---|
| Classified on evidence | 163853 |
| Data by authorized fallback, not proven | 3 |
| Unknown | 0 |

This audit covers readability only. It proves nothing about the three fallback bytes 5:A931, 6:A931 and 7:F0BD.

## Round 3, on pass-004
The map changed only at these three bytes, from Unknown to Data. The review of the final pass on pass-003 therefore stays valid for everything else, and nothing else was read again.
- Rewritten: the comments at the three bytes, their end-of-line notes and their review entries. They say that the byte is data by fallback, that its meaning is unknown and that it may be leftover code.
- Read for this: the three places with the code around them, and the caller of WipeTextLine.
- Searched for stale statements: all source files, for "unknown", "undecided", "unclassified" and checkpoint names. Only the three comments were affected.
- Compared with the previous source and review: no other instruction, label, comment, summary or unit changed. Only line numbers moved.

The sections below describe the final pass on pass-003. "This pass" means that one.

## What was reviewed
| Part | How |
|---|---|
| Code of banks 0-4, 6 and 7, with its labels, comments and operands | Read in full in this pass, against the instructions |
| ram.inc and constants.inc | Read in full |
| Menu and credit texts, bank 6 | Read |
| Sprite lists, screens, collision maps, small tables | Label, comment and first rows. The bytes rest on round 1 |
| Zone lists | Label and comment. The bytes rest on round 2 |
| Sound streams | Labels, comments and first lines, except part of the bank 6 music, where only the comments were read. The bytes rest on round 1, the note counts were computed in round 2 |
| CHR | Not viewed again, apart from the four score meter tiles |
| Bank 5 | Not read. It is byte for byte bank 6 |

The reading came before the edits. The edited lines were then reviewed as a diff, not by a second full reading.

## Defects found and fixed
- Constants: the names for the full and empty meter tiles were swapped (four constants, eight uses). Two labels in the meter code were swapped with them.
- Leads L11 and L12: the push and limit comments at all five bumper copies, and the comment on the $F0 cells.
- 18 other comments were wrong. Examples:
  - Screen changes take twelve steps, not eleven (four places).
  - 3:8C31 throws the ball down and to the right, not up.
  - 4:9700 said that vertical frame pieces are sent as columns. They are sent as ten short rows.
  - 7:C44B said that balls on different levels do not collide. The test never separates them. Two labels there were renamed.
  - 6:A009 spoke of example scores. The title shows the scores of the last game.
- Nine comments lacked a useful fact and got it, for example 3:862F: the drop targets replace a permanent saver post with a timed one.
- Plain immediates went from 1336 to 1283 (bank 5 counted too). New names cover flash and reset times, saver hits, the reel positions, the player argument of SubtractPoints and the largest rebound speed.

## Known limits
- The remaining plain immediates are coordinates, speeds, thresholds, timers, masks, indices and zeros. Names would add little.
- Sound names come from structure. Nobody listened to them.
- "Unused" and "no caller found" mean that the classified code shows none.
- The new findings at 7:C44B, 7:E97B and 7:E52B follow from the code and were not tested at run time.
- Open questions are in uncertainties.md.

## Decision
This still holds after round 3. The source meets the standard in prompt.md. Every global label has a comment, no symbol name contains an address, and every known contradiction between comment and code is fixed. The `audit` command checks inventory and rebuild, not the quality of the prose.

## Addendum: text as byte values
After the final pass the coordinator found that the archive recipe rejects string literals that are not in the generated baseline. The menu and credit texts in banks 5 and 6, the warm-boot signature in bank 7 and the header tag are therefore written as byte values (tools/build_source.py). Labels and comments still say what each message is, and the comment at TextWelcome gives the encoding. A trial reconstruction in a temporary directory matched the source tree exactly. The audit was run again afterwards.
