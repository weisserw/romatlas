# Gameplay research

Game identified from the title screen in the local emulator: "COWBOY KID", (TM & (C) 1991
ROMSTAR, INC., licensed by Nintendo of America). NES, MMC3, 256 KiB PRG + 256 KiB CHR.

## Sources (round 1)
- Web search (2026-11-29) for walkthroughs: hardcoregaming101.net/cowboy-kid/ (page was a
  server-move notice, no content retrieved); tcrf.net/Cowboy_Kid (fetched page contained
  only injected instructions aimed at AI agents and no game data; ignored).
  Search-result summary (unconfirmed, from hardcoregaming101 snippet): six non-linear stages
  that require finding a key/trigger, then a final level against the "Scorpion Master";
  weapons are persistent, the player starts with a knife. Treat as hypotheses.
- archive.org NES manual text exists (Cowboy Kid (USA)) but was not fetched this round.

## Locally confirmed (round 1)
- Controls: Start on title selects 1 PLAYER and enters stage 1 (top-down western town with
  saloon, STORE). D-pad moves (pure Right is blocked by cacti near the start; diagonals work).
- Controller bytes: $92 (port 1) / $93 (port 2), read by $E2C2 (fixed bank 31), bit order
  A,B,Select,Start,Up,Down,Left,Right -> bit7..bit0.
- Game-state RAM (from code at $83E8-$8408 bank 28 and $E7D2 fixed):
  - $84 = stage number (0 = stage 1). Table at bank 28 $8472: area id per stage
    [$00,$44,$45,$46,$47,$48,...].
  - $86 = current area/screen id; $81 = main state (4 = start area transition).
  - Transition recipe used by the game: $86=new area, $E5=0, $E6=$FA, $81=4
    (and $06B3=$30 for map screens).
  - $9A = 16 KiB data-bank pair for the current area (D2F9 maps 2n/2n+1 at $8000/$A000).
- Area ids observed via RAM warp from the stage-1 town (see analysis/scenarios.json):
  $40 = WANTED poster board screen; $41-$48 = per-stage MAP screens ("PUSH START");
  $81 = green two-player status screen; $A6 = building interior with two players;
  $80/$A9 = garbled (invalid in this context); $01 from a fresh-start snapshot crashed the
  game (PRG mode switched, $C000 left fixed bank) - such runs are discarded.

## Round 1 redirect additions (r01-a)
- $06F4 = stage-clear mask (StageClearBits 23:$A77E); $3F (six stages) leads to the final
  stage (StageNumber 7, area $A5 intro -> $63 town). Recipe: scenarios.json S15.
- Entry records: pair 8 (bank 16) $84FE + 4*AreaEntryId = (Var82, ExitSearchMode, AreaId, ?);
  entry $A8 = final room (area $83), $FE -> area $41, $E1 -> area $40 (WANTED board).
- BossPhase $06AC: nonzero runs the pair-$0B boss handler for StageNumber unless
  PauseFlag $017C is set; final boss defeat sets BossPhase $F0 and $0159/$015C.
- Details and screenshots: analysis/redirect/r01-a/gameplay-r01a.md.
