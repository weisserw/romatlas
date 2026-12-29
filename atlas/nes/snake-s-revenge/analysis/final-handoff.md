# Final handoff: Snake's Revenge (NES)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Terminal state: whole ROM classified, final editorial audit passed, rebuild byte-identical. This makes no claim of full game or hardware compatibility.

- Final checkpoint: pass-006 (maps/pass-006.json = maps/current.json = analysis/state.json = commentary baseline).
- Source: commentary/source; reading copy commentary/reading-after.asm; edit through commentary/overlay.
- Kinds: Code 60,429; Data 66,306; Text 4,159; Padding 194; CHR image 131,072 bytes.
- Leads: all 30 verified, none ready.

## Rounds
1. Classification, full commentary, redirect: 21 region corrections, no hidden code.
2. Corrections applied, commentary redone. Redirect tested 75 statements in the running game (7 wrong) and gave the rejection review (analysis/redirect/r2/findings.json).
3. Labels and evidence wording; every hand-written program bank comment re-read, 243 corrected.
4. Six labels; 150 comments read again (2 wrong), scene comments re-read (37 more corrected).
5. Labels of scenes and all text digits corrected (they had been read one too high).

Rounds 3 to 5 changed names, comments and evidence text only; ranges and kinds stayed as in pass-002. No further redirect was run after them: the rejection review rests on unchanged premises and no ready lead is left.

## Limits
- All code regions are classified by static evidence; only part of the code was seen running, mostly from RAM-edited starts.
- 18 code fragments have no known caller; 6 bytes are generic data without a reader; 249 bytes are records nothing was found to read.
- 1,743 uniform records were reviewed by format, not singly. Sounds were not listened to.
- Isolated wrong details in comments must be expected, mostly in summaries of long routines.
- Played by pad alone: ten rooms of the first area, and a computed password. Bosses, later areas and the ending were reached with RAM edits.
- Open points: commentary/uncertainties.md. Toolkit findings: analysis/toolkit-issues.md (none blocking).
