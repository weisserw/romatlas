# Final editorial handoff

- Input: pass-002. ROM, maps/, analysis/state.json, commentary/before and the toolkit are unchanged.
- Result: `commentary.py audit` passed: 596 regions, 291 units, byte identical, reading copy refreshed. Rerun it after any
  further source edit.
- Leads: R2-T1 to R2-T8 all confirmed and applied. No open leads. R1-T5 was refined (see below).

## Further defects corrected
| Place | Correction |
|---|---|
| FadeOut, FadeInPalette | three and two frames per step, not two and one |
| ReadTurnPad | a new direction counts until nine pixels before the next node |
| ChoosePiece, AnimateWaitingSpots | the last waiting frame of a second is four video frames; the mirrored Spot is one pixel further in |
| SearchReplies | the source is kept only if the player's last piece is on cell 40, 41, 47 or 48; otherwise it is cleared |
| InitPlayerOptions | slots three and four are off because RAM was cleared, not because it writes them |
| Sound envelopes | a delay of n gives a step every n+1 frames |
| VictoryScreen | 37 pictures of at least three video frames each |

The rest, and what was checked by which pass: commentary/editorial-audit.md. Runs: analysis/final-editorial/.

## Limits
- Frames per loop pass come from single emulator runs, not from a console.
- In banks 0-6 only comments with timing, distance or absolute words and selected tables were read again.
- Names resting on limited evidence and data without a reader: commentary/uncertainties.md.

Next: the coordinator's archive options. Toolkit issues: none new; TK-001 stands.
