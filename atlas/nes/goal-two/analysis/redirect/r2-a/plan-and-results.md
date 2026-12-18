# Redirect r2-a: plan, experiments and results

Input: checkpoint pass-003, round 2 commentary. Unknown complement: empty, so no residual ledger is needed.

Plan (written before the runs)
- Q1, cards (09:B1C1). Prior method: code reading. New: trace writes to $0618-$0630 during an exchange made with buttons, then repeat with cards set. Stop after one exchange per bench row.
- Q2, offside fade (00:849D). New: log phase, timer, flag frame and palette on every frame of the scene, with a foul as control.
- Q3, reset in the knockout rounds. New: enter the reset routine by PC (E6 method) from the knockout snapshots, with a group-stage control.
- Captures of the headings and the result screen; a list of every writer of the CHR bank variables.
- Runs use the snapshots of evidence-r1 and r1-a. The server runs without a store.

## Results

"Buttons" means input only, from a saved menu state. "Patched" means RAM or PC was edited first; it shows how the code behaves, not that play reaches it.
Scripts are in tools/, outputs in logs/, pictures in screens/.

| Id | Question | Method | Result |
|---|---|---|---|
| E20 A | Which card entries does an exchange touch? | Buttons, 1P VS 2P, writes to $0618-$0633 traced | Team 1, bench rows 11-14: entries 10-13. Team 2: entries 21-24 ($062D-$0630). All values were 0 |
| E20 B | What follows in a match? | Patched cards, foul and scene; lineup screen by buttons | See "Cards" |
| E21 | Offside scene timing | Patched foul bytes; the game enters the scene itself. Control: a foul without a card | The fade phase starts on the frame in which the last picture appears. The foul scene waits 150 frames |
| E22 | Reset in the knockout rounds | Reset routine entered through PC, options patched to see if they survive | Cold. See "Reset" |
| E23 | Headings, loss screen, CHR viewer | Headings by buttons; loss screen and viewer by the state bytes | See below |
| E24 | Waving figures | Enlarged capture of the four frames | Three thrown objects |
| E25 | Offside picture | Enlarged capture of the six frames | Four separate people, not one linesman |
| chr-writers | CHR pages without a user | Static list of every writer of $64-$73 | Only the CHR viewer can select them |

### Cards (09:B1C1)

The slip is real and can change a match. In E20 B a side A player was sent off while the opponents had one player sent off and one booked.
Three exchanges with the bench then gave:
- the booked player's card went to his own goalkeeper;
- an opponent's yellow card went to a player of side A;
- an opponent's red card went to a player of side A. Back in the match that player was hidden like a sent-off player, and the sent-off opponent was on the
  pitch again (card 0, off-screen flag 0), still with shirt code $FE.

Before a match the slip has no effect: all cards are 0, and the coin toss clears entries 0-21. Entries 22-24 are never cleared there and nothing else uses them, so
for team 2 a card can be parked in them and come back in a later exchange (static).

### Offside scene (00:849D)

Pictures change every 32 frames. The sixth, the only one with the flag up, appears at frame 157 of the scene; the first darker palette follows 7 frames later, black 23 frames
after the flag, and the match returns at frame 196. The 7 frames are the wait for the next multiple of 8 in FadePaletteStep.

### Reset

| Moment | Signature at $0600 | Reset |
|---|---|---|
| Third group match done (control) | intact | warm, options kept |
| First knockout bracket | $0601 and $0602 are 0 | cold |
| Bracket before the final | $0601 = 3, $0602 = 0 | cold; a second reset is warm |
| Password entry screen (SUPER CUP, CONTINUE) | $0602 = 0, seen with buttons only | cold |
| Title, after giving up a lost cup match | $0601 = 3, $0602 = 1 | cold |

So the cold start is not limited to the knockout rounds. Opening the password entry screen is enough, and the signature stays damaged after the cup until the next reset.
A cold start loses the options and DebugFlags.

### CHR pages $28-$2B, $3C-$3F and $7E

Values come from bank tables, immediates, or the action and dive frame numbers; none of them gives these pages. The $FF entries in MatchSplitChrBanks go to 1 KiB registers in the match
layout, so they select the blank page $7F and not the pair $7E/$7F. UpdateMenu_ChrViewer steps through all pages by 4: E23 saw $28-$2B, $3C-$3F and $7E in $68-$6B.
No located code selects that menu state, so the pages are still unused art as far as play is concerned.

### Headings

Read from the captures: SELECT MODE, 1P VS COM (part of the screen data), 2P VS COM, 1P VS 2P, SUPER CUP (team selection and matchup).

## Method notes

- Two runs of E20 A stopped in the script's own menu navigation, and one E22 run failed because PC cannot be changed in the middle of an instruction. The scripts were corrected; only final logs are kept.
- A framebuffer read directly after a snapshot import is empty (logs/framebuffer-after-import.txt, TK-006).
