# Round 3 commentary handoff

Input: checkpoint pass-002, round 2 commentary, analysis/handoffs/r02-redirect.md. The ROM, state.json and the map were not changed.
Two workers did this pass. The first was cut off after 210 logged corrections; the second finished it.

## Scope actually read
- Bank 7: all 188 code regions, $C000 to $FED9, 11,151 bytes, instruction by instruction. The 27 regions of the round 2 sample were read only for context. The 55 data and text regions were compared with the code that reads them. Exit zones, restart lists, meeting lists, dialogue lists, caption lists, player frames and burst frames were decoded to their exact end (analysis/scratch/b7tile.py).
- Banks 1 to 6: corrected by the first worker over their whole range. Its notes on the exact ranges are lost, so this handoff cannot confirm that every region was reread.
- Random check of banks 1 to 6: 30 code regions picked by script (analysis/scratch/r03-pick.py, seed 20261216) from the 314 of 20 bytes or more that are neither in the round 2 sample nor in the correction log. No error found, so the check was not widened.
- Shared names (g.txt): compared with the routines that use them. The use lists of the busiest bytes (frame_counter, prg_bank, PPU shadows, tmp0 to tmp14) were read only in part.

## Corrections
258 rows in analysis/evidence/r03-comment-fixes.tsv; a row can cover several places.

| Kind | First worker | Second worker | Total |
|---|---|---|---|
| Wrong fact | 102 | 13 | 115 |
| Incomplete | 74 | 19 | 93 |
| Name | 21 | 7 | 28 |
| Wording | 12 | 8 | 20 |
| Format | 1 | 1 | 2 |
| Total | 210 | 48 | 258 |

In bank 7, 24 code regions needed a correction, 23 of them among the 161 outside the sample. That is 14%, above the 10% measured in round 2, but it includes small wording changes; nine of the 24 regions had a wrong fact.

The correction tables of r02-redirect.md are applied in full. Two rows were still open: E09 (the scene clock, now bedroom_clock) and uncertainties.md. Of the three caller lists left open there, CreateDirectHit and SetObjectPosition were searched for JSR and JMP and are right; the second entry of SetObjectPosition now lists its callers. NmiEntry has no direct call, only the vectors.

Findings that change how the game reads:
- The level select needs no patch. It opens if Start is pressed during the picture of the eyes and the button code is then held on both pads. Seen in the helper; skipping during the portrait or the story text does not open it.
- Pressing A during a stun with bullets left ends the stun and blocks the next attack for $E0 frames. Seen in the helper from a patched object record. Probably a mistake in the game.
- first_person_visited (was first_person_entry_pending) blocks a second entry to a first-person scene until the player leaves through another exit.
- The hurt flash changes a colour of the player's sprites, not of the background.
- $0493 and $0494 are the origin of the gunfight shot, moved along with the scroll.

## Verification
- `commentary.py verify`: ok, byte identical, ROM SHA-256 4c9fc081...197d77.
- `commentary.py read`: ok, reading copy refreshed.
- `commentary.py audit`: ok, 1,676 regions, 1,160 units, editorial audit present (analysis/r03-commentary-audit.json).
- maps/current.json equals the frozen baseline.

## Open
- Meanings: see commentary/uncertainties.md. New there: meeting scenes $27, $28, $34 and $35 have an exit zone the player cannot reach, and no exit table entry leads to $27 or $34.
- No new structural lead; analysis/leads.json only got the pass entry.

## Not checked
- The remaining unsampled and uncorrected regions of banks 1 to 6 beyond the 30, code regions under 20 bytes in those banks, and their data comments, were not looked at by the second worker.
- Sounds were not compared by ear. Pictures were checked only for the compass, the title card and the sprites of bank 6.
- Helper runs use patched states where noted and show mechanics, not hardware behaviour. No toolkit emulator run was made.
- The accuracy of this build is unmeasured; a fresh random sample by an independent reader is the next step.

## Tool changes in analysis/tools
- cm_apply.py no longer prints a placeholder label for an entry hidden inside an instruction. cm_finish.py is the round 3 version.
