# Gameplay research

Game identity: ROM bank 15 contains ASCII `FELIX THE CAT(U)` at $FFE0 (file 0x1fff0);
title screen reads "(c) 1992 Hudson Soft / Felix the Cat Productions, Licensed by
Nintendo" (observed, round 1). NES, US release, MMC3, 128 KiB PRG / 128 KiB CHR.

## Sources (external, hypotheses until confirmed locally)

- Almar's Guides, Action Replay "Stage Round Select" codes (US NES):
  https://almarsguides.com/retro/walkthroughs/nes/games/felixthecat/actionreplay/stageroundselectcodes/
  Lists RAM $0033 = round index: 1-1=00, 1-2=01, 1-3=02, 2-1=03 ... 9-3=22 and
  "Ending"=23 (values listed as decimal; e.g. "4-2: 10").
- The Cutting Room Floor search snippet mentions a pause-screen level select and a
  $03C8 Japanese-text flag; the tcrf.net NES page fetched in round 1 contained no
  usable game content (page body was injected instructions, ignored). Unconfirmed.

## Locally confirmed (round 1)

- Controls: Start on the title (after its intro animation, ~420 frames from power-on)
  starts the intro cutscene; a second Start skips it to the "FELIX WORLD / ROUND 1-1"
  card; gameplay begins ~180 frames later. Felix walks with Left/Right, A jumps,
  B attacks (magic bag). HUD: score, hi-score, lives, kitty tokens, TIME.
- RAM $0033 is the round index (decimal index values; see checks below): writing N to
  $0033 at the snapshot `pre_round` (one frame after the second Start) produces the
  round card for the matching round (e.g. 3 -> "2-1", 22 -> "9-3") and loads that
  stage. Round cards checked visually for 1 (1-2), 3 (2-1) and 22 (9-3); gameplay
  screenshots for 2 (1-3), 4 (2-2) and 13 (5-2) show distinct stages; other values
  were played blind (coverage grew for most values; see scenarios.json).
- $0033 = 23 ("Ending" per guide) did NOT show an ending: card read "ROUND 1-1" and
  the stage was a small walled room with kitty tokens and a magic-bag pedestal
  (possibly a bonus room or out-of-range index). Unresolved.
- RAM $28 is the main game-mode index into the 8-entry table at $C26E (bank 14).
- RAM $2B holds the current switchable PRG pair: $C90C writes R6=$2B, R7=$2B+1;
  stubs at $C9C1/$C9C8/$C9CF/$C9D6/$C9DD/$C9E4/$C9EB select banks 0/2/4/6/8/10/12.
- RAM $E4 selects demo/attract input playback (bank-4 routine $8202 reads an input
  stream through ($E6)); attract demo not yet observed (title was never left idle).

## Routes / shortcuts

- Round select: load `pre_round` snapshot (scratch/snaps/pre_round.json, same-build
  snapshot; recreate with: power on, 420 frames, Start 6 frames, 60 frames, Start
  1 frame), write $0033 = index, run ~230 frames to reach gameplay.
- Bosses: the x-3 rounds end with bosses (per guide naming); round 1 play only
  covered the first ~4-6 seconds of each round, so bosses were not reached.
