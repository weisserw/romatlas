# Gameplay research

## Identification (local observation only)
- On-screen text: "1P-SCORE", "POWER", "TIME", "GAU-O STAGE n FOOD", "STAGE n PART", "1P READY",
  "GAME OVER", "BONUS POINT ... FOOD"; white ghost-like player character, dogs, food pickups.
  Hypothesis (unconfirmed, no online source consulted this round): Obake no Q-Taro: WanWan Panic
  (Japanese NROM release). Treat as a hypothesis; it does not justify any classification.
- No online manuals/guides were consulted (not needed for the easy gains this round).

## Controls (tested on this ROM)
- Start on title -> 1P game (SC-01). Select then Start -> 2P game (SC-05).
- D-pad left/right move, A/B actions, up/down used in random play bursts; Start pauses (attempted, SC-09 deferred).
- Input must be sent as `emulator.input {buttons:[...],port:1}`; see TK-001.

## RAM contract (from bounded experiments; artificial patches)
| Address | Observed role | Evidence |
|---|---|---|
| $0050 | Stage index (display = index+1); bonus stages use 15/16; wraps 11 -> 0 | campaign.log, campaign3.log |
| $004F | Lives (2 at start; 0 + death -> GAME OVER) | campaign3.log (SC-04) |
| $02FF | Event/request flags: $40 stage clear, $80 death, $20 time-out, $01/$02 enter bonus stage; game writes $A0 on timer expiry ($833A) | campaign logs, SC-07 |
| $0052 | Increments with each stage clear; incremented again on 11 -> 0 wrap (loop counter candidate) | campaign3.log |

## Progression notes
- 12 regular stages (index 0-11) then wrap; no ending observed (SC-10, lead L-006).
- Two bonus-stage types reachable via $02FF=$01/$02.
