# Redirect attempt round-1-redirect-01

Input: checkpoint pass-002 (map sha256 27ea7710...91de), 131085 / 131088 bytes classified. Status: complete, terminal for classification. No classification is proposed.

## Question, method and stop condition
1. Can bank 7 $C24C-$C24E (file 115292-115294, `4C 00 58`) be supported as code or data? Earlier work left it unknown because decoding alone does not prove code. New here: a whole-ROM consumer check, a bounded read/fetch watch with a positive control, base rates, and a comparison with the other unreferenced objects. Stop when no test separates the two roles.
2. Are the R1-L2 corrections valid, and what are their exact edits?
3. Are the classified regions without a known consumer sound in role and boundary?
4. Is any milestone in analysis/scenarios.json unvisited?

Reproduce from the workspace: `audit.py` (output audit-output.txt), `watch.py` (watch-output.txt), `tiebreak.py` (tiebreak-output.txt). The two runtime scripts take several minutes each.

## Exact unknown complement
| File | CPU | Bytes | Neighbours | Disposition |
|---|---|---|---|---|
| 115292-115294 | bank 7 $C24C-$C24E, fixed window | 4C 00 58 | `JMP $F0F5` at $C249 (end of NewGame), NameEntryInit at $C24F | R1-L1, unresolved; review below |

## R1-L1: what was found
- References: no JMP, JSR or branch in the 6155 decoded instructions targets the range, and its three addresses occur nowhere in the ROM as little-endian words.
- Readers: the only absolute or indexed reads based in $C000-$C24E are the two of the "RARE" signature (X = 0-3). No pointer set from immediates starts in $C000-$C24E. The stack is used only for register saves, tile copies and resets, not for RTS dispatch.
- Runtime: 803 watched frames in boot/name entry, Secret Square, car win and continue gave 51.4 million reads and no read or fetch in the range. The control on $C20A-$C20D recorded its 5 reads. The watch covers only frames around button presses, so this is a lower bound.
- $5800: these are the only `4C`/`20` + `00 58` bytes in the ROM. None of the 698 direct JMP/JSR targets lies below $8000, and no instruction has an operand in $4018-$7FFF. $5800 is unmapped on this board.
- Misaligned decodes: starts at $C248 and $C24A run into $C24C, but nothing enters there either.

## Rejection review
**Candidate A: code (one leftover `JMP $5800`).**
- For: it is one complete instruction, ends exactly where the next routine starts, and has no reader. All six other unreferenced objects in bank 7 are code. In mapped non-code, 122 of 113291 three-byte windows start with $4C and 2868 (2.5%) are any complete terminating decode, so chance agreement is uncommon. These windows overlap and were measured after seeing the bytes, so they are a guide, not a probability for this case.
- Against: the exact fit does not separate code from data. The "RARE" signature at $C20A, 66 bytes earlier, is data in the same position: after a JMP and directly before a routine. The operand, the only part that could tie the bytes to this program, points to nothing on this board and matches no other address use in the ROM.
- What this rules out: use by the traced game. It does not rule out an authored instruction left from development.

**Candidate B: generic data.** The bytes are not repeated, uniform or visibly non-instruction, no format or reader is known, and they have a complete code reading. The policy's basis for generic data is missing.

**Strongest competing interpretations.** For A: a three-byte constant, or an opcode-like byte plus a word, whose reader was removed. For B: the leftover jump.

**Same criterion as for other unreferenced regions.** Each of the eight uncalled code regions was accepted on a contract that ties it to known parts of the ROM: it calls or falls into decoded routines, or writes known registers and variables, and fills its gap. The unselected music and portrait match formats their drivers read, with lengths that fit their neighbours. `4C 00 58` has the fit but no such tie. Accepting it would lower the bar for this one range.

**Requirements checked.** A caller, an observed fetch and a working target were not required. The gap is that decoding plus fit is all the positive evidence there is, and evidence-policy.md says legal decoding alone does not prove code.

**Conclusion.** Unresolved. Code is the more likely reading, but this is a judgement, not a supported classification. This is the closest call in the pass, and a reviewer could weigh the base rates differently. A discriminating fact would have to come from outside this ROM: another build of the game, or another program from the same code base with this startup section and a used $5800 entry. None is available here, and downloading ROMs is not allowed.

## R1-L2: valid, 18 regions
Exact edits: r1-l2-corrections.json (region id, offset, old and new label, old and new evidence text, reason, file to edit). 17 labels and 4 evidence texts change; 1 region changes evidence text only. Offsets, lengths, kinds, provenance and confidence do not change. Old texts match maps/current.json and the new labels are unique.
- All 7 regions of the original lead are confirmed. The script operations were checked against $DA7A and by walking the script to its $80 byte at $DA79. The lock and key sprites were rendered.
- 11 further labels of the same kind were added from the commentary: the blank map beside the blank sprite, six routine names and the four channels of song 0 (first used by the title).
- Commentary already uses the right meanings. analysis/investigation.md has a correction appended for $8D/$8E.

## Classified regions without a known consumer
No role or boundary error was found.
- Code: $B0C8, $B0DA (bank 5), $E5E9, $E60A, $E62C, $E84F, $EA6B, $F7B6 (bank 7). Each decodes without gaps, calls only decoded routines, and ends in RTS, a JMP to one, or a fall into one.
- $BB66-$BB84 lasts 244 steps, the same as the three audible channels of song 5. All four channels of song 6 last 252 steps. Songs 6 and 13 are selected by no decoded request ($BC writes in bank 7 and the table $F3E8) but have song-table entries, so their data role and extents do not depend on a request.
- Portrait $9B67-$9B96: both encoded sizes meet the next referenced object.
- The eight fills are uniform $FF and start right after a terminator or the end of a bounded table.

## Scenario review
All listed milestones are visited, but the tie-break entry was overstated. Its hook resets the game number to 3, so the recorded run reached the tie-break opening screen and then played game 3 again; its coverage has no fetch of TieBreakResolve ($CDF9).

tiebreak.py plays the tie-break itself, with patched RAM. A right answer keeps player 2 as winner and a wrong one gives the win to player 1. Both fetch $CDF9-$CE01, add $200 (1000 to 1200) and go on to the car round. scenarios.json is corrected and both outcomes are now recorded.
